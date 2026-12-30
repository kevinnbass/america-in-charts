"""Draws CARD.png and three previews: the study's own words with the pay, the promise against what was done, the company with its payments."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#a9a294', '#f6df8e'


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

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, True), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if m and words[i:i+len(m)] == m]
        need(len(hits) == bool(m), 'mark: '+mark)
        a, b = (hits[0], hits[0]+len(m)) if m else (-1, -1)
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
                d.rectangle((x1-8, y-size*.82, x2+8, y+size*.27), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, width, pad=30):
        """a passage out of the study's own page, in a thin frame"""
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        im.paste(z, (int(x+pad), int(y)))
        return int(y+z.height)

    def head(y, s):
        d.line((L, y, RR, y), fill=INK, width=4)
        t(L, y+96, s, 72, 780, width=RR-L)
        return int(y+136)

    Q = {r['what']: r['exact words'].replace("'", '’') for r in table('quotations')}
    STEPS = [(r['step'], int(r['people'])) for r in table('how_304_were_found')]
    PAY = [(r['day'], float(r['dollars'])) for r in table('payments_to_the_company') if r['in the four weeks of the study'] == 'yes']
    total = sum(v for _, v in PAY)
    C = {(r['where'], r['word']): int(r['times']) for r in table('what_was_counted')}
    need(len(PAY) == 4 and round(total/1e6, 1) == 3.8 and STEPS[-1][1] == 304, 'the numbers')
    need('$15 per hour' in Q['the pay'] and C['the report on the grant', 'Fox'] == 0, 'the pay or the word Fox')

    s2 = 'Fox News viewers to watch CNN'
    size = 250
    while d.textlength(s2, font=font(size, 600, True)) > RR-L:
        size -= 1
    t(L, 222, 'A federal grant helped pay', size, 600, serif=True)
    t(L, 222+size, s2, size, 600, RUST, serif=True)
    y = 222+size+116
    t(L, y, 'A study by researchers at Yale and Berkeley. The four weeks ended on Sept. 25, 2020, 39 days before the election.', 60, 450, SEC, width=RR-L)

    y = head(y+46, '1  The plan, cut out of the study')
    y0 = y
    h1 = Image.open(ROOT/'build/crops/heading.png').size
    h2 = Image.open(ROOT/'build/crops/paid.png').size
    hh = 34+round(h1[1]*(RR-L-60)/h1[0])+20+round(h2[1]*(RR-L-60)/h2[0])+10
    d.rectangle((L, y0, RR, y0+hh), fill='#ffffff', outline='#bdb6a6', width=3)
    y = crop('heading', L, y0+34, RR-L)
    crop('paid', L, y+20, RR-L)
    y = y0+hh
    x = L
    for n, s, w in (('$15 an hour', 'to watch CNN', 1420), ('304', 'Fox News viewers', 700), ('7 hours', 'a week at most', 730), ('4 weeks', 'in September 2020', 600)):
        big = n.startswith('$')
        t(x, y+216, n, 216 if big else 140, 640, RUST if big else INK, serif=True)
        t(x, y+296, s, 60, 500, SEC)
        x += w
    y = head(y+344, '2  The grant promised viewers of both sides. Only Fox News viewers were picked.')
    x2, w2 = 1160, RR-1160
    t(L, y+72, 'What the grant promised', 64, 760, RUST)
    t(L, y+142, '2019, $666,276 to Yale', 54, 500, SEC)
    para(x2, y+78, '“incentivize current viewers of partisan media from across the ideological spectrum to consume substitute news”', 84, w2, mark='from across the ideological spectrum')
    y += 218
    d.line((L, y, RR, y), fill=RULE, width=3)
    t(L, y+86, 'What the study did', 64, 760, RUST)
    t(L, y+156, '2020', 54, 500, SEC)
    z = t(x2, y+150, '304', 150, 640, serif=True)
    para(x2+z+34, y+82, 'Fox News viewers offered pay to watch CNN', 66, 740)
    z = t(x2+1200, y+150, '0', 150, 640, RUST, serif=True)
    para(x2+1200+z+34, y+82, 'CNN viewers offered pay to watch Fox', 66, 900)
    y += 206
    d.line((L, y, RR, y), fill=RULE, width=3)
    t(L, y+86, 'What the report says', 64, 760, RUST)
    t(L, y+156, '2023, on the grant, for the public', 54, 500, SEC)
    para(x2, y+92, '“viewers of a cable news network”', 84, w2, mark='“viewers of a cable news network”')
    t(x2, y+178, 'The word Fox stands in it 0 times.', 60, 500, SEC)
    y = head(y+224, '3  The company in the study was working for Joe Biden’s campaign')
    z = Image.open(ROOT/'build/crops/firm.png').size
    hh = 30+round(z[1]*(RR-L-60)/z[0])
    d.rectangle((L, y, RR, y+hh), fill='#ffffff', outline='#bdb6a6', width=3)
    crop('firm', L, y+24, RR-L)
    y += hh+20
    xr = 1900
    t(L, y+76, 'From its TV data to the 304', 62, 760)
    t(xr, y+76, 'Biden’s campaign paid it, in the same weeks', 62, 760)
    ya = y+92
    for (lab, n), s in zip(STEPS, ('voters picked out, sent a letter', 'answered the first survey', 'invited to a second survey', 'agreed to take part', 'offered the $15 an hour')):
        ya += 84
        last = n == 304
        t(L+400, ya, f'{n:,}', 74, 680, RUST if last else INK, a='r', serif=True)
        t(L+440, ya, s, 60, 600 if last else 480, RUST if last else INK)
    yb, k = y+92, 850/max(v for _, v in PAY)
    for day, v in PAY:
        yb += 84
        t(xr, yb, 'Sept. '+str(int(day[-2:])), 60, 480)
        d.rectangle((xr+260, yb-52, xr+260+v*k, yb+8), fill=RUST)
        t(xr+260+v*k+24, yb, f'${v:,.0f}', 60, 600)
    t(xr, yb+140, f'${total/1e6:.1f} million', 104, 640, RUST, serif=True)
    t(xr+630, yb+138, 'for digital advertising', 60, 500, SEC)
    y = max(ya, yb+140)+54
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('They didn’t switch to Joe Biden, and two months later most of the change in their views was gone. All of them had agreed to take part.', SEC),
                 ('The study says that the budget was too small for a second network. Yale’s website: the president “happened to be Republican”.', SEC),
                 ('No document here shows that Biden’s campaign knew of the study. The grant also paid for a data collection, and a Yale fund helped, too.', SEC),
                 ('Sources: Broockman and Kalla, Dec. 15, 2023, PDF pages 1 and 6 to 14; NSF award 1917993; Yale News; Biden for President, reports to the FEC. Marks are ours.', MUTE)):
        y += 74
        t(L, y, s, 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
