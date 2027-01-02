#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CARD, count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GRAY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#b9b3a6', '#6f6a60'
W, L, R = 3000, 135, 2865
T = count(); OPS = {r[1]: r for r in T['operations.tsv'][1:]}; MULT = T['multiples.tsv'][1:]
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
NAMES = {'19318': 'Breast reduction', '63047': 'Back surgery, nerves freed', '49650': 'Hernia repair', '47562': 'Gallbladder removal', '27447': 'Knee replacement', '44970': 'Appendix removal'}
usd = lambda x: f'${int(float(x) + .5):,}'
def card1():
    c = Card(); y = c.title(75, ['Congress wrote a blank check', 'for helping at surgery'], 250) + 40
    c.t(L, y, 'For the person who assists the surgeon, late 2025, middle of the cases', 84, INK2); y += 140
    c.d.rectangle([L, y + 8, L + 62, y + 70], fill=GRAY); b = c.t(L + 90, y, 'Normal price', 78, INK, 650); x = b[2] + 110
    c.d.rectangle([x, y + 8, x + 62, y + 70], fill=ACC); c.t(x + 90, y, "The arbiter's award", 78, ACCT, 650); y += 165
    top = max(float(OPS[k][4]) for k in CARD); full = R - L - 480
    for k in CARD:
        r = OPS[k]; q, p = float(r[3]), float(r[4])
        b = c.t(L, y, NAMES[k], 92, INK, 650); c.t(b[2] + 30, y + 18, f'{r[2]} cases', 70, MUTE); y += 122
        w = full * q / top; c.d.rectangle([L, y, L + max(w, 1), y + 66], fill=GRAY); c.t(L + w + 28, y + 33, usd(q), 84, GRAY, 700, 'lm'); y += 88
        w = full * p / top; c.d.rectangle([L, y, L + w, y + 116], fill=ACC); c.t(L + w + 28, y + 58, usd(p), 116, ACCT, 750, 'lm'); y += 172
    s = OPS['59514']; y += 10
    c.foot(y, [f'Not everywhere so wild: at a C-section, {usd(s[3])} and {usd(s[4])} ({s[2]} cases). Marking an assistant is', 'voluntary, and half of the 1,080 marked cases are around New York. Normal price: what that insurer', 'usually agrees to pay, as the one who files reports it. In August 2026 a court called such prices', '"artificially low". An award is no proof of payment.', 'Source: Centers for Medicare & Medicaid Services, arbitration case file, October to December', '2025, as of July 22, 2026. Own count.'], 'CARD.png')
def card2():
    names = ['Less than normal', '1 to 2 times', '2 to 3 times', '3 to 5 times', '5 to 10 times', '10 to 20 times', '20 to 50 times', '50 to 100 times', '100 times or more']; rows = MULT[:9]; ten = float(MULT[10][2]); assert 19 < ten < 20
    c = Card(); y = c.title(75, ['One award in five was ten times', 'the normal price or more'], 250) + 40
    c.t(L, y, 'All awards of 2025 whose price the government shows, in percent', 84, INK2); y += 165
    x = 1130; step = (R - x - 330) / 22
    for i, (n, r) in enumerate(zip(names, rows)):
        v = float(r[2]); hot = i >= 5
        if i == 5: y += 26
        c.t(L, y + 73, n, 88, INK, 650 if hot else 400, 'lm'); c.d.rectangle([x, y, x + v * step, y + 146], fill=ACC if hot else PALE); c.t(x + v * step + 30, y + 73, f'{v:.1f}', 108, ACCT if hot else INK, 750, 'lm')
        if i == 5: y0 = y
        y += 182
    bx = 2085; c.d.rectangle([bx, y0, bx + 10, y - 36], fill=ACC); m = (y0 + y - 36) // 2; c.t(bx + 55, m - 70, f'{ten:.1f}%', 230, ACCT, 750, 'lm'); c.t(bx + 55, m + 90, 'ten times or more', 84, ACCT, 650, 'lm')
    y += 30
    c.foot(y, ['4,396,412 of 5,783,034 awards; the others show no price, or a normal price of $1 or less.', 'Normal price: what that insurer usually agrees to pay, as the one who files reports it.', 'In August 2026 a court called such prices "artificially low".', 'Source: Centers for Medicare & Medicaid Services, four arbitration case files for 2025,', 'as of January 21 and July 22, 2026. Own count.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
