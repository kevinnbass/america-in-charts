#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STATES, band
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
KICK = 'U.S. doctors, federal malpractice file, 1990 to 2025'
def card():
    n, z = band(10); rows = 22; gap = 100; cols = [-(-z // rows), -(-(n - z) // rows)]; step = (R - L - gap) / sum(cols); r = step * .41
    c = Card(3750); y = c.head(KICK, ['After ten malpractice payouts, most', 'doctors had no license action on file'], [f'Each dot is one of the {n:,} doctors with ten or more payouts'])
    x2 = L + cols[0] * step + gap; y += 300
    for x, v, w1, w2, col in ((L, z, 'no state action', 'on the license', ACCT), (x2, n - z, 'had one', 'or more', INK2)):
        b = c.t(x - 8, y, str(v), 330, col, 700, 'ls'); c.t(b[2] + 45, y - 118, w1, 92, INK2, 600, 'ls'); c.t(b[2] + 45, y - 8, w2, 92, INK2, 600, 'ls')
    y += 80; drawn = 0
    for x, v, col in ((L, z, ACC), (x2, n - z, GREY)):
        for i in range(v): a, b = x + (i // rows + .5) * step, y + (i % rows + .5) * step; c.d.ellipse([a - r, b - r, a + r, b + r], fill=col); drawn += 1
    assert drawn == n
    c.foot(int(y + rows * step + 90), ['A payout is no proof of a mistake. One case can bring several reports: with look-alikes', 'and state funds left out, it is 410 of 753. New York and Pennsylvania hold 453 of the 748.', 'Source: own count, HRSA, NPDB Public Use Data File, edition of December 31, 2025.']); c.save('CARD.png')
NAMES = dict(NY='New York', PA='Pennsylvania', CA='California', FL='Florida', LA='Louisiana', MI='Michigan', IN='Indiana', TX='Texas', IL='Illinois', NJ='New Jersey', PR='Puerto Rico', KS='Kansas', NM='New Mexico')
def card_2():
    c = Card(3750); y = c.head(KICK, ['Ten payouts, no license action: 73%', 'in New York, 35% in California'], ['Doctors with ten or more malpractice payouts: share with no state', 'license action on file, wherever there are at least 20 of them']) + 60
    S = sorted(((100 * z / n, NAMES[k], z, n) for k, (n, z) in STATES.items() if k in NAMES), reverse=True); assert len(S) == len(STATES) - 1
    o = STATES['all others']; S.append((100 * o[1] / o[0], 'All others', o[1], o[0])); x0, x1, h = 800, 2230, 104
    for p, k, z, n in S:
        hot = k in ('New York', 'California'); w = (x1 - x0) * p / 100
        c.t(x0 - 35, y + h / 2, k, 82, INK if hot else INK2, 700 if hot else 400, 'rm'); c.d.rectangle([x0, y, x0 + w, y + h], fill=ACCT if hot else '#e9b9a5')
        b = c.t(x0 + w + 30, y + h / 2, f'{p:.0f}%', 92, ACCT if hot else INK2, 700, 'lm'); c.t(b[2] + 35, y + h / 2, f'{z} of {n}', 72, MUTE, 400, 'lm'); y += h + 38
    c.d.rectangle([x0 - 4, y - len(S) * (h + 38) - 10, x0, y - 28], fill=GREY)
    c.foot(y + 30, ["State of most of the doctor's payouts. A payout is no proof of a mistake. State funds can", 'add a second report for one case, in Pennsylvania above all (without them 47 of 60).', 'Source: own count, HRSA, NPDB Public Use Data File, edition of December 31, 2025.']); c.save('CARD_2.png')
card(); card_2()
