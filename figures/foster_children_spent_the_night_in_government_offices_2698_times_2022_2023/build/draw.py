#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STAYS, LONG, LONGEST, ALL, words, figure
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe066'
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
    def marked(s, y, text, marks, size, x0):
        """a passage word for word, the marked words on yellow"""
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = next((i for i, (a, b) in enumerate(spans) if a <= p + (w[0] == '"') < b), None); p += len(w) + 1; n = s.d.textlength(w, font=f if hot is None else g)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot is not None: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 8), y + size * 1.1], fill=YELLOW)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f if hot is None else g, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('U.S. foster care, January 2022 to June 2023', ['Foster children spent the night', 'in government offices'], [])
    b = c.t(L - 15, y + 20, f'{STAYS["offices"]:,}', 560, ACCT, 700); x = b[2] + 90
    c.t(x, b[1] + 130, 'times in 18 months,', 124, INK, 700, 'ls'); c.t(x, b[1] + 275, 'in 21 states and', 124, INK, 700, 'ls'); c.t(x, b[1] + 420, 'Washington, D.C.', 124, INK, 700, 'ls'); y = b[3] + 130
    c.t(L, y, "The health department's inspector general, page 12:", 92, INK2, 600); y += 155
    top = y; y = c.marked(y, '"' + words('offices') + ' ' + words('offices_lack') + '"', [f'{STAYS["offices"]:,} office stays', 'no other appropriate options were available', 'often lack essential amenities such as beds, showers, and full kitchen facilities.'], 126, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC)
    c.foot(y + 60, ['Stays, not children: one child can be counted more than once. A stay is one night or more.', "The agencies' own count, generally not checked. Seven more states gave no split.", 'Source: U.S. Health Department, Inspector General, July 28, 2026, A-07-24-06114.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('U.S. foster care, January 2022 to June 2023', [f'{LONG:,} stays lasted 11 days or', f'longer. One lasted {LONGEST}.'], ['How long foster children stayed in offices, hotels, shelters', 'and other unlicensed places']) + 90
    top = max(v for _, v in figure('3'))
    for g, v in figure('3'):
        hot = v == LONG; c.t(L, y, {'not known': 'Length not known'}.get(g, g[0].upper() + g[1:]), 100, INK, 700); y += 140
        x = L + v / top * (R - L - 640); c.d.rectangle([L, y, x, y + 220], fill=ACCT if hot else GREY)
        e = c.t(x + 45, y + 110, f'{v:,}', 190, ACCT if hot else INK, 700, 'lm')
        if hot: c.t(e[2] + 70, y + 110, f'the longest: {LONGEST} days, in a hotel', 92, ACCT, 600, 'lm')
        y += 300
    c.foot(y + 20, [f'{ALL:,} stays counted by 34 agencies. Lengths are not split by kind of place.', 'The report counts motels, apartments and temporary rentals as hotels.', 'Source: U.S. Health Department, Inspector General, July 28, 2026, A-07-24-06114.']); c.save('CARD_2.png')
card1(); card2()
