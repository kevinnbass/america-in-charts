#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ART, words, days
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def passage(s, y, txt, marks, size):
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = L + 75; x = x0; p = 0; lines = [[]]; top = y; spans = []
        for m in marks: i = txt.index(m); spans.append((i, i + len(m)))
        for w in txt.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y + size * .04, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.14], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([L, top + 12, L + 16, y - 20], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card():
    c = Card(); y = c.head('A New York Times guide, December 23, 2026', ['The Times helped its', "partner's robot into your inbox"], ["The guide shows readers how to give Google's A.I. agent their Gmail"]) + 50
    c.t(L, y, 'December 15: press release of its company', 100, ACCT, 700); y += 150
    y = c.passage(y, '"' + words('the deal') + '"', ['commercial partnership with Google,'], 120) + 60
    m = f'{days(ART[1])} days later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2
    c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 190
    c.t(L, y, 'December 23: the guide told readers', 100, ACCT, 700); y += 150
    y = c.passage(y, '"' + words('safer') + ' ' + words('the reason') + '"', ["Google's agent relatively safer"], 120) + 45
    c.t(L, y, "The guide doesn't mention the deal.", 110, INK, 700); y += 180
    c.foot(y, ['It also warns readers that such agents make mistakes. No paper here says that the deal', "covers this agent. The guide, \"Google's A.I. Agent Has Arrived. Try These 5 Tasks.\",", 'was read in a saved copy. Sources: The New York Times Company; The New York Times.']); c.save('CARD.png')
if __name__ == '__main__': card()
