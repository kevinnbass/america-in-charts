#!/usr/bin/env python3
"""Draws CARD.png from tables/votes.tsv (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import R as ROOT, V
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YELL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8f8a7e', '#ffe37a'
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
BLUE, RED = '#3f6ea8', '#b23a2e'
def card():
    c = Card(3750); y = c.head('The tax on Social Security, August 1993', ['Not one Republican voted to raise', 'the tax on Social Security'], ['The law made up to 85 percent of a Social Security check taxable,', 'up from 50. Who voted yes:']) + 70
    for ch in ('House', 'Senate'):
        c.t(L, y, ch, 120, INK, 700); y += 170; full = R - L - 420; n = max(r['yes'] for r in V if r['chamber'] == ch)
        for p, col in (('Democrats', BLUE), ('Republicans', RED)):
            v = next(r for r in V if (r['chamber'], r['party']) == (ch, p)); c.t(L, y, p, 88, INK2, 500); z = y + 115; w = v['yes'] / n * full
            if w: c.d.rectangle([L, z, L + w, z + 170], fill=col)
            else: c.d.rectangle([L, z, L + 8, z + 170], fill=col)
            c.t(L + w + 45, z + 85, str(v['yes']), 210 if not w else 170, col, 700, 'lm'); y = z + 225
        if ch == 'Senate': c.t(L, y, "50 to 50. Vice President Al Gore broke the tie with a yes.", 88, INK, 600); y += 130
        y += 50
    c.foot(y + 20, ['The vote was on the whole budget law, H.R. 2264. The 85 percent hits single people above', '$34,000 and couples above $44,000. 41 House Democrats and 6 in the Senate voted no.', 'Sources: House roll call 406; Senate vote 247; Congressional Research Service, RL32552.']); c.save('CARD.png')
card()
