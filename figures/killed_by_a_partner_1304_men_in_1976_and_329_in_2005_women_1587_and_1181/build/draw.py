#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, G, M, F, Q
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8f897c', '#fbe38a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size):
        a = text.index(mark); b = a + len(mark); f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0 = L + 75; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); c.head('United States, 1976 to 2005', ['Killed by a partner:', 'men down 75 percent, women 26'], ['Men and women killed in a year by a spouse, an ex-spouse,', 'a boyfriend or a girlfriend'])
    x0, x1, y0, y1 = 330, 2640, 2990, 1180; X = lambda y: x0 + (y - 1976) * (x1 - x0) / 29; Y = lambda v: y0 - v * (y0 - y1) / 1800
    for v in (0, 500, 1000, 1500): c.d.rectangle([x0, Y(v) - 2, x1, Y(v) + 1], fill=LINE); c.t(x0 - 30, Y(v), f'{v:,}', 78, MUTE, 400, 'rm')
    for a, b, u, v in ((X(1976) + 50, X(1976) + 470, 1110, 930), (X(2001), X(2005) - 20, 520, 480)): c.d.rectangle([a, Y(u), b, Y(v)], fill=PAPER)
    for k, col, dark in ((F, GREY, INK2), (M, ACC, ACCT)):
        pts = [(X(y), Y(G[y][k])) for y in YEARS]; c.d.line(pts, fill=col, width=24, joint='curve')
        for p in pts: c.d.ellipse([p[0] - 14, p[1] - 14, p[0] + 14, p[1] + 14], fill=col)
        for p in (pts[0], pts[-1]): c.d.ellipse([p[0] - 34, p[1] - 34, p[0] + 34, p[1] + 34], fill=dark)
    c.t(X(1976) - 10, Y(G[1976][F]) - 60, f'{G[1976][F]:,}', 150, INK2, 700, 'ls'); c.t(X(1976) + 70, Y(1095), f'{G[1976][M]:,}', 150, ACCT, 700, 'la')
    c.t(X(2005) + 60, Y(G[2005][F]) - 60, f'{G[2005][F]:,}', 190, INK2, 700, 'rs'); c.t(X(2005) + 60, Y(G[2005][M]) - 75, f'{G[2005][M]:,}', 230, ACCT, 700, 'rs')
    c.t(X(1989), Y(1640), 'Women', 130, INK2, 700, 'ms'); c.t(X(1985), Y(620), 'Men', 130, ACCT, 700, 'ms')
    for y in (1976, 1985, 1995, 2005): b = y in (1976, 2005); c.t(X(y), y0 + 35, str(y), 84, INK if b else MUTE, 700 if b else 400, 'ma')
    c.foot(3165, ['Counts from police reports to the FBI, weighted to national totals.', 'The table ends in 2005 and gives no cause. Newer counts are made another way.', 'Source: Bureau of Justice Statistics, Homicide Trends in the United States.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Three criminologists, 2003', ['Help for battered wives', 'may have saved husbands'], ['How they summed up two early studies, one of the states', 'and one of 29 cities:']) + 60
    y = c.marked(y, '"' + Q[1]['words'] + '"', 'keeping men from being killed by their partners."', 150) + 90
    for k, x, n, col in ((M, L, 'Men killed by a partner', ACCT), (F, 1560, 'Women killed by a partner', INK2)):
        c.t(x, y, n, 92, INK2, 600); c.t(x, y + 120, f'-{100 - 100 * G[2005][k] / G[1976][k]:.0f}%', 290, col, 700); c.t(x, y + 450, f'{G[1976][k]:,} in 1976, {G[2005][k]:,} in 2005', 84, INK2)
    c.foot(y + 620, ['Their own larger test, in 48 cities, was mixed: some help went with fewer killings,', 'some with more. Sources: Dugan, Nagin and Rosenfeld, Law & Society Review,', '2003, p. 173; Bureau of Justice Statistics, Homicide Trends in the United States.']); c.save('CARD_2.png')
card1(); card2()
