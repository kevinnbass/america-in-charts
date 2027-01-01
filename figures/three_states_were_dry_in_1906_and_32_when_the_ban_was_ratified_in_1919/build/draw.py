#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, COUNT, DRINK
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#a9a497'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def head(s, kick, title, z=232):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 40
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('United States, 1893 to January 1919', ['Three dry states in 1906.', 'Thirty-two by 1919.', 'Then all 48.'])
    c.t(L, y, 'States with a law against selling alcohol, at the end of each year', 84, INK2); top = y + 190; base = top + 1720
    n = len(COUNT); step = (R - L) / n; h = lambda v: v * (base - top - 120) / 32
    for i, (a, v) in enumerate(COUNT.items()):
        x = L + i * step; hot = a >= 1907
        c.d.rectangle([x + 8, base - h(v), x + step - 8, base], fill=ACC if hot else GREY)
        if a in (1893, 1906, 1913, 1915, 1916, 1917, 1918): c.t(x + step / 2, base - h(v) - 16, str(v), 132 if a in (1906, 1918) else 96, (ACCT if hot else INK2) if a != 1906 else INK, 700, 'mb')
        if a in (1893, 1900, 1906, 1913, 1918): c.t(x + step / 2, base + 24, str(a), 76, INK if a in (1906, 1918) else MUTE, 700 if a in (1906, 1918) else 400, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK)
    c.t(L, top + 150, 'January 16, 1919:', 92, ACCT, 700); c.t(L, top + 262, 'the ban is ratified', 92, INK, 600); c.t(L, top + 374, 'for the whole country', 92, INK, 600)
    c.t(L, base - h(7) - 290, '1893: the Anti-Saloon', 80, INK2, 500); c.t(L, base - h(7) - 190 - 6, 'League is founded', 80, INK2, 500)
    c.foot(base + 160, ['Counted from the year each law was adopted; some took effect later.', 'Sources: Anti-Saloon League Year Book 1919; Cherrington 1920.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('United States, the ban of 1920 to 1933', ['Drinking fell to 30%.', 'Then back up to 60 or 70%.'])
    c.t(L, y, 'Alcohol drunk, level before the ban = 100', 84, INK2); top = y + 330; base = top + 1500; h = lambda v: v * (base - top - 60) / 100
    for i, (k, lab) in enumerate((('before the ban', 'Before the ban'), ('start of the ban', 'Start of the ban'), ('some years later', 'Some years later'))):
        lo, hi = DRINK[k]; x = L + i * 940; x1 = x + 850; col = GREY if i == 0 else ACC
        if hi > lo: c.d.rectangle([x, base - h(hi), x1, base - h(lo)], fill='#e8b7a3')
        c.d.rectangle([x, base - h(lo), x1, base], fill=col)
        c.t((x + x1) / 2, base - h(hi) - 24, f'{lo}' if lo == hi else f'{lo} to {hi}', 190, INK2 if i == 0 else ACCT, 700, 'mb'); c.t((x + x1) / 2, base + 34, lab, 90, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 5], fill=INK)
    c.foot(base + 200, ['An estimate from deaths, mental health and crime records.', 'Just after the repeal it was about the same as late in the ban.', 'Source: Miron and Zwiebel, 1991.']); c.save('CARD_2.png')
card1(); card2()
