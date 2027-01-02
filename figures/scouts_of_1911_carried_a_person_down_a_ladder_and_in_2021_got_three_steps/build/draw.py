#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LIC, boys, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#fbe08a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 50
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"(') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        return y
    def said(s, y, who, text, mark, size):
        top = y; s.t(L + 75, y, who, 88, INK2); y = s.marked(y + 135, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 40
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('The Boy Scouts of America and the ladder', ['Scouts once carried people', 'down ladders. By 2021', 'they got three steps.'])
    c.t(L, y, '1911', 190, INK, 700); y += 245
    y = c.said(y, 'A test for the first aid badge:', '"' + words('Carry a person') + '"', 'Carry a person down a ladder.', 174) + 45
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 50
    c.t(L, y, '2021', 190, ACCT, 700); y += 245
    y = c.said(y, 'The chart for service projects, for Scouts from about 14 on:', '"' + words('first 3 steps') + '"', 'limited to the first 3 steps only', 150)
    y = c.said(y, 'The same paper:', '"' + words('4 feet or higher') + '"', 'prohibited for any youth.', 120) + 20
    c.foot(y, ["1911 is a badge test. The paper of 2021 is for service projects and doesn't cover badges.", 'Sources: Boy Scouts Handbook, first edition, 1911, page 33; SAFE Project Tool Use,', '2021 revision, the copy of the Mayflower Council.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('United States, licensed drivers aged 16', ['1.06 million licensed boys', 'of 16 in 1976, 604,000 in 2024'])
    for l in ("Boys of 16 who had a driver's license, every year", 'from 1963 to 2024, in thousands'): c.t(L, y, l, 84, INK2); y += 108
    a, z = min(LIC), max(LIC); x0, x1, y0, y1 = 330, 2760, 2900, 1180; X = lambda v: x0 + (v - a) * (x1 - x0) / (z - a); Y = lambda v: y0 - v * (y0 - y1) / 1200
    for v in range(0, 1201, 200): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v:,}', 78, MUTE, 400, 'rm')
    pts = [(X(v), Y(boys(v))) for v in LIC]; c.d.polygon([(x0, y0)] + pts + [(x1, y0)], fill=SOFT); c.d.line(pts, fill=ACC, width=22, joint='curve')
    for v in LIC: c.d.ellipse([X(v) - 13, Y(boys(v)) - 13, X(v) + 13, Y(boys(v)) + 13], fill=ACC)
    for v in (1976, z): c.d.ellipse([X(v) - 34, Y(boys(v)) - 34, X(v) + 34, Y(boys(v)) + 34], fill=ACCT)
    for v in (a, 1976, 1990, 2000, 2010, z): b = v in (1976, z); c.t(X(v), y0 + 35, str(v), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.t(X(1976), Y(560), '1,059,000', 200, INK, 700, 'ms'); c.t(X(1976), Y(560) + 110, 'in 1976', 92, INK2, 600, 'ms')
    c.t(x1 - 20, Y(210), '604,000', 200, ACCT, 700, 'rs'); c.t(x1 - 20, Y(210) + 110, 'in 2024', 92, INK2, 600, 'rs')
    c.foot(3080, ['A number of boys, not a share. 1976 is the highest year, 2014 the lowest (509,000).', 'Girls of 16 went from 846,000 to 585,000. Source: Federal Highway Administration,', 'table DL-220, February 2026.'], 'CARD_2.png')
card1(); card2()
