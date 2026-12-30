"""Draws CARD.png and three previews: line 4c of a tax return, what the project cost, and four gifts of a second nonprofit. Every word and number of the returns comes out of tables/."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14'
SHEET, EDGE, PINK, MARK = '#ffffff', '#bdb6a6', '#f6d9cf', '#f6df8e'
MARKED = 'DESIGNED TO CREATE PERMISSION STRUCTURES FOR REPUBLICAN VOTERS NOT TO SUPPORT TRUMP'
FILES = {'serif': 'newsreader.woff2', 'sans': 'inter.woff2', 'form': 'LiberationSans-Regular.ttf', 'formbold': 'LiberationSans-Bold.ttf'}


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, face='sans'):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/FILES[face]), s)
    if face in ('serif', 'sans'):
        f.set_variation_by_axes([w, 48] if face == 'serif' else [26, w])
    return f


def money(v):
    return f'${int(v):,}'


def lines_of(d, s, f, width):
    out, line = [], []
    for z in s.split():
        if line and d.textlength(' '.join(line+[z]), font=f) > width:
            out.append(line)
            line = []
        line.append(z)
    return out+[line]


def marked(d, x, y, s, f, size, width, mark, color, lh, ink=INK, under=''):
    """s in lines no wider than width, the words of mark on a color; returns the next baseline"""
    words, m = s.split(), mark.split()
    hits = [i for i in range(len(words)) if words[i:i+len(m)] == m] if m else [0]
    need(len(hits) == 1, 'mark: '+mark)
    a, b, n = hits[0], hits[0]+len(m), 0
    for line in lines_of(d, s, f, width):
        on = [i for i in range(len(line)) if a <= n+i < b]
        if on:
            x1 = x+d.textlength(' '.join(line[:on[0]])+(' ' if on[0] else ''), font=f)
            x2 = x+d.textlength(' '.join(line[:on[-1]+1]), font=f)
            d.rectangle((x1-8, y-size*.88, x2+8, y+size*.22), fill=color)
            if under:
                d.rectangle((x1-8, y+size*.16, x2+8, y+size*.22), fill=under)
        d.text((x, y), ' '.join(line), fill=ink, font=f, anchor='ls')
        n += len(line)
        y += size*lh
    return round(y)


def form_line(q, c, width):
    """line 4c of Part III in the look of Form 990; words and numbers out of the IRS file"""
    im = Image.new('RGB', (width, 3000), SHEET)
    d = ImageDraw.Draw(im)
    small, bold, big = font(48, face='form'), font(48, face='formbold'), font(126, face='form')
    m = 44
    d.text((m, 72), 'Form 990 (2020)', fill=INK, font=small, anchor='ls')
    d.text((width-m, 72), 'Page 2', fill=INK, font=small, anchor='rs')
    d.rectangle((0, 98, width, 102), fill=INK)
    d.rectangle((m, 118, m+190, 184), fill=INK)
    d.text((m+95, 168), 'Part III', fill=SHEET, font=bold, anchor='ms')
    d.text((m+226, 168), 'Statement of Program Service Accomplishments', fill=INK, font=bold, anchor='ls')
    d.rectangle((0, 200, width, 203), fill=INK)
    x, y = m, 286
    d.text((x, y), '4c', fill=INK, font=bold, anchor='ls')
    x += 92
    for label, value, room in (('(Expenses $', f"{int(c['cost of the project']):,}", 320), ('including grants of $', f"{int(c['of it passed on as grants']):,}", 280)):
        d.text((x, y), label, fill=INK, font=small, anchor='ls')
        x += d.textlength(label, font=small)+14
        d.line((x, y+10, x+room, y+10), fill=INK, width=2)
        d.text((x+room-10, y), value, fill=INK, font=bold, anchor='rs')
        x += room+14
        d.text((x, y), ')' if 'grants' in label else '', fill=INK, font=small, anchor='ls')
    y = marked(d, m, y+160, '[…] '+q['designed']['exact words'], big, 126, width-2*m, MARKED, PINK, 1.19, under=RUST)
    return im.crop((0, 0, width, y-84))


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', face='sans', width=None):
        while width and d.textlength(s, font=font(size, w, face)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, face), anchor=a+'s')
        return d.textlength(s, font=font(size, w, face))

    q = {r['key']: r for r in table('quotations')}
    c = {r['what']: r['number'] for r in table('whole_set_counts')}
    cost = f"${int(c['cost of the project'])/1e6:.1f}"
    t(L, 196, cost+' million to make Republican voters', 204, 600, face='serif', width=RR-L)
    t(L, 402, 'feel allowed to drop Trump', 204, 600, RUST, face='serif')
    t(L, 512, 'What Republican Voters Against Trump cost in 2020, and what its videos were for, by the tax return of the group that ran it.', 58, 450, SEC, width=RR-L)
    d.line((L, 558, RR, 558), fill=INK, width=4)
    t(L, 654, '1  What the group told the IRS about Republican Voters Against Trump, or RVAT', 66, 780)
    y, wide = 700, 2520
    f = form_line(q, c, wide)
    d.rectangle((L, y, L+wide+8, y+f.height+8), fill=EDGE)
    im.paste(f, (L+4, y+4))
    x = L+wide+90
    mid = y+f.height//2
    t(x-8, mid-60, cost, 350, 600, RUST, face='serif', width=RR-x)
    t(x, mid+130, 'million', 190, 600, RUST, face='serif')
    t(x, mid+240, 'in 2020', 84, 700)
    t(x, mid+320, 'The cost of the project', 58, 500, SEC, width=RR-x)
    y += f.height+76
    t(L, y, 'The second sentence of line 4c, tax return of Defending Democracy Together. The words are the IRS file’s; the form’s look and the marks are ours.', 48, 450, MUTE, width=RR-L)
    y += 100
    t(L, y, 'A permission structure is something that makes you feel allowed to do what your own side frowns on.', 72, 680, width=RR-L)
    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)
    n = c['gifts on the list of American Future Republic for 2020']
    t(L, y+98, '2  Five gifts of Reid Hoffman’s nonprofit in the same year', 84, 780, width=RR-L)
    t(L, y+174, f'Hoffman co-founded LinkedIn. The nonprofit is American Future Republic. Its list for 2020 has {n} gifts; these five are for:', 54, 450, SEC, width=RR-L)
    y += 196
    x2, x3 = 780, 1640
    ROWS = (('insecure', 'People short of money', 'WorkMoney', 'financially insecure voters'),
            ('republicans', 'Republicans', 'Defending Democracy Together', 'testimonials from Republicans'),
            ('conservatives', 'Conservatives', 'American Bridge 21st Century Foundation', 'conservative voters”'),
            ('evangelicals', 'Evangelicals', 'America Is Better', 'evangelical communities'),
            ('rural', 'Rural voters', 'Rural America Fund', 'rural voters”'))
    face = font(72, 480, 'serif')
    for i, (key, who, to, mark) in enumerate(ROWS):
        r = q[key]
        words = '“'+r['exact words'].lower().replace('republicans', 'Republicans')+'”'
        k = len(lines_of(d, words, face, RR-x3))
        h = 222
        if i:
            d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+136, money(r['dollars']), 108, 650, face='serif')
        t(x2, y+108, who, 76, 800, RUST)
        t(x2, y+174, 'to '+to, 46, 500, MUTE, width=x3-x2-40)
        marked(d, x3, y+(98 if k > 1 else 138), words, face, 72, RR-x3, mark, MARK, 1.2)
        y += h
    y += 8
    need('real permission structure' in q['pbs_before']['exact words'], 'PBS')
    d.rectangle((L, y, RR, y+112), fill=PINK)
    t(L+30, y+76, 'No tax return ties the $1,000,000 to the videos. It went to the group that ran them.', 64, 720, width=RR-L-60)
    y += 160
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('Against a big reading: people from the right ran the group, with Bill Kristol as president. Its return says “authentic testimonial videos” and “real Republicans”.', 600, INK),
                       (f'The {cost} million is what the project cost, not the sum of these gifts. Who gave most of the group’s money that year isn’t public.', 450, SEC),
                       ('It wasn’t secret: its co-founder said on PBS on July 15, 2020 that there is “a real permission structure aspect” to how people think about Trump.', 450, SEC),
                       ('Sources: IRS archive, tax returns (Form 990) for 2020 of Defending Democracy Together, signed Dec. 6, 2021, and of American Future Republic.', 450, MUTE)):
        y += 70
        t(L, y, s, 50, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)
    yield 'build/crops/line_4c.png', form_line({r['key']: r for r in table('quotations')}, {r['what']: r['number'] for r in table('whole_set_counts')}, 2520)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
