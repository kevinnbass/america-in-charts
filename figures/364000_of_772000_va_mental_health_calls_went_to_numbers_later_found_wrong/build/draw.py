#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, T1, CLINICS, share, DIRECTORY, WEB, BOTH, WRONG
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); m = T1['Mental health']
    y = c.head('15 VA medical centers, August 2024 through July 2025', [f"{m['attempts_to_inaccurate_numbers']:,} VA mental health calls", 'went to numbers later found wrong'], ["Share of veterans' calls to each kind of clinic that went to", 'a number inspectors found wrong in late 2025']) + 70
    x0, x1 = 800, R; X = lambda k: x0 + share(k) / 100 * (x1 - x0)
    c.t(x0, y, f"{m['attempts_to_inaccurate_numbers']:,} of {m['total_attempts']:,} calls", 92, INK, 600); y += 135
    for k in CLINICS:
        e = k == 'Mental health'; h = 480 if e else 150; c.t(L, y + h / 2, k, 96 if e else 92, INK, 700 if e else 600, 'lm')
        c.d.rectangle([x0, y, x1, y + h], fill=SOFT if e else '#efebe1'); c.d.rectangle([x0, y, X(k), y + h], fill=ACCT if e else GREY)
        if e: c.t(X(k) - 50, y + h / 2, f'{share(k):.0f}%', 330, PAPER, 700, 'rm'); c.t(x1 - 45, y + h / 2, 'all calls = 100%', 84, MUTE, 400, 'rm')
        else: c.t(X(k) + 35, y + h / 2, f'{share(k):.0f}%', 104, INK, 700, 'lm')
        y += h + (80 if e else 55)
    c.foot(y + 25, ['Calls, not people. Numbers were tested after the year ended. Counts are rounded.', '11 of the 15 centers were in the higher-complaint group. This is not a national rate.', 'The Veterans Crisis Line is not in this count.', 'Source: VA Office of Inspector General, July 23, 2026, table 1.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('15 VA medical centers, tested in late 2025', [f'{DIRECTORY} of the {WRONG} wrong numbers were', "only in VA operators' directories"], ['Where the wrong phone numbers of six kinds of clinics were listed']) + 110
    for i, (l, v, s) in enumerate((("Only in the operators' directories", DIRECTORY, 'Operators use them to transfer callers to a clinic.'), ('Only on public websites', WEB, ''), ('In both', BOTH, ''))):
        e = i == 0; c.t(L, y, l, 104, INK, 700); y += 150; x = L + v / WRONG * (R - L); h = 400 if e else 230
        c.d.rectangle([L, y, x, y + h], fill=ACCT if e else GREY); c.t(x - 50 if e else x + 40, y + h / 2, str(v), 290 if e else 180, PAPER if e else INK, 700, 'rm' if e else 'lm'); y += h + 35
        if s: c.t(L, y, s, 84, INK2); y += 110
        y += 90
    c.foot(y, ['78 of 219 tested numbers were wrong: mental health, radiology, optometry, audiology,', 'podiatry and dental. The report gives no split for mental health alone.', 'By April 2026, the centers had reported 43 of the 78 corrected.', 'Source: VA Office of Inspector General, July 23, 2026, pp. 8 to 11.']); c.save('CARD_2.png')
card1(); card2()
