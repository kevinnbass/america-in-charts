#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, UH, facts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
W, L, R = 3000, 135, 2865
F = facts(UH)
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.h = 3750
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Medicare Advantage, June 2024', ['UnitedHealth reversed 1,022 of', '1,025 appealed nursing home denials'], ['Each dot is one appealed denial of skilled nursing care,', 'usually a short nursing home stay after a hospital'])
    y += 70; c.t(L, y + 250, f'{F["reversed"]:,}', 290, ACCT, 700, 'ls'); c.t(L + 8, y + 395, 'reversed', 100, INK2, 600, 'ls')
    c.t(R, y + 250, f'{F["upheld"]}', 290, INK, 700, 'rs'); c.t(R, y + 395, 'upheld', 100, INK2, 600, 'rs'); y += 490
    cols, rows = 41, 25; assert cols * rows == F['appealed']; g = (R - L) / cols; r = g * .41
    for n in range(F['appealed']):
        col, row = divmod(n, rows); up = n >= F['appealed'] - F['upheld']; x = L + g * (col + .5); yy = y + g * (rows - 1 - row + .5); q = r; c.d.ellipse([x - q, yy - q, x + q, yy + q], fill=INK if up else ACC)
    c.foot(int(y + g * rows + 60), [f'{F["denied"]:,} requests were denied that month. {F["not_appealed"]:,} denials had no appeal. Papers that arrive', "late can be one reason for a reversal. Counted by the health department's inspector", 'general from insurer data. Source: HHS OIG, OEI-09-24-00331, June 2026, p. 16.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Medicare Advantage, June 2024', ['Four in five UnitedHealth nursing', "home denials weren't appealed"], [f'What followed the {F["denied"]:,} denials of skilled nursing care,', 'usually a short nursing home stay after a hospital'])
    base, top, full = 2960, y + 330, F['not_appealed']; g = (R - L) / 3; b = 620
    for i, (k, l, col, ink) in enumerate((('not_appealed', 'not appealed', ACCT, ACCT), ('reversed', 'reversed on appeal', PALE, INK), ('upheld', 'upheld on appeal', INK, INK))):
        mid = L + g * (i + .5); h = F[k] / full * (base - top); c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - 75, f'{F[k]:,}', 250, ink, 700, 'ms'); c.t(mid, base + 40, l, 92, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3160, ["Without an appeal, patients may have had nurses at home, paid themselves or gone", "without care. Counted by the health department's inspector general from insurer", 'data. Source: HHS OIG, OEI-09-24-00331, June 2026, pp. 3 and 16.']); c.save('CARD_2.png')
card1(); card2()
