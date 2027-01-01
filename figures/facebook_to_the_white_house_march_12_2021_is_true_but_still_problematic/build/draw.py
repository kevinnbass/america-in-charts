#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#ffe169'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def head(s, kick, lines, z=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 75
    def marked(s, y, text, marks, size, x0, x1=R):
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f = font('n', size, 500); g = font('n', size, 720); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 12, y - size * .05, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 12), y + size * 1.06], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.27)
        return y
    def said(s, y, who, text, marks, size, lead=None, x1=R):
        if who: s.t(L, y, who, 88, INK, 650); y += 128
        top = y
        if lead: s.t(L + 75, y, lead, 80, INK2); y += 112
        y = s.marked(y, '"' + text + '"', marks, size, L + 75, x1); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 62
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 38
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def scan():
    """the four lines of printed page 162, cut out of the report at 420 dots an inch, the same words marked"""
    i = Image.open(f'{ROOT}/sources/p162_true_but_shocking_stories.png').convert('RGB'); k = 420 / 72; x0, y0 = 388 / k, 2533 / k
    m = Image.new('RGB', i.size, 'white'); d = ImageDraw.Draw(m)
    for a, b, c, e in ((305, 449.5, 437.5, 463.5), (128.5, 464, 215, 478)): d.rectangle([(a - x0) * k, (b - y0) * k, (c - x0) * k, (e - y0) * k], fill=MARK)
    i = ImageChops.multiply(i, m); w = R - L - 60; return i.resize((w, round(i.height * w / i.width)), Image.LANCZOS)
def card1():
    c = Card(); y = c.head("Facebook's own meeting notes, March 12, 2021", ["Facebook told Biden's", 'White House a true story', 'was "still problematic"'])
    full = words(1); cut = full.index(', when people come across')
    y = c.said(y, None, full[:cut], ['is true, but still problematic', "don't recommend"], 158, None, 2780) + 5
    c.t(L, y, 'The same lines as they are printed in the notes:', 76, INK2); y += 118
    s = scan(); c.d.rectangle([L, y, R, y + s.height + 50], fill='white', outline=LINE, width=4); c.i.paste(s, (L + 30, y + 25)); y += s.height + 50 + 60
    c.foot(y, ["Facebook was explaining its own rules. The story is its example; the notes name no case.", 'Source: House Judiciary Committee, staff report of May 1, 2024, printed page 162.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Four more papers, 2021 to 2025', ['Facebook pushed Covid posts down', '"even if it is not false"'])
    a = words(4); a = a[a.index('we have been focused'):]; b = words(5)
    y = c.said(y, 'March 21, 2021, Facebook to the White House', a + ' ' + b[:b.index(' because experts')], ['often-true content'], 104)
    y = c.said(y, "March 22, 2021, a White House official's answer", words(7), ['great'], 104)
    y = c.said(y, "July 16, 2021, Facebook's summary of a meeting", words(10), ['even if it is not false'], 104, "What it says it told the Surgeon General's staff it had done:")
    y = c.said(y, "January 7, 2025, Facebook's owner, Meta", words(13), ['We also demote too much content'], 104)
    c.foot(y, ['"Demoted" and "downranking" mean shown lower in the feed. The papers don\'t say', "how many true posts that hit. Meta's statement of 2025 doesn't name Covid.", 'Sources: House Judiciary Committee, May 1, 2024, pp. 225, 226, 526; Meta.'], 'CARD_2.png')
card1(); card2()
