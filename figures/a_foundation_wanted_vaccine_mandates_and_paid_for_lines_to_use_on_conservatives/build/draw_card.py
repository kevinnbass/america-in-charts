"""Draws CARD.png and three previews: a line out of a guide, the sum behind it, a statement beside the guide's list, and the guide's chart."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        long = d.textlength(s, font=font(size, w, serif))
        need((x+long if a == 'l' else x) <= RR+4 and (x if a == 'l' else x-long) >= L, 'over the edge: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return long

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.31), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-46, round(z.height*(width-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+20))
        return y+h

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    M, V, C = table('messages_by_group'), table('two_value_tables'), {r['what']: r['number'] for r in table('what_was_counted')}

    def words(key, part):
        need(part.lower() in Q[key].lower().replace('‘', "'").replace('’', "'"), 'words of the document: '+key)
        return '“'+part+'”'

    t(L, 206, 'Foundation wanted vaccine mandates', 214, 600, serif=True, width=RR-L)
    t(L, 412, 'and paid for lines to use on conservatives', 214, 600, RUST, serif=True, width=RR-L)
    big = int(C['Assets of the foundation, end of 2021'].replace(',', '')[1:])/1e9
    t(L, 526, f'The Robert Wood Johnson Foundation, ${big:.1f} billion in assets at the end of 2021', 62, 450, SEC, width=RR-L)
    d.line((L, 574, RR, 574), fill=INK, width=4)
    t(L, 668, '1  What to say to a conservative. Cut out of page 11 of the guide', 66, 780)
    y = crop('line.png', L, 708, RR-L)
    n = t(L, y+240, C['Both years together'], 256, 700, RUST, serif=True)
    x = L+n+60
    t(x, y+116, 'is what the foundation paid the University of Florida in 2021 and 2022', 60, 620, width=RR-x)
    para(x, y+192, 'for “plain-language guides” to help “everyday people” with '+words('purpose', "effective messaging to overcome COVID-19 vaccine hesitancy"), 58, RR-x, 480, SEC, 1.2)
    need('plain-language guides' in Q['purpose'].lower() and 'everyday people' in Q['purpose'].lower(), 'the purpose')
    y += 306
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '2  The foundation called for mandates. The guide says not to argue for one', 66, 780)
    lw = 1450
    rx = L+lw+50
    t(L, y+186, 'The foundation’s president, August 23, 2021', 52, 600, SEC, width=lw)
    t(rx, y+186, 'The guide, October 2022, page 15: the first four of seven points', 52, 600, SEC, width=RR-rx)
    a, b = crop('statement.png', L, y+216, lw), crop('box.png', rx, y+216, RR-rx)
    y = max(a, b)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '3  For conservatives only one of seven messages works: personal choice', 66, 780, width=RR-L)
    t(L, y+168, 'How effective each message is with people who hesitate, by group. From the chart on pages 22 and 23 of the guide', 50, 480, SEC, width=RR-L)
    groups, cols = list(dict.fromkeys(r['group'] for r in M)), list(dict.fromkeys(r['message'] for r in M))
    rate = {(r['group'], r['message']): r['rating'] for r in M}
    need(sum(rate[groups[0], m] != 'Not very effective' for m in cols) == 1 and all(rate[g, cols[0]] == 'Most effective' for g in groups), 'the chart')
    say = {'Wellness and alternative medicine': 'Alternative medicine', 'People who tend to believe conspiracies': 'Believe conspiracies', 'Facing systemic barriers to access': 'Face barriers to access', 'Do not trust institutions': 'Don’t trust institutions', 'Low risk perception': 'See a low risk'}
    heads = {'Personal choice': ('Personal', 'choice'), 'Collective action': ('Acting', 'together'), 'Clear instructions': ('Simple', 'instructions'), 'Regret, child gets sick': ('Regret if my', 'child gets sick'), 'Gather with loved ones': ('Seeing', 'loved ones'), 'Vaccines save lives': ('Vaccines', 'save lives'), 'Back to normal': ('Back to', 'normal')}
    look = {'Most effective': ('most', '#2f6b4a', '#ffffff', 700), 'Effective': ('effective', '#a9cdb6', INK, 550), 'Somewhat effective': ('somewhat', '#f3e3c0', INK, 500), 'Not very effective': ('not very', '#f1ede3', MUTE, 450)}
    x0, cw, rh = L+640, (RR-L-640)/7, 92
    y += 250
    for i, m in enumerate(cols):
        for k in (0, 1):
            d.text((x0+cw*(i+.5), y+k*54), heads[m][k], fill=INK, font=font(46, 650), anchor='ms')
    y += 84
    for g in groups:
        con = g == 'Conservatives'
        h = rh+(26 if con else 0)
        t(L, y+h/2+18, say.get(g, g), 62 if con else 50, 800 if con else 520, RUST if con else INK, width=610)
        for i, m in enumerate(cols):
            s, fill, c, wt = look[rate[g, m]]
            d.rectangle((x0+cw*i+4, y+4, x0+cw*(i+1)-4, y+h-4), fill=fill)
            d.text((x0+cw*(i+.5), y+h/2+16), s, fill=c, font=font(48, wt), anchor='ms')
        y += h
        if con:
            d.line((L, y+7, RR, y+7), fill=RUST, width=4)
            y += 14
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '4  In 2020 the same center wrote a guide for the United Nations, with a table for each side', 66, 780, width=RR-L)
    y += 186
    side = lambda k: [r['value'] for r in V if r['table of the guide'] == k]
    for x, k, c in ((L, 'Conservative Value', RUST), (L+960, 'Liberal Value', INK)):
        t(x, y, words('values', 'conservative') and k, 68, 800, c)
        for i, s in enumerate(side(k)):
            t(x, y+78+i*70, s, 60, 500, serif=True)
    x = L+1840
    t(x, y, 'The advice', 68, 800)
    para(x, y+78, words('shift', 'resonate with the moral values, worldviews and identities of those whose mindsets you hope to shift'), 60, RR-x, mark='whose mindsets you hope to shift”', lh=1.17)
    y += 260
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Choice came first with all seven groups, not only with conservatives. The guide is for everybody, and people who work in health care get a line, too.', SEC),
                   ('The guide says that its views “do not necessarily reflect the views of the Foundation”. The statement is also against “shaming or berating” people.', SEC),
                   ('Sources: the foundation’s statement and tax returns for 2021 and 2022; the two guides of the University of Florida, 2020 and 2022. The marks are ours.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    need('do not necessarily reflect the views of the Foundation' in Q['support'] and 'shaming or berating' in Q['shaming'], 'the foot')
    need(y+56 <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
