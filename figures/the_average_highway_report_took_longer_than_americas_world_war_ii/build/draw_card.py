"""Draws CARD.png: every one of the 1,903 reports as one mark on a line of years, from tables/statements.tsv.
python3 -B build/draw_card.py OUT_FOLDER      (needs pillow; the fonts lie in build/fonts)"""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#b9b2a2'
TITLE = [[('America\u2019s war took 3.7 years.', INK)], [('The average highway report took 6.9.', RUST)]]
WAR, BIN, MAXY = 1365, 73, 24            # days of the war; one column is a fifth of a year (73 days)


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def main(out):
    rows = list(csv.DictReader((HERE.parent/'tables'/'statements.tsv').open(encoding='utf-8'), delimiter='\t'))
    days = [(int(r['days']), r['agency'] == 'FHWA') for r in rows]
    mean = sum(d for d, h in days if h)/sum(h for d, h in days)/365
    cols = {}
    for d, h in days:
        cols.setdefault(max(0, (d-1)//BIN), []).append(h)
    step = (R-L)/(MAXY*365/BIN)
    dot, tall = step-5, max(len(v) for v in cols.values())
    sy = 17.2                                     # height of one mark with its gap
    top = 985
    base = round(top+tall*sy)
    H = base+430
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    y = 60
    for line in TITLE:
        y += 172
        x = L
        for s, c in line:
            g.text((x, y), s, font=font(164, 650, True), fill=c, anchor='ls')
            x += font(164, 650, True).getlength(s)
    X = lambda yr: L+yr*365/BIN*step
    g.text((L, y+122), 'Each mark is one federal environmental report finished from 2010 to 2024.', font=font(66, 520), fill=SEC, anchor='ls')
    ly = y+226
    g.rectangle((L, ly-44, L+44, ly), fill=RUST)
    g.text((L+64, ly), '160 by the Highway Administration', font=font(66, 650), fill=INK, anchor='ls')
    g.rectangle((L+1330, ly-44, L+1374, ly), fill=GRAY)
    g.text((L+1394, ly), '1,743 by all other agencies', font=font(66, 650), fill=INK, anchor='ls')
    for k, v in cols.items():
        v = sorted(v, reverse=True)               # highways at the bottom
        for i, h in enumerate(v):
            x0 = L+k*step+2.5
            y1 = base-i*sy
            g.rectangle((x0, y1-sy+3.5, x0+dot, y1), fill=RUST if h else GRAY)
    g.line((L, base+6, R, base+6), fill=INK, width=5)
    for yr in (0, 5, 10, 15, 20):
        g.line((X(yr), base+6, X(yr), base+30), fill=INK, width=5)
        g.text((X(yr) if yr else L, base+100), f'{yr} years' if yr else '0', font=font(66, 560), fill=SEC, anchor='ms' if yr else 'ls')
    def mark(yr, ytop, big, small, c):
        g.line((X(yr), ytop, X(yr), base+4), fill=PAPER, width=14)
        g.line((X(yr), ytop, X(yr), base+4), fill=c, width=10)
        g.text((X(yr)+34, ytop+74), big, font=font(92, 700), fill=c, anchor='ls')
        for i, s in enumerate(small):
            g.text((X(yr)+34, ytop+158+i*78), s, font=font(66, 540), fill=INK, anchor='ls')
    mark(1, 690, '1 year', ['Washington in 1981:', '\u201conly about 12 months\u201d'], INK)
    mark(WAR/365, 1160, '3.7 years', ['America in World War II'], INK)
    mark(mean, 1500, f'{mean:.1f} years', ['The average highway report'], RUST)
    f = font(48, 500)
    for i, s in enumerate(['From the first public notice to the final report. 39 of the 160 highway reports took no longer than the war.',
                           '1981: White House guidance for \u201clarge complex energy projects\u201d, later withdrawn. War: Dec. 7, 1941 to Sept. 2, 1945.',
                           'Source: White House Council on Environmental Quality, January 2025.']):
        g.text((L, base+200+i*64), s, font=f, fill=SEC, anchor='ls')
    out = Path(out)
    im.save(out/'CARD.png')
    for w in (390, 1000):
        im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS).save(out/f'CARD_{w}.png')
    print('ok', im.size, 'marks', len(days), 'tallest column', tall, 'average', round(mean, 3))


if __name__ == '__main__':
    main(sys.argv[1])
