#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CASES, LEGAL, CRIME, CLEAN, KEPT, rows
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('IRS, bank money seized over split cash, fiscal 2012 to 2014', [f'In {LEGAL} of {CASES} IRS seizures,', 'the money was legal'], ["Each square is one case that the IRS's inspector general checked"]) + 30
    cols = 21; step = (R - L) / cols; side = step - 20; assert LEGAL % cols == 0
    def squares(n, y, col):
        for k in range(n): x = L + (k % cols) * step; v = y + (k // cols) * step; c.d.rounded_rectangle([x, v, x + side, v + side], 14, fill=col)
        return y + -(-n // cols) * step
    b = c.t(L, y, str(LEGAL), 210, ACCT, 700); c.t(b[2] + 40, b[3], 'legal money', 104, ACCT, 600, 'ls'); y = b[3] + 50
    y = squares(LEGAL, y, ACC) + 50; last = squares(CRIME, y, GREY); c.t(L + (CRIME % cols) * step + 30, last - step + side / 2, f'{CRIME}: a crime behind the money', 104, INK2, 600, 'lm')
    y = last + 45; c.t(L, y, f'The government kept ${KEPT} million from {CLEAN} of the {LEGAL}.', 104, INK, 650); y += 185
    c.foot(y, ["Splitting cash to dodge the bank's report is a crime of its own. In 23 more cases the", "inspector couldn't tell. The IRS disputed the $17.1 million finding. Source: Treasury", 'Inspector General for Tax Administration, report 2017-30-025, March 30, 2017, pp. 8-13.'], 'CARD.png')
def card2():
    c = Card(); y = c.head("The inspector general's report, 2017", ["The IRS's inspector general:", f'legal money in {LEGAL} of {CASES} cases'], ['The sentences as they stand on pages 9 and 10 of the report']) + 40
    words = rows('report_words_on_the_pictures.tsv')
    for n, name, text in ((9, 'report_page_9.png', 'In the other 252 (91 percent) of the 278 cases, we did not find evidence that the structured funds came from an illegal source or involved any other illegal activity.'), (10, 'report_page_10.png', 'In these 231 cases, $17.1 million was seized and forfeited to the Government.')):
        g = Image.open(f'{ROOT}/sources/{name}').convert('RGB'); V = [r for r in words if r[0] == name]; T = text.split(' '); k = next(i for i in range(len(V)) if [v[5] for v in V[i:i + len(T)]] == T)
        m = Image.new('RGB', g.size, 'white'); e = ImageDraw.Draw(m); lines = {}
        for v in V[k:k + len(T)]: x0, y0, x1, y1 = map(int, v[1:5]); lines.setdefault(y0, []).append((x0, y1, x1))
        for y0, q in lines.items(): e.rectangle([min(a[0] for a in q) - 8, y0 - 8, max(a[2] for a in q) + 8, q[0][1] - 2], fill=MARK)
        g = ImageChops.multiply(g, m); c.t(L, y, f'Page {n}', 78, MUTE, 600); y += 120
        c.d.rectangle([L - 24, y - 24, L + g.width + 24, y + g.height + 24], fill='white', outline=GREY, width=4); c.i.paste(g, (L, y)); y += g.height + 95
    c.foot(y, ['"Structured" means: cash split to keep the bank from reporting it, a crime of its own.', 'In 21 of the 252 cases the IRS did establish a tax violation. The IRS objected that the', "law didn't ask where the money came from. Source: Treasury Inspector General for Tax", 'Administration, report 2017-30-025, March 30, 2017.'], 'CARD_2.png')
card1(); card2()
