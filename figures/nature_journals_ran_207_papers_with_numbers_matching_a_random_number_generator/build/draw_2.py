"""Draws CARD_2.png from tables/the_350_scores.tsv: python3 -IB build/draw_2.py OUT.png"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 120, 2880
PAPER, INK, SEC, LINE, RED = '#faf9f5', '#141413', '#4a4843', '#e1dcd0', '#c0391b'
TOP = "350 scores in the Alzheimer's study match a computer's random numbers"
BELOW = "The scores say how much each of 7 traits, such as age, counts in the study's AI model. They are not patients' test results."
STUDY, COMPUTER, ALL = 'THE STUDY: 25 published scores', 'THE COMPUTER: 25 random numbers in a row', 'ALL 350: red dots the study, black line the computer'
FOOT = "The 14 averages (7 traits, 2 models), which make the two deep dips, and 2 spreads are fitted to the scores. Within each group of 25, every rise and fall is the generator's (NumPy, seed 42). A match does not show how the numbers got into the paper."
SOURCE = 'Source: Nature Aging, May 2026, data of Figure 4a, as printed by Blacklight.'
FIRST = 6275                                              # the 25 in the two upper panels: UNet, Feature 0


def font(size, weight=500, serif=False):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), size)
    f.set_variation_by_axes([weight, 48] if serif else [24, weight])
    return f


def curl(s):
    return s.replace("'", '\u2019')


def scores():
    """place in the generator's sequence: (score, generator's number, fitted average, fitted spread)"""
    with (ROOT/'tables'/'the_350_scores.tsv').open(encoding='utf-8', newline='') as f:
        return {int(r['place']): tuple(float(r[k]) for k in ('score', 'generator_number', 'fitted_average', 'fitted_spread')) for r in csv.DictReader(f, delimiter='\t')}


def picture():
    S = scores()
    im = Image.new('RGB', (W, 4000), PAPER)
    g = ImageDraw.Draw(im)
    y = 70

    def text(x, at, s, f, c=INK, a='ls'):
        g.text((x, at), curl(s), font=f, fill=c, anchor=a)

    def para(s, f, lead, c=INK):
        nonlocal y
        rows, row = [], ''
        for w in s.split():
            t = (row+' '+w).strip()
            if f.getlength(curl(t)) > R-L:
                rows.append(row)
                row = w
            else:
                row = t
        for r in rows+[row]:
            y += lead
            text(L, y, r, f, c)

    para(TOP, font(196, 650, True), 204)
    y += 40
    para(BELOW, font(76), 102, SEC)
    y += 80
    D = range(FIRST, FIRST+25)
    a, c = S[FIRST][2:]
    x0, x1 = L+210, R-30
    zt = max(abs(S[d][1]) for d in D)*1.12
    for head, val, ticks, col, fmt, mid, half in (
            (STUDY, [S[d][0] for d in D], (.12, .16, .20, .24), RED, '{:.2f}', a, c*a*zt),
            (COMPUTER, [S[d][1] for d in D], (-2, -1, 0, 1, 2), INK, '{:g}', 0, zt)):
        y += 80
        text(L, y, head, font(84, 700), col)
        y += 40
        h = 620
        Y = lambda v: y+h/2-(v-mid)/half*h/2
        for t in ticks:
            if abs(t-mid) <= half:
                g.line((x0, Y(t), x1, Y(t)), fill=LINE, width=4)
                text(x0-30, Y(t), fmt.format(t).replace('-', '\u2212'), font(66), SEC, 'rm')
        P = [(x0+40+(x1-x0-80)*i/24, Y(v)) for i, v in enumerate(val)]
        g.line(P, fill=col, width=11, joint='curve')
        for x, v in P:
            g.ellipse((x-21, v-21, x+21, v+21), fill=col)
        y += h+50
    y += 80
    text(L, y, ALL, font(84, 700))
    y += 40
    h, xa, xb = 420, L+10, R-10
    top = max(v[0] for v in S.values())*1.03
    Y = lambda v: y+h-v/top*h
    Q = [(xa+(xb-xa)*k/349, S[6100+k]) for k in range(350)]
    g.line((xa, y+h, xb, y+h), fill=LINE, width=4)
    for x, s in Q:
        g.ellipse((x-10, Y(s[0])-10, x+10, Y(s[0])+10), fill='#e58a72')
    g.line([(x, Y(m*(1+k*z))) for x, (_, z, m, k) in Q], fill=INK, width=3)
    y += h+40
    para(FOOT, font(62), 82, SEC)
    para(SOURCE, font(62), 82, SEC)
    return im.crop((0, 0, W, round(y+80)))


def alt():
    S = scores()
    D = range(FIRST, FIRST+25)
    return curl('\n'.join([TOP+'.', BELOW,
        STUDY+' (red line): '+', '.join(f'{S[d][0]:.3f}' for d in D)+'.',
        COMPUTER+' (black line, the same rises and falls): '+', '.join(f'{S[d][1]:.2f}'.replace('-', '\u2212') for d in D)+'.',
        ALL+'. The dots lie on the line.', FOOT, SOURCE]))+'\n'


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    picture().save(sys.argv[1])
