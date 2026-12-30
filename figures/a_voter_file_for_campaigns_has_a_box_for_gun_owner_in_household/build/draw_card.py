"""Draws CARD.png and three previews: two boxes cut out of L2's list, ten more, and two lines of its sales page."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'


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
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    Q, S, C = [table(n) for n in ('quotations', 'all_299_entries', 'counted')]
    words = [r['exact words'] for r in Q]
    entries = [r['entry'] for r in S]
    number = {r['what']: int(r['number']) for r in C}
    total = number['entries, whole list']
    need(len(S) == total and 'VOTER DATA 217 MILLION RECORDS' in words, 'the list and the number')
    million = [w for w in words if w.startswith('VOTER DATA')][0].split()[2]

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS)
            im.paste(z, (x, y))
            d.rectangle((x-3, y-3, x+z.width+2, y+z.height+2), outline='#bdb6a6', width=3)
            return y+z.height

    t(L, 216, 'A voter file with a box for', 240, 600, serif=True, width=RR-L)
    t(L, 462, '“Gun Owner in Household”', 240, 600, RUST, serif=True, width=RR-L)
    t(L, 590, 'A company called L2 sells the file to campaigns. It publishes the list of what a customer can look up about you.', 64, 450, SEC, width=RR-L)
    d.line((L, 640, RR, 640), fill=INK, width=4)

    t(L, 748, '1  Two of the boxes, cut out of L2’s list', 80, 780)
    low = crop('guns.png', L+3, 800, 2260)
    x = 2470
    t(x, 990, million+' million', 220, 700, RUST, serif=True, width=RR-x)
    t(x, 1090, 'voter records in the file,', 78, 550, SEC, width=RR-x)
    t(x, 1186, 'L2 says', 78, 550, SEC)
    t(x, 1440, str(total), 220, 700, INK, serif=True)
    t(x, 1540, 'entries on its list of what', 78, 550, SEC, width=RR-x)
    t(x, 1636, 'you can look up', 78, 550, SEC)
    y = low+56
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+108, '2  Ten more boxes on the same list', 80, 780)
    y += 158
    ten = ('Christian Families', 'Religious Inspiration', 'Likely Religion', 'Veteran', 'Disabled in Household',
           'Presence of Children', 'Household Net Worth', 'Political Conservative Donor', 'Political Liberal Donor', 'Cell phone')
    need(all(b in entries and b in words for b in ten), 'the ten boxes')
    for i, b in enumerate(ten):
        x, top = (L, 1840)[i//5], y+(i % 5)*142
        d.rectangle((x, top, x+1660, top+120), fill='#ffffff', outline='#cfc8b8', width=3)
        d.rectangle((x+30, top+28, x+94, top+92), fill=PAPER, outline=INK, width=6)
        t(x+134, top+86, b, 78, 600)
    y += 5*142+34
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+108, '3  What L2 says a customer can do with it', 80, 780)
    y += 156
    low = max(crop('rooftop.png', L+3, y, 1660), crop('narrow.png', 1840, y, 1657))
    y = low+50
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('L2 doesn’t say for how many voters a box is filled, or how it knows who has a gun. Some of it is a guess.', 550, SEC),
                       ('There’s a box for liberal donors, too. You can ask L2 to take your contact information out: l2-data.com/optout1-667457', 550, SEC),
                       (f'Source: L2’s website, read on Dec. 30, 2026. The list is its “Voter Data Dictionary”. The entries are counted by us, and the marks are ours.', 450, MUTE)):
        y += 78
        t(L, y, s, 58, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
