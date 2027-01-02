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
def row(c, y, label, name, src, txt, marks):
    c.t(L, y, label, 100, ACCT, 700); y += 140
    c.t(L, y, name, 200, INK, 650, 'n'); y += 265
    c.t(L, y, src, 80, INK2); y += 125
    return c.passage(y, txt, marks, 122)
def card():
    c = Card(); y = c.head("A Times article on Google's Gemini, September 30, 2026", ['The Times told readers who it sues,', 'not who sponsors its show'])
    y = row(c, y, 'In the article: whom the Times has sued', 'OpenAI and Microsoft', 'The New York Times, September 30, 2026:', '"' + words('article').split(' The two companies')[0] + '"', ['has sued OpenAI and Microsoft,']) + 50
    c.d.rectangle([L, y, R, y + 4], fill=MUTE); y += 60
    y = row(c, y, 'Not in the article: who presents a live show of its company', 'Google Gemini', 'The New York Times Company, press release, September 2, 2026:', words('release'), ['presented by Google Gemini.']) + 50
    c.foot(y, ['The show is on The Athletic, the sports site of the same company, which announced', 'it in public. OpenAI and Microsoft have denied the claims. The article: "Google', 'Releases New Gemini Model With Guardrails Amid A.I. Safety Debate".'])
if __name__ == '__main__': card()
