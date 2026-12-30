"""Draws CARD.png and three previews: three points cut out of the official review of Britain's program against terrorism, the budget of the unit, and what its reports covered."""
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

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    B = {r['unit']: r['2019 to 2020, million pounds'] for r in table('budget')}
    need(len(B) == 5 and len(table('reports_in_the_review')) == 7, 'the tables')

    def crop(name, x, y, right):
        """a cut-out at its own size in a thin frame"""
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        need(x+23+z.width+20 <= right, 'too wide: '+name)
        h = z.height+36
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+18))
        return y+h

    t(L, 190, 'Britain’s anti-terror unit wrote about', 200, 600, serif=True, width=RR-L)
    t(L, 398, 'people “actively patriotic and proud”', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'What the official review of the program says about the unit’s reports. Printed by the House of Commons on Feb. 8, 2023.', 60, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 672, '1  The report of 2019 was about social media users', 74, 780)
    y0 = 716
    y = crop('patriotic.png', L, y0, 2480)
    x = 2560
    t(x, y0+56, 'RICU is the unit. Its budget:', 60, 600, SEC, width=RR-x)
    t(x, y0+350, '£'+B['RICU'], 330, 640, RUST, serif=True, width=RR-x)
    t(x, y0+474, 'million', 124, 640, RUST, serif=True)
    t(x, y0+584, '2019 to 2020', 60, 600, SEC, width=RR-x)
    t(x, y0+664, 'For all of its work, not only', 60, 450, SEC, width=RR-x)
    t(x, y0+736, 'for its reports', 60, 450, SEC, width=RR-x)
    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  Two more reports named conservative books and a podcast host', 74, 780)
    y = crop('books.png', L, y+140, RR)+26
    y = crop('podcast.png', L, y, RR)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  One bar for Islamists, a lower one for the right', 74, 780)
    y += 130
    x2, w1 = 1840, 1660
    GRID = ((('What its reports on Islamists covered', '“'+Q['islamists']+'”', '“the most serious material'),
             ('What its reports on the right covered', '“'+Q['right'].replace('These products not', 'not').rstrip('.')+'”', 'centre-right debate,')),
            (('The reviewer’s verdict', '“'+Q['bar']+'”', 'comparably low”'),
             ('The government’s answer', 'The unit’s reports “'+Q['admitted']+'”. The government promised to change that.', 'centre-right commentators and debate”.')))
    for row in GRID:
        low = y
        for x, (head, s, m) in zip((L, x2), row):
            t(x, y+80, head, 68, 800, RUST, width=w1)
            low = max(low, para(x, y+164, s, 72, w1, 480, lh=1.2, mark=m))
        y = low-24
        if row is not GRID[-1]:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    y += 16
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The government promised in 2023 to change this. Two of the three reports are from 2019 and 2020, and the review gives no year for the third.', 450, SEC),
                       ('Some of the reports were about real extremists. The reports themselves aren’t public. The review doesn’t say that anybody was investigated.', 450, SEC),
                       ('Sources: Independent Review of Prevent, points 3.46 to 3.52 and Annex B; the government’s response, recommendation 3. The marks are ours.', 450, MUTE)):
        y += 76
        t(L, y, s, 56, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
