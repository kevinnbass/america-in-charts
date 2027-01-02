#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, days
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', x1=R):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[2] <= x1 + 5 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 70
    def passage(s, y, txt, marks, size, x=L, x1=R):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = x = x + 65; p = 0; lines = [[]]; top = y; spans = []
        for m in marks: i = txt.index(m); spans.append((i, i + len(m)))
        for w in txt.split(' '):
            hot = any(a <= p + (w[0] == '"' and txt[p + 1:p + 2] != 'T') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            assert x0 + n <= x1, w
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y + size * .04, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.14], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([x0 - 65, top + 12, x0 - 49, y - 20], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', s.i.size)
def card():
    c = Card(); top = c.head('The New York Times on A.I. and copying, 2026', ['The Times sues over A.I. copying.', 'It has printed some itself.']); M = 1420; N = 1580
    y = top; c.t(L, y, 'What it claims in court', 112, ACCT, 700, x1=M); y += 155
    c.t(L, y, 'The Times, December 29, 2026:', 80, INK2, x1=M); y += 130
    a = c.passage(y, '"' + words('lawsuits') + '"', ['claiming copyright infringement'], 150, L, M)
    y = top; c.t(N, y, 'What it told its readers', 112, ACCT, 700); y += 155
    c.t(N, y, "Editors' Note, April 1, 2026.", 80, INK2); y += 105
    c.t(N, y, 'A book review of February 15', 80, INK2); y += 130
    y = c.passage(y, '"' + words('language') + '".', ['included language', 'The Guardian'], 122, N, R) + 45
    c.t(N, y, 'The freelance reviewer', 80, INK2); y += 130
    y = c.passage(y, '"' + words('tool') + '".', ['A.I. tool that incorporated material from the Guardian review'], 122, N, R)
    b = max(a, y); c.d.rectangle([(M + N) // 2 - 2, top + 10, (M + N) // 2 + 2, b - 20], fill=LINE); y = b + 50
    c.foot(y, ["The Times told its readers about the review itself and called it \"a clear violation of", "The Times's standards\". OpenAI and Microsoft have denied the claims.", 'Source: The New York Times, April 1, September 30 and December 29, 2026.'])
if __name__ == '__main__': card()
