#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PAS, JOBS, WOMEN, hired
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe066', '#8f897c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, src, name):
        s.rule(y); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(75, ['A Dutch university fought hidden', 'sexism with the open kind'], 236) + 55
    c.t(L, y, 'Eindhoven University of Technology on its professor jobs, from July 2019:', 78, INK2); y += 135
    y = c.marked(y, '"' + PAS['pile']['english'] + '"', 'the applications of male candidates lie at the bottom of the pile', 176, L + 75) + 75
    c.t(L, y, 'Two ways around the pile for a man', 100, INK, 700); y += 150
    for n, l in (('1', 'Be exceptionally qualified'), ('2', 'Be the talented life partner of a woman it had hired')):
        c.t(L, y, n, 100, ACCT, 700); c.t(L + 110, y, l, 100, INK, 500); y += 145
    y += 30; c.rule(y); y += 45
    b = c.t(L - 10, y, f'{WOMEN} of the first {JOBS}', 265, ACCT, 700); x = b[2] + 70; m = (b[1] + b[3]) / 2
    c.t(x, m - 118, 'jobs went', 104, INK, 600); c.t(x, m + 8, 'to women', 104, INK, 600); y = b[3] + 90
    c.foot(y, ['In July 2020 the Netherlands Institute for Human Rights called the goal legitimate and', 'the policy unlawful. In 2021 it accepted a smaller version, for some of the jobs.', 'Source: its ruling 2020-53, par. 3.8, 6.16 and 6.17, translated from Dutch; Cursor, 2021.'], 'CARD.png')
def card2():
    c = Card(); c.t(L, 95, 'EINDHOVEN UNIVERSITY OF TECHNOLOGY, THE NETHERLANDS', 72, MUTE, 600); c.rule(205)
    y = c.title(255, [f'Women got {WOMEN} of the', f'first {JOBS} jobs'], 236) + 35
    c.t(L, y, 'Professor jobs opened from July 2019, to women only for six months', 84, INK2); y += 160
    s = 250; gx = (R - L - 7 * s) / 6
    for i in range(JOBS):
        x = L + (i % 7) * (s + gx); yy = y + (i // 7) * (s + 40); w = i < WOMEN
        c.d.ellipse([x, yy, x + s, yy + s], fill=ACC if w else PAPER, outline=ACC if w else GREY, width=14)
    y += 5 * (s + 40) + 25
    c.d.ellipse([L, y + 8, L + 72, y + 80], fill=ACC); b = c.t(L + 100, y, 'Filled by women', 84, INK, 600); x = b[2] + 130
    c.d.ellipse([x, y + 8, x + 72, y + 80], fill=PAPER, outline=GREY, width=10); c.t(x + 100, y, 'Became open to men', 84, INK, 600); y += 190
    w, m = hired('women'), hired('men'); c.rule(y); y += 45
    c.t(L, y, 'All professor hires, July 2019 to December 2024', 92, INK, 700); y += 145
    mid = L + (R - L) * w / (w + m); c.d.rectangle([L, y, mid - 4, y + 190], fill=ACC); c.d.rectangle([mid + 4, y, R, y + 190], fill=GREY)
    c.t(L + 45, y + 95, f'{w} women', 104, '#ffffff', 700, 'lm'); c.t(R - 45, y + 95, f'{m} men', 104, '#ffffff', 700, 'rm'); y += 250
    c.foot(y, ['Ruled unlawful in July 2020. A smaller version, for some of the jobs, began in May 2021.', 'Sources: Netherlands Institute for Human Rights, ruling 2020-53, par. 6.17 and 6.23;', "the university's Gender Equality Plan, December 2025, p. 32."], 'CARD_2.png')
card1(); card2()
