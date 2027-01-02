"""Draws CARD.png and three previews: five sentences on one scale of years, and two passages of the ruling."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, TAN, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#d8d2c4', '#b23a14', '#a9a497', '#ffe27a'
TITLE = ('He got at least 23 years.', 'She got eight months.')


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
        s = s.replace("'", '\u2019')
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        s, mark = s.replace("'", '\u2019'), mark.replace("'", '\u2019')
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
                d.rectangle((x1-10, y-size*.86, x2+10, y+size*.3), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    S = table('the_sentences')
    q = {r['about']: r['words'] for r in table('what_the_courts_wrote')}
    lo = [int(r['shortest, months in all']) for r in S]
    hi = [int(r['longest, months in all']) for r in S]
    need((lo, hi) == ([319, 275, 275, 220, 8], [484, 429, 429, 363, 8]), 'the five rows')
    yr = [r['in years, as the ruling has it'] for r in S]

    t(L, 290, TITLE[0], 300, 620, serif=True, width=RR-L)
    t(L, 590, TITLE[1], 300, 620, RUST, serif=True)
    y = para(L, 745, 'Two men of 19 and a girl of 16 shot into homes and cars in one night, with one rifle, around Reidsville, North Carolina, in January 1998. All three pleaded guilty.', 82, RR-L, 500, SEC, 1.26, serif=False)
    y -= 30
    d.line((L, y, RR, y), fill=INK, width=5)

    # 1: five rows on one scale of years
    y += 124
    t(L, y, 'The sentences of 1998, on one scale', 100, 780)
    y += 86
    xk = L
    for c, s in ((INK, 'shortest time the sentence allowed'), (TAN, 'up to the longest')):
        d.rectangle((xk, y-46, xk+88, y+4), fill=c)
        xk += 112+t(xk+112, y, s, 64, 520, SEC)+90
    k = (RR-L)/(41*12)
    X = lambda m: L+m*k
    top = y+62
    rows = [('The other man, 19, who had a record', yr[0]+' years', INK, TAN, 0),
            ('The man who brought the rifle, 19', yr[1]+' years', INK, TAN, 0),
            ('The girl, 16: the same sentence at first', yr[2]+' years', None, None, 0),
            ("The girl, 16: if her age had been counted, by the federal judge's sum", yr[3]+' years', None, None, 1),
            ('The girl, 16: what she got', '', RUST, None, 2)]
    step, bar = 262, 112
    bottom = top+step*len(rows)+70
    for n in range(0, 41, 10):
        x = X(n*12)
        d.line((x, top, x, bottom-20), fill=RULE, width=5)
        t(x if n else L, bottom+50, f'{n} years' if n else '0', 62, 560, MUTE, a='m' if n and n < 40 else ('r' if n else 'l'))
    for i, (name, years, dark, pale, how) in enumerate(rows):
        yb = top+i*step
        wid = d.textlength(name, font=font(76, 720))
        d.rectangle((L-4, yb+18, L+wid+24, yb+112), fill=PAPER)
        t(L, yb+94, name, 76, 720, RUST if i > 1 else INK)
        y0, y1 = yb+128, yb+128+bar
        x1, x2 = X(lo[i]), X(hi[i])
        if dark:
            d.rectangle((L, y0, x1, y1), fill=dark)
            if x2 > x1:
                d.rectangle((x1, y0, x2, y1), fill=pale)
        else:
            d.rectangle((L, y0, x2, y1), fill=PAPER, outline=RUST, width=7)
            d.line((x1, y0, x1, y1), fill=RUST, width=7)
        if i < 2:
            t(L+36, y1-32, years, 78, 720, PAPER)
        elif i < 4:
            t(L+36, y1-32, years+(', suspended' if i == 2 else ''), 78, 680, RUST)
        else:
            d.rectangle((x1+24, y0-4, x1+1530, y1+4), fill=PAPER)
            t(x1+44, y1-16, 'Eight months, and probation', 124, 640, RUST, serif=True)
    y = bottom+120
    d.line((L, y, RR, y), fill=INK, width=5)

    # 2: the words of the ruling
    y += 124
    t(L, y, 'What the federal judge wrote, July 5, 2000', 100, 780)
    t(RR, y, '103 F. Supp. 2d 858, pages 861 and 868', 62, 520, MUTE, a='r')
    y += 60
    for s, m in ((q['no explanation'], 'No explanation was given'),
                       (q['the finding']+' \u2026', 'gender discrimination accounts for most, if not all, of the more than twenty-year gap')):
        y0 = y
        for paint in (0, 1):
            if paint:
                d.rectangle((L, y0, RR, y-62), fill='#ffffff', outline='#cfc8b8', width=5)
            y = para(L+60, y0+118, s, 98, RR-L-120, 480, lh=1.3, mark=m)
        y -= 22
    y += 24
    d.line((L, y, RR, y), fill=INK, width=5)
    y += 24
    for s, c, n in (('Sentences, not time served: both men had them cut later. One was out in September 2000, the other in October 2002. The man who brought the rifle told police that he fired the first shots. There was no direct evidence that sex was the reason; the federal judge concluded it from the record.', INK, 64),
                    ('Sources: federal ruling of July 5, 2000, 103 F. Supp. 2d 858, words set in our type, yellow added; North Carolina prison register. The state judge set the sentences on September 25, 1998.', MUTE, 54)):
        y = para(L, y+n*1.2, s, n, RR-L, 500, c, lh=1.26, serif=False)-n*1.26+16
    return im.crop((0, 0, W, int(y+66)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size, round(p.height/p.width, 3))
