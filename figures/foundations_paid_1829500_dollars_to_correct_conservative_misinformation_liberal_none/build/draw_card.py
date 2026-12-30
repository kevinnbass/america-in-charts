"""Draws CARD.png and three previews: a foundation's own words cut out of its tax return, and every gift with those words."""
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

    G, N, Q = table('the_25_gifts'), {r['what']: r['count'] for r in table('what_was_counted')}, table('quotations')
    usd = lambda r: int(r['paid'].strip('$').replace(',', ''))
    S = [r for r in G if r['giver'] == 'The Streisand Foundation']
    total, court = sum(map(usd, G)), [r for r in Q if r['what'] == 'the Supreme Court']
    now = [r for r in S if r['tax year'] == '2021']
    watch = [r for r in Q if r['what'] == "the right's watchdog"]
    need(len(G) == 25 and total == 1829500 and len(S) == 5 and len(now) == len(court) == 1 and N['lines with "liberal misinformation"'] == '0', 'the gifts')

    def crop(name, y, width, side):
        """the cut-out in a white frame, the money beside it"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS)
        h = z.height+84
        d.rectangle((L, y, L+width+84, y+h), fill='#bdb6a6')
        d.rectangle((L+4, y+4, L+width+80, y+h-4), fill='white')
        im.paste(z, (L+42, y+42))
        side(L+width+84+80, y, h)
        return y+h

    t(L, 236, f'${total/1e6:.1f} million to correct', 236, 600, serif=True, width=RR-L)
    t(L, 476, '“conservative misinformation”.', 236, 600, RUST, serif=True, width=RR-L)
    t(L, 716, 'For liberal: nothing.', 236, 600, serif=True, width=RR-L)
    n = int(N['gift lines in the electronic tax returns'].replace(',', ''))/1e6
    t(L, 850, f'What foundations wrote on their tax returns, beside their gifts to Media Matters. {n:.1f} million gifts searched.', 72, 450, SEC, width=RR-L)
    d.line((L, 902, RR, 902), fill=INK, width=4)
    t(L, 1006, '1  Barbra Streisand’s foundation, in its tax return for 2021', 78, 780, width=RR-L)

    def first(x, y, h):
        m = y+h//2
        t(x, m-98, now[0]['paid'], 250, 700, RUST, serif=True, width=RR-x)
        t(x, m+12, 'to Media Matters in 2021', 64, 600, SEC, width=RR-x)
        t(x, m+214, f'${sum(map(usd, S)):,}', 170, 700, serif=True, width=RR-x)
        t(x, m+304, 'in five gifts to the group', 64, 600, SEC, width=RR-x)
    y = crop('purpose_2021.png', 1050, 2300, first)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  The same words in ten years of tax returns: 25 gifts against 0', 78, 780, width=RR-L)
    y += 214
    z = t(L, y, '“Conservative misinformation”', 78, 750, RUST)
    t(L+z+36, y, f'{len(G)} gifts, ${total:,}. One box is one gift.', 66, 500, SEC, width=RR-L-z-36)
    years = [str(k) for k in range(2016, 2026)]
    col, bw, bh, step = 340, 322, 100, 110
    top = max(sum(r['tax year'] == k for r in G) for k in years)
    base = y+40+top*step
    for k, yr in enumerate(years):
        x = L+k*col+(RR-L-10*col)//2
        for i, r in enumerate(sorted((r for r in G if r['tax year'] == yr), key=lambda r: (r not in S, usd(r)))):
            b, own = base-i*step, r in S
            d.rectangle((x+9, b-bh, x+9+bw, b), fill=RUST if own else PALE)
            t(x+9+bw/2, b-26, r['paid'].replace('$1,000,000', '$1 million'), 70, 700, 'white' if own else INK, 'm', width=bw-16)
        t(x+9+bw/2, base+76, yr, 66, 600, SEC, 'm')
    d.line((L, base+6, RR, base+6), fill=INK, width=4)
    y = base+160
    d.rectangle((L+9, y-46, L+63, y+8), fill=RUST)
    z = t(L+84, y, 'Barbra Streisand’s foundation', 62, 550, SEC)
    d.rectangle((L+84+z+70, y-46, L+84+z+124, y+8), fill=PALE)
    t(L+84+z+145, y, f"{int(N['foundations that gave them'])-1} other foundations", 62, 550, SEC)
    y += 140
    z = t(L, y, '“Liberal misinformation”', 78, 750)
    t(L+z+36, y, '0 gifts, $0. Progressive or Democratic: 0, too.', 66, 500, SEC, width=RR-L-z-36)
    y += 40
    for k in range(10):
        x = L+k*col+(RR-L-10*col)//2
        d.rectangle((x+9, y, x+9+bw, y+bh), outline='#bdb6a6', width=4)
        t(x+9+bw/2, y+76, '0', 74, 700, MUTE, 'm')
    y += bh+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '3  And in 2024 the same foundation paid for something larger', 78, 780, width=RR-L)

    def second(x, y, h):
        m = y+h//2
        t(x, m+30, court[0]['paid'], 250, 700, RUST, serif=True, width=RR-x)
        t(x, m+140, 'to Global Impact', 64, 600, SEC, width=RR-x)
    y = crop('purpose_2024.png', y+150, 2300, second)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The words are nearly Media Matters’ own: the group calls itself progressive and speaks of “correcting conservative misinformation”.', SEC),
                   (f'The right pays for a watchdog, too: one foundation gave the Media Research Center {watch[0]["paid"]} a year, six times,', SEC),
                   ('to “expose and neutralize the propaganda arm of the Left: the national news media”. The zero stands for the words above only.', SEC),
                   ('Sources: electronic tax returns at the IRS, 2014 to 2025; 2025 isn’t complete. Passages: the returns’ data, drawn in a browser. Yellow is ours.', MUTE)):
        y += 72
        t(L, y, s, 56, 450, col, width=RR-L)
    y += 60
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
