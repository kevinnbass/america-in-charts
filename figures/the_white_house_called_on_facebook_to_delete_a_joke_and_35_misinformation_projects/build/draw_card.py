"""draw_card.py : draws CARD.png and its two small versions from the e-mail's own print and tables/the_35_projects.tsv."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
B = Path(__file__).resolve().parent
ROOT = B.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#a9a294'
# The print, word by word: line of the cut (top, bottom), then left and right of a run of words, and yellow or not.
L4, L5, L6, L7 = (154, 174), (174, 194), (194, 214), (213, 234)
ROWS = [[(L4, 523, 690, 0), (L5, 8, 216, 0)],
        [(L5, 216, 569, 0)],
        [(L5, 569, 640, 0), (L5, 640, 736, 1), (L6, 8, 164, 1)],
        [(L6, 164, 488, 0)],
        [(L6, 488, 721, 0), (L7, 8, 128, 0)],
        [(L7, 129, 421, 1)]]


def font(n, w, serif=False):
    f = ImageFont.truetype(str(B/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def projects():
    with (ROOT/'tables'/'the_35_projects.tsv').open(encoding='utf-8', newline='') as f:
        return [r['first_day'] for r in csv.DictReader(f, delimiter='\t')]


def passage():
    src = Image.open(B/'crops'/'facebook_email.png').convert('RGB')
    rows = []
    for row in ROWS:
        parts = []
        for (a, b), x0, x1, y in row:
            p = src.crop((x0, a-90, x1, b-90))
            if y:
                p = ImageChops.multiply(p, Image.new('RGB', p.size, YELLOW))
            parts.append(p)
        im = Image.new('RGB', (sum(p.width for p in parts), 21), 'white')
        x = 0
        for p in parts:
            im.paste(p, (x, 0)); x += p.width
        rows.append(im)
    w = max(r.width for r in rows)
    k = (R-L-130)/w
    out = Image.new('RGB', (R-L, round(len(rows)*21*k*1.04)+90), 'white')
    y = 45
    for r in rows:
        r = r.resize((round(r.width*k), round(21*k)), Image.Resampling.LANCZOS)
        out.paste(r, (65, round(y))); y += 21*k*1.04
    return out


def card():
    im = Image.new('RGB', (W, 3700), PAPER)
    g = ImageDraw.Draw(im)
    y, f = 60, font(196, 650, True)
    for line in ([("Biden\u2019s White House called on", INK)], [('Facebook to ', INK), ('delete a joke,', RUST)], [('Facebook wrote', INK)]):
        y += 204; x = L
        for s, c in line:
            g.text((x, y), s, font=f, fill=c, anchor='ls'); x += f.getlength(s)
    y += 128
    g.text((L, y), 'Facebook\u2019s e-mail of April 28, 2021, a draft for its two top executives', font=font(76, 520), fill=SEC, anchor='ls')
    y += 60
    p = passage()
    g.rectangle((L-4, y-4, R+4, y+p.height+4), fill=RULE)
    im.paste(p, (L, y)); y += p.height+150
    f = font(98, 640)
    g.text((L, y), 'At least 35 federal projects on misinformation', font=f, fill=INK, anchor='ls')
    y += 116
    g.text((L, y), 'among Americans: ', font=f, fill=INK, anchor='ls')
    g.text((L+f.getlength('among Americans: '), y), '33 began under Biden', font=f, fill=RUST, anchor='ls')
    days = projects()
    q = lambda d: (int(d[:4])-2015)*4+(int(d[5:7])-1)//3
    step = (R-L)/40; side = step-7
    base = y+90+8*step
    g.line((L, base+6, R, base+6), fill=INK, width=5)
    seen = {}
    for d in sorted(days):
        k = q(d); n = seen[k] = seen.get(k, 0)+1
        x0 = L+k*step+3; y1 = base-(n-1)*step
        g.rectangle((x0, y1-side, x0+side, y1), fill=RUST if d >= '2021-01-20' else GRAY)
    x = L+24*step+step*20/90
    for a in range(round(base-7.6*step), round(base), 28):
        g.line((x, a, x, a+14), fill=INK, width=6)
    f = font(76, 560)
    g.text((x-30, base-6.9*step), 'January 20, 2021', font=f, fill=INK, anchor='rm')
    for yr in (2015, 2017, 2019, 2021, 2023):
        g.text((L+(yr-2015)*4*step, base+94), str(yr), font=f, fill=SEC, anchor='ls')
    y = base+200
    for s in ('The e-mail\u2019s own print, its lines broken anew by us, the yellow is ours. Source: House Judiciary Committee,',
              'report of May 1, 2024, page 34. Projects: their own descriptions, three federal registers.'):
        g.text((L, y), s, font=font(50, 500), fill=SEC, anchor='ls'); y += 66
    return im.crop((0, 0, W, round(y+20)))


def pictures():
    c = card()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(c.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__':
    for n, i in pictures():
        i.save(ROOT/n); print(n, i.size)
