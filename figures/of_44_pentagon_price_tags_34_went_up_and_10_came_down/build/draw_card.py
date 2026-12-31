"""draw_card.py OUT.png : draws the price change of all 44 programs of tables/programs.tsv, one bar each, on one dollar scale, largest raise on top.
Red to the right: the later price is higher. Gray to the left: it is lower. Needs Pillow; the same table gives the same picture."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RED, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#8f897b'
STEP, BAR, LEAD, COL = 46, 34, 100, 1420
NAMES = {'28': 'Future Combat Systems', '36': 'Joint Strike Fighter', '69': 'Virginia submarines', '67': 'V-22 aircraft', '21': 'Atlas and Delta rockets',
         '11': 'C-130J planes', '60': 'Missile-warning satellites', '13': 'C-5 cargo plane refit', '31': 'H-1 helicopters', '23': 'Marine landing craft'}


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def main(out):
    rows = [r for r in csv.DictReader((HERE.parent/'tables'/'programs.tsv').open(encoding='utf-8'), delimiter='\t') if r['change_million'] not in ('', '0.0')]
    rows.sort(key=lambda r: -float(r['change_million']))
    v = [float(r['change_million'])/1000 for r in rows]
    up, down = sum(x for x in v if x > 0), -sum(x for x in v if x < 0)
    k = 26.5                                                # pixels for $1 billion
    x0 = L+140
    top = 60+2*200+40+2*84+70
    H = 3400
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    y = 60
    tf = font(196, 650, True)
    n_up = sum(x > 0 for x in v)
    for line in ([('By 2008, ', INK), (f'{n_up} of {len(v)}', RED), (' Pentagon', INK)], [('price tags ', INK), ('had gone up', RED)]):
        y += 200
        x = L
        for s, c in line:
            g.text((x, y-24), s, font=tf, fill=c, anchor='ls')
            x += tf.getlength(s)
    y += 20
    for s in ('Each bar is a weapons program: how far its price had moved', 'from the first estimate by the auditors\' report of 2008.'):
        y += 84
        g.text((L, y), s, font=font(72, 520), fill=SEC, anchor='ls')
    nf, pf = font(70, 650), font(70, 480)
    ends = []
    for i, x in enumerate(v):
        m = top+i*STEP+STEP/2
        a, b = sorted((x0, x0+x*k))
        g.rectangle((a, m-BAR/2, max(b, a+3), m+BAR/2), fill=RED if x > 0 else GRAY)
        ends.append((b, m))
    g.line((x0, top-6, x0, top+len(v)*STEP+6), fill=INK, width=4)
    for i, r in enumerate(rows[:10]):
        b, m = ends[i]
        ty = top+STEP/2+i*LEAD
        g.line((b+14, m, COL-70, ty, COL-18, ty), fill=RULE, width=5)
        lx = COL
        n = NAMES[r['no']]
        a, z = (float(r[c])/1000 for c in ('first_price_million', 'later_price_million'))
        g.text((lx, ty), n, font=nf, fill=INK, anchor='lm')
        g.text((lx+nf.getlength(n)+26, ty), f'${a:.0f} to ${z:.0f} billion', font=pf, fill=SEC, anchor='lm')
    big = font(250, 650, True)
    lab = font(84, 600)
    y1 = top+29*STEP
    g.text((COL, y1), f'${up:.0f} billion', font=big, fill=RED, anchor='ls')
    g.text((COL+8, y1+96), 'in raises', font=lab, fill=RED, anchor='ls')
    y2 = top+40*STEP
    g.text((COL, y2), f'${down:.0f} billion', font=big, fill='#6d675b', anchor='ls')
    g.text((COL+8, y2+96), 'in cuts', font=lab, fill='#6d675b', anchor='ls')
    f = font(50, 500)
    same = sum(float(r['change_million']) for r in rows if float(r['change_million']) > 0 and r['units_bought'] in ('same', 'fewer'))/1000
    y = top+len(v)*STEP+30
    for s in (f'2008 dollars. ${same:.0f} billion of the raises was for the same number of weapons, or fewer. The C-130J rose with a bigger',
              'order, 11 planes to 87. All 44 of 72 programs for which the report prints a change. Our sums. Source: GAO-08-467SP.'):
        y += 66
        g.text((L, y), s, font=f, fill=SEC, anchor='ls')
    im = im.crop((0, 0, W, round(y+60)))
    im.save(out)
    for w in (390, 1000):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(Path(out).with_name(f'{Path(out).stem}_{w}.png'))
    print(im.size, len(v), n_up, up, down, same)


if __name__ == '__main__':
    main(sys.argv[1])
