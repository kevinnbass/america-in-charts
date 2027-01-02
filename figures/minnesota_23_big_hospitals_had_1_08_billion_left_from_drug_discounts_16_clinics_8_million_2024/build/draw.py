#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
T = count(); S = {r[0]: r[1] for r in T['summary.tsv']}; H = T['hospitals.tsv'][1:]
BIG, POOR = int(S['Left to the 23 big hospitals, dollars']), int(S['Left to the 16 clinics for the poor, dollars'])
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ['Drugs discounted to help the', 'poor left hospitals $1 billion'], 250) + 40
    c.t(L, y, '23 big hospitals in Minnesota in 2024, the discount drugs', 84, INK2); y += 140
    g = T['groups.tsv']; r = dict(zip(g[0], next(x for x in g[1:] if x[0] == 'Big general hospitals'))); spent, run = int(r['paid_for_the_drugs']), int(r['running_the_program']); top = max(spent, BIG)
    for v, big, who, col, txt, z in ((spent, f'${spent / 1e9:.2f} billion', 'paid for the drugs', INK2, INK2, 130), (run, f'${run / 1e6:.0f} million', 'paid to run the program', INK2, INK2, 130), (BIG, f'${BIG / 1e9:.2f} billion', 'left after that', ACC, ACCT, 230)):
        b = c.t(L, y + z * 0.86, big, z, txt, 750, 'ls'); c.t(b[2] + 44, y + z * 0.86, who, 92, txt, 650, 'ls')
        h = 150 if z < 200 else 330; c.d.rectangle([L, y + z * 0.86 + 44, L + (R - L) * v / top, y + z * 0.86 + 44 + h], fill=col); y += int(z * 0.86 + 44 + h + 62)
    c.rule(y); y += 50
    c.t(L, y, "The North Carolina treasurer's report on such hospitals:", 84, INK2); y += 125
    for q in ('"no legal obligation to pass', 'these discounts on to patients"'):
        f = font('n', 168, 700); n = c.d.textlength(q, font=f); c.d.rectangle([L - 10, y - 8, L + n + 14, y + 180], fill=MARK); c.d.text((L, y), q, font=f, fill=INK); y += 196
    y += 45
    c.foot(y, ['As the hospitals report it, not audited, with their estimate of missing payments.', 'The report has nothing on how the money is used.', 'Sources: Minnesota Department of Health, February 27, 2026, Table 3, page 20;', 'North Carolina State Treasurer, report of May 2024, page 5.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['One hospital had $335 million left', 'from drugs discounted for the poor'], 236) + 24
    c.t(L, y, 'Left from the discount drugs in Minnesota, 2024, in millions of dollars', 80, INK2); y += 128
    x, step, top = 1660, 95, int(H[0][5]); w = R - x - 290; assert len(H) == 27
    for h in H:
        if h[3] == 'Clinics': continue
        v = int(h[5]); poor = h[3] == 'Clinics'; m = y + 42
        if poor: y += 14; m += 14; c.d.rectangle([L - 14, y - 4, R, y + 90], fill=MARK)
        b = c.t(L, m, h[2], 68, INK, 750 if poor else 600, 'lm')
        if not poor: c.t(x - 40, m, h[4], 58, MUTE, 400, 'rm'); assert b[2] < x - 40 - c.d.textlength(h[4], font=font('i', 58)) - 20, h
        e = x + w * v / top; c.d.rectangle([x, y + 6, e, y + 78], fill=INK if poor else ACC)
        c.t(e + 24, m, f'${v / 1e6:.1f}', 72, INK if poor else ACCT, 750, 'lm'); y += step
    y += 32
    c.foot(y, ['The 26 names are about 90 percent of the state total. Net, self-reported, not audited,', "without estimates of missing payments. Some are children's, rural or special centers.", 'Source: Minnesota Department of Health, February 27, 2026, pages 20 and 42 to 44.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
