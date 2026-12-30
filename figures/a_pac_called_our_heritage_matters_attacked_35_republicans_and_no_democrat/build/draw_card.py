"""Draws CARD.png and three previews: the 35 Republicans that one PAC attacked, its mailer, its texts, its donors and one sum that stands in two tax returns."""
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


def num(s):
    return float(s.strip('$').replace(',', ''))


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
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.25, serif=True):
        f, line = font(size, w, serif), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, ''
            line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    R, G, Q, S = table('races_2026'), table('donors'), table('quotations'), table('chain_of_documents')
    K = {r['what']: r['count'] for r in table('what_was_counted')}
    need(len(R) == 35 and K['Republicans attacked in 2026'] == '35' and K['Democrats attacked in 2026'] == '0', 'the 35')
    said = ' '.join(q['exact words'] for q in Q)
    gave = {}
    for g in G:
        gave[g['donor']] = gave.get(g['donor'], 0)+num(g['dollars'])
    same = [s['dollars'] for s in S if s['year'] == '2025']
    need(len(same) == 2 and same[0] == same[1], 'the two sums')
    need('$%.1f' % (num(K['spent on the 35 races'])/1e6) == '$8.5', 'spent')

    t(L, 206, 'A PAC called “Our Heritage Matters”', 200, 600, serif=True, width=RR-L)
    t(L, 412, 'attacked 35 Republicans and no Democrat', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'It spent $8.5 million in the election of November 2026. A month after the vote it named its donors.', 64, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)
    t(L, 660, '1  All 35, and the dollars it spent against each', 70, 780)
    # one row a Republican, one scale
    y0, step, xb = 716, 66, 1210
    scale = (RR-190-xb)/max(num(r['dollars against']) for r in R)
    for i, r in enumerate(R):
        c, v = y0+step*i+step/2, num(r['dollars against'])
        n = d.textlength(r['Republican'], font=font(54, 640))
        d.text((L, c), r['Republican'], fill=INK, font=font(54, 640), anchor='lm')
        s = 46
        while d.textlength(r['where'], font=font(s, 450)) > xb-L-n-46:
            s -= 1
        need(s >= 44, r['where'])
        d.text((L+n+22, c), r['where'], fill=MUTE, font=font(s, 450), anchor='lm')
        d.rectangle((xb, c-21, xb+v*scale, c+21), fill=RUST)
        d.text((xb+v*scale+18, c), f'${v/1000:,.0f}K', fill=INK, font=font(50, 600), anchor='lm')
    low = y0+step*35
    # the free corner: the count, the mailer, the texts
    x, w = 1980, RR-1980
    y = 1500
    z = t(x-14, y, '35', 480, 700, RUST, serif=True)
    x0 = x+z+150
    t(x0, y, '0', 480, 700, INK, serif=True)
    t(x, y+84, 'Republicans', 76, 700, RUST)
    t(x0, y+84, 'Democrats', 76, 700, INK)
    y += 210
    t(x, y, '2  What its ads said', 70, 780)
    t(x, y+76, 'Mailer in Arizona, as The Arizona Republic quotes it', 50, 550, SEC, width=w)
    y += 110
    with Image.open(ROOT/'build/crops/mailer.png') as p:
        p = p.convert('RGB')
        k = (w-46)/p.width
        p = p.resize((round(p.width*k), round(p.height*k)), Image.Resampling.LANCZOS)
    d.rectangle((x, y, RR, y+p.height+40), fill='#bdb6a6')
    d.rectangle((x+3, y+3, RR-3, y+p.height+37), fill=p.getpixel((2, 2)))
    im.paste(p, (x+23, y+20))
    y += p.height+40
    t(x, y+92, 'Texts in Ohio, found by CNN, quoted by Raw Story', 50, 550, SEC, width=w)
    s = 'STOP liberals and Fake Republicans from TAKING OUR GUNS'
    need(s in said, 'the texts')
    y = para(x, y+204, '“'+s+'”', 104, w, 600, lh=1.14)
    need(y-60 < low, f'corner {y} {low}')
    y = low+34
    d.line((L, y, RR, y), fill=INK, width=4)
    # who paid | the same sum
    xm, wl = 1980, 1700
    t(L, y+96, '3  Who paid, as the reports print it', 70, 780, width=wl)
    t(xm, y+96, '4  The same sum in two tax returns', 70, 780, width=RR-xm)
    yy = y+206
    pal = ((2026, 'Patriotic Duty Initiative'), (2026, 'Defund the Radicals'), (2024, 'Stop China Now'))
    for yr, name in pal:
        s = f'${gave[name]/1e6:.1f} million'
        t(L, yy, '“'+name+'”', 78, 640, RUST, serif=True)
        t(L+wl-40, yy, s, 78, 700, INK, 'r', serif=True)
        what = 'to Our Heritage Matters, 2026' if yr == 2026 else 'to a PAC called “Save Western Culture”, 2024: 20 Republicans attacked'
        t(L, yy+64, what, 48, 450, SEC, width=wl-40)
        yy += 176
        if name != pal[-1][1]:
            d.line((L, yy-86, L+wl-40, yy-86), fill=RULE, width=3)
    need(K['Republicans attacked in 2024'] == '20', '2024')
    yy = y+206
    for a, b in (('Stop China Now', 'paid out in 2025, to affiliates it doesn’t name'), ('Defund the Radicals', 'received in 2025, from related groups it doesn’t name')):
        t(xm, yy, a, 62, 700)
        t(RR, yy+24, same[0], 118, 700, RUST, 'r', serif=True)
        t(xm, yy+92, b, 48, 450, SEC, width=RR-xm)
        yy += 210
        d.line((xm, yy-82, RR, yy-82), fill=RULE, width=3)
    t(xm, yy, 'That the two sums match is our arithmetic.', 48, 550, SEC, width=RR-xm)
    y = y+206+176*2+64+56
    d.line((L, y, RR, y), fill=INK, width=4)
    need(K['from a Republican PAC to Enough Promises Ohio'] == '$2,600,000', 'the other side')
    for s, wt, col in (('Republican groups do this, too: $2.6 million of their money went to a PAC that pushed a socialist in Ohio’s Senate race.', 500, INK),
                       ('The PAC’s treasurer has worked for Republican parties, and its address is the same as that of Utah’s Republican Party.', 500, INK),
                       ('Whose money it was isn’t public. Nothing here shows that it decided a race. In 26 of the 35 races the PAC also backed a third candidate, with $4.5 million.', 450, SEC),
                       ('Sources: Federal Election Commission, report no. 2059149, 778 lines; five lines marked as “support” for a Republican and one double line are left out. IRS, Forms 990.', 450, MUTE)):
        y += 72
        t(L, y, s, 50, wt, col, width=RR-L)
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
