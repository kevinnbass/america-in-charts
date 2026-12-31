"""draw_card.py OUT.png : draws every national emergency of tables/emergencies.tsv that is more than a year old as one line on one time axis.
Gray: the one year that the law gives it. Red: everything after that. The lines that are still on run to the right edge. Needs Pillow; the same table gives the same picture."""
import csv
import datetime as D
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RED, GRAY = '#faf9f5', '#141413', '#4a4843', '#dcd7ca', '#b03a1c', '#aaa498'
STEP, GAP, THICK = 22, 34, 14
TODAY = D.date(2026, 12, 3)                                       # the day of the register
BLOCKS = [('still on', 'still on', 118), ('ended later', 'ended later', 96), ('ended within the year', 'ended in time', 96)]
NAMES = {'1': 'Iran, Nov. 1979', '33': 'Attacks of Sept. 11, 2001', '44': 'North Korea, 2008',
         '7': 'Libya, 1986', '25': 'Burma, 1997', '64': 'COVID-19, 2020', '45': 'Swine flu, 2009'}


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def px(d):
    y = d.year+(d.timetuple().tm_yday-1)/365.25
    return L+(y-1979.5)*(R-L)/(2026.93-1979.5)


def main(out):
    day = D.date.fromisoformat
    rows = [r for r in csv.DictReader((HERE.parent/'tables'/'emergencies.tsv').open(encoding='utf-8'), delimiter='\t') if r['mark'] in [b[0] for b in BLOCKS]]
    n = {b[0]: sum(r['mark'] == b[0] for r in rows) for b in BLOCKS}
    past = n['still on']+n['ended later']
    im = Image.new('RGB', (W, 4000), PAPER)
    g = ImageDraw.Draw(im)
    g.text((L, 215), 'The law gives an emergency one year.', font=font(160, 650, True), fill=INK, anchor='ls')
    big, tail = f'{past} of {len(rows)}', ' outlived it.'
    bf = font(370, 650, True)
    g.text((L-8, 535), big, font=bf, fill=RED, anchor='ls')
    g.text((L-8+bf.getlength(big), 535), tail, font=font(230, 650, True), fill=RED, anchor='ls')
    g.text((L, 655), "A national emergency ends after a year unless it\u2019s renewed.", font=font(72, 560), fill=SEC, anchor='ls')
    x = L
    for s, c in (('One line for each.  ', SEC), ('Gray: its one year.  ', '#77716a'), ('Red: everything after.', RED)):
        f = font(72, 560 if c == SEC else 720)
        g.text((x, 752), s, font=f, fill=c, anchor='ls')
        x += f.getlength(s)
    y0 = 880
    bottom = y0+30+len(rows)*STEP+2*GAP
    af = font(66, 600)
    for d in range(1980, 2021, 10):
        g.line((px(D.date(d, 1, 1)), y0+14, px(D.date(d, 1, 1)), bottom+6), fill=RULE, width=4)
        g.text((px(D.date(d, 1, 1)), y0), str(d), font=af, fill=SEC, anchor='ls' if d == 1980 else 'ms')
    g.text((R, y0), 'today', font=af, fill=SEC, anchor='rs')
    y = y0+30
    for key, words, size in BLOCKS:
        part = sorted((r for r in rows if r['mark'] == key), key=lambda r: (r['declared'], int(r['no'])))
        top = y
        for r in part:
            m = y+STEP/2
            a, b = px(day(r['declared'])), px(day(r['one_year_later']))
            e = px(day(r['ended'])) if r['ended'] else R
            g.rectangle((a, m-THICK/2, max(min(b, e), a+10), m+THICK/2), fill=GRAY)
            if e > b:
                g.rectangle((b, m-THICK/2, max(e, b+4), m+THICK/2), fill=RED)
            r['at'] = (a, e, m)
            y += STEP
        hf = font(size, 750)
        hy = {'still on': y-250, 'ended later': y-150, 'ended within the year': y-70}[key]
        s = f'{n[key]} {words}'
        g.rectangle((L-6, hy-size*0.80, L+hf.getlength(s)+16, hy+size*0.22), fill=PAPER)
        g.text((L, hy), s, font=hf, fill=RED if key != 'ended within the year' else '#77716a', anchor='ls')
        nf = font(60, 620)
        for r in part:
            if r['no'] in NAMES:
                a, e, m = r['at']
                s = NAMES[r['no']]
                w = nf.getlength(s)
                if r['no'] == '1':                                # the oldest stands on top at the left edge: its name goes under it
                    g.rectangle((L-4, m+26, L+w+10, m+100), fill=PAPER)
                    g.text((L, m+64), s, font=nf, fill=INK, anchor='lm')
                else:
                    x, c = (e+22 if r['no'] == '45' else a-w-22), m+14                            # a little under its line: the lines above begin farther left
                    if any(q[0] < x+w and q[1] > x and abs(q[2]-c) < 28 for q in (k['at'] for k in part if 'at' in k and k is not r)):
                        raise SystemExit('A NAME COVERS A LINE: '+s)
                    g.rectangle((x-8, c-20, x+w+6, c+28), fill=PAPER)
                    g.text((x, c), s, font=nf, fill=INK, anchor='lm')
        y += GAP
    y = bottom+26
    for s in ('All declared under the law of 1976 at least a year before Dec. 3, 2026. "In time": within the first year.',
              'Most are sanctions on foreign governments and groups. Each year on takes a new public notice.',
              'Source: Brennan Center for Justice, register of declared national emergencies, Dec. 3, 2026.'):
        y += 60
        g.text((L, y), s, font=font(46, 500), fill=SEC, anchor='ls')
    H = y+60
    im = im.crop((0, 0, W, H))
    print(im.size, round(H/W, 3), n)
    im.save(out)
    for w, name in ((1000, 'preview1000.png'), (390, 'preview390.png')):
        im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS).save(Path(out).parent/name)


if __name__ == '__main__':
    main(sys.argv[1])
