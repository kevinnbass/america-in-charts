"""Draws CARD.png and three previews: the marked passages of the plan, and what the campaign tested, counted and was paid."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#6d6960', '#e1dcd0', '#b23a14', '#f6df8e'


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
    Q = {r['name']: r['exact words'] for r in table('quotations')}
    S = {r['name of the quotation']: int(r['number']) for r in table('sums')}

    def said(name, words):
        """words of a document, only if they stand in the table"""
        need(words in Q[name], 'not in the table: '+words)
        return '“'+words+'”'

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, lh=1.2, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        ws, f, line, lines, a, b = s.split(), font(size, w, True), [], [], -1, -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(ws)) if ws[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i in range(len(ws)):
            if line and d.textlength(' '.join(ws[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(ws[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(ws[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(ws[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, right=None, pad=24):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        y, x2, h = int(y), right or x+z.width+2*pad, z.height+2*pad
        need(x+pad+z.width <= x2, 'crop too wide: '+name)
        d.rectangle((x, y, x2, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x2-3, y+h-3), fill='white')
        im.paste(z, (x+pad, y+pad))
        return y+h, x2

    def rule(y, c=INK, w=4):
        d.line((L, y, RR, y), fill=c, width=w)

    t(L, 205, 'Immigration group’s plan: use faith', 214, 600, serif=True, width=RR-L)
    t(L, 425, 'to “mute” your politics', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'National Immigration Forum: draft of January 2017, marked “CONFIDENTIAL”, to get conservative Christians to call Congress', 58, 450, SEC, width=RR-L)
    rule(588)
    t(L, 682, '1  How it works, in the plan’s own words', 66, 780)
    y, x2 = crop('self1', L, 724)
    n = t(x2+90, y-22, f'${S["budget"]:,}', 208, 700, RUST, serif=True)
    t(x2+90+n+40, y-88, 'budget of the', 56, 550, SEC, width=RR-x2-130-n)
    t(x2+90+n+40, y-22, 'campaign, 2017', 56, 550, SEC, width=RR-x2-130-n)
    y, _ = crop('self2', L, y+26, RR)
    y += 60
    rule(y)
    t(L, y+94, '2  Whom it sorts you into', 66, 780)
    y, _ = crop('women', L, y+136, RR, 13)
    z = t(L, y+80, 'Rural Christians', 64, 800, RUST)
    t(L+z+26, y+80, 'who they are to the plan, and what it hopes for', 50, 600, SEC)
    y, _ = crop('rural1', L, y+112, RR, 13)
    y, _ = crop('rural2', L, y+22, RR, 13)
    y += 60
    rule(y)
    t(L, y+94, '3  Then they tested it on Christians and counted', 66, 780)
    y += 296
    need('approximately $3' in Q['email'] and 'over 107 different ads' in Q['ads'] and '75% conservative white evangelical women' in Q['dec75'], 'the three numbers')
    for x, big, one, two in ((L, f'{S["ads"]}+', 'different ads made', 'and tested'), (1150, f'${S["email"]}', 'is about what an email', 'address cost, on Facebook'),
                             (2210, f'{S["dec75"]}%', 'of the audience: “conservative', 'white evangelical women”')):
        n = t(x, y, big, 190, 700, RUST, serif=True)
        t(x+n+32, y-64, one, 54, 600, SEC, width=RR-x-n-32)
        t(x+n+32, y+2, two, 54, 600, SEC, width=RR-x-n-32)
    y += 60
    rule(y, RULE, 3)
    t(L, y+92, said('until', 'Unresponsive members of the target audience were exposed to multiple ads until they engaged'), 78, 480, serif=True, width=RR-L)
    y += 132
    rule(y, RULE, 3)
    y += 12
    c2, w1 = 1850, 1650
    rows = ((('The name', 'one of the brands they tested', said('brands', 'The Ruth and Naomi Project'), 'Ruth and Naomi'),
             ('The pictures', 'on Facebook', said('images', 'Lowest performing images were patriotic.'), 'patriotic.”')),
            (('The Denver Foundation', f'paid ${S["denver"]:,} in 2018', 'For the '+said('denver', 'EXPANSION OF THE GRASSROOTS DIGITAL ENGAGEMENT CAMPAIGN'), '“EXPANSION'),
             ('The Annie E. Casey Foundation', f'paid ${S["casey"]:,} in 2019', said('casey', 'Support expanding National Immigration Forum\'s target audience of conservative and moderate evangelical women').replace("'", '’'), 'target audience')))
    for row in rows:
        low = y
        for x, (head, small, words, mark) in zip((L, c2), row):
            z = t(x, y+74, head, 68, 800, RUST)
            t(x+z+26, y+74, small, 50, 600, SEC, width=w1-z-26)
            low = max(low, para(x, y+152, words, 66, w1, mark=mark))
        y = low-22
        if row is not rows[-1]:
            rule(y, RULE, 3)
        y += 12
    y += 22
    rule(y)
    for s, c in (('The plan was a draft, and the group itself put both documents on its website. Today’s website, Women of Welcome, names the Forum as a partner.', SEC),
                 ('The plan says not to change anybody’s core values. By December 2017 the campaign had made “no direct call-to-action”. The author Beth Moore is accused of nothing.', SEC),
                 ('Sources: Forum Action Fund, draft of Jan. 19, 2017, pages 9, 10, 13; five memos, June 30 to Dec. 8, 2017, pages 6, 11, 13, 15, 17; tax returns of both foundations. Marks ours.', MUTE)):
        y += 66
        t(L, y, s, 48, 450, c, width=RR-L)
    y = int(y+56)
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, y))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
