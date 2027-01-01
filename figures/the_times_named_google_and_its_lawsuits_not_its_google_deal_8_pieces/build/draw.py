#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ART, words, day, days_between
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
    def wrap(s, txt, size, wt, width):
        f = font('i', size, wt); w = txt.split(' '); z = lambda l: s.d.textlength(l, font=f)
        if z(txt) <= width: return [txt]
        return min(([' '.join(w[:i]), ' '.join(w[i:])] for i in range(1, len(w))), key=lambda p: max(map(z, p)))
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
def card1():
    c = Card(); y = c.head('One New York Times article, December 29, 2026', ["The Times told readers whom it's", 'suing, not its Google deal']) + 60
    c.t(L, y, 'December 15: press release of its company', 100, ACCT, 700); y += 150
    y = c.passage(y, '"' + words('the deal') + '"', ['with Google,', 'licensed Times content'], 128) + 70
    m = f'{days_between()} days later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2
    c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 200
    c.t(L, y, 'December 29: the newspaper told its readers', 100, ACCT, 700); y += 150
    y = c.passage(y, '"' + words('the lawsuits') + '"', ['has sued OpenAI, Microsoft and SpaceX,'], 128) + 45
    c.t(L, y, "The article names Google's chief. It doesn't mention the deal.", 92, INK, 700); y += 165
    c.foot(y, ['The article is "Musk, Altman, Zuckerberg and Others to Testify in Congress on A.I.', "Safety\", read in a saved copy on January 1, 2027. It doesn't say why the deal isn't in it.", 'Sources: The New York Times Company, press release; The New York Times.']); c.save('CARD.png')
C = (1905, 2290, 2690)
def card2():
    c = Card(); y = c.head('The New York Times, December 21 to 30, 2026', ['Eight Times pieces name Google', 'and a lawsuit, not the deal'], ["The deal licenses Times articles for Google's A.I.", 'The Times Company announced it on December 15, 2026']) + 40
    for x, a in zip(C, (('Names', 'Google'), ('Tells of', 'a lawsuit'), ('Tells of', 'the deal'))): c.t(x, y, a[0], 74, INK2, 500, 'ma'); c.t(x, y + 88, a[1], 84, INK, 700, 'ma')
    y += 215
    for a in ART:
        hot = a['date'] == '2026-12-29'; ls = c.wrap(a['headline_on_the_card'], 76, 600, 1560); assert len(ls) <= 2, ls; H = 232 + 86 * (len(ls) - 1)
        if hot: c.d.rectangle([L - 45, y, R + 45, y + H], fill=SOFT)
        c.d.rectangle([L, y, R, y + 3], fill=LINE)
        c.t(L, y + 30, day(a['date']).split(',')[0] + (', opinion piece' if a['kind'] == 'opinion' else ''), 70, ACCT if hot else MUTE, 700 if hot else 600)
        for j, l in enumerate(ls): c.t(L, y + 116 + j * 86, l, 76, INK, 600)
        for x, v in zip(C, (a['names_google'], a['tells_of_a_suit'], a['tells_of_the_google_deal'])): c.t(x, y + H / 2, v.upper(), 124, INK if v == 'yes' else ACCT, 700, 'mm')
        y += H
    c.foot(y + 10, ['Pieces read in saved copies, January 1, 2027. Other pieces may differ. Headlines', 'partly shortened. Sources: The New York Times; The New York Times Company.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
