#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, COUNT, DAYS, LAST, WORDS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa'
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
MARK = '#ffe45c'
def day(d): y, m, q = map(int, d.split('-')); return y + (m - 1 + q / 31) / 12
def label(c, x, y, num, words, size, col, a='ls'):
    """a number with its words under it, on a patch of paper so that no grid line runs through it"""
    f = c.d.textbbox((x, y), num, font=font('i', size, 700), anchor=a); g = c.d.textbbox((x, y + 118), words, font=font('i', 92, 600), anchor=a)
    c.t(x, y, num, size, col, 700, a); c.t(x, y + 118, words, 92, INK2, 600, a)
def card():
    c = Card(3750); c.head('U.S. savings bonds, January 2019 to November 2026', ['Washington owes $34.6 billion on', '103.6 million dead savings bonds'], ['Bonds that have stopped earning interest and were never cashed,', 'every month the Treasury reports'])
    x0, x1, y0, y1, top = 330, 2770, 2960, 1290, 110e6; X = lambda d: x0 + (day(d) - 2019) * (x1 - x0) / (day(LAST) - 2019); Y = lambda v: y0 - v * (y0 - y1) / top
    for v in (0, 25, 50, 75, 100): c.d.rectangle([x0, Y(v * 1e6) - 2, x1, Y(v * 1e6) + 1], fill=LINE); c.t(x0 - 30, Y(v * 1e6), f'{v}M' if v else '0', 78, MUTE, 400, 'rm')
    pts = [(X(d), Y(COUNT[d])) for d in DAYS]; c.d.polygon([(pts[0][0], y0)] + pts + [(pts[-1][0], y0)], fill='#f1dcd2'); c.d.line(pts, fill=ACC, width=24, joint='curve')
    for p in (pts[0], pts[-1]): c.d.ellipse([p[0] - 36, p[1] - 36, p[0] + 36, p[1] + 36], fill=ACCT)
    label(c, X('2019-01-31') + 50, Y(44e6), f'{COUNT[DAYS[0]] / 1e6:.1f}M', 'in January 2019', 200, INK); label(c, x1 + 40, 1140, f'{COUNT[LAST] / 1e6:.1f}M', 'in November 2026', 290, ACCT, 'rs')
    for y in (2019, 2021, 2023, 2025): c.t(x0 + (y - 2019) * (x1 - x0) / (day(LAST) - 2019), y0 + 35, str(y), 84, INK if y == 2019 else MUTE, 700 if y == 2019 else 400, 'ma')
    c.foot(3135, ['Paper bonds, not people. Some may be lost. A bond you still hold can be cashed.', 'Count: U.S. Treasury, Savings Bonds Report. It has no October 2023.', 'Dollars: Monthly Statement of the Public Debt, November 30, 2026.']); c.save('CARD.png')
def passage(c, y, text, marks, size, gap):
    """sets the words of the rule line by line, the key words on yellow"""
    f = font('n', size, 500); on = [False] * len(text)
    for m in marks: i = text.index(m); on[i:i + len(m)] = [True] * len(m)
    lines, cur, pos = [], [], 0
    for w in text.split(' '):
        if cur and c.d.textlength(' '.join(text[a:b] for a, b in cur) + ' ' + w, font=f) > R - L - 100: lines.append(cur); cur = []
        cur.append((pos, pos + len(w))); pos += len(w) + 1
    for ln in lines + [cur]:
        a, b = ln[0][0], ln[-1][1]; W_ = lambda i: L + 90 + c.d.textlength(text[a:i], font=f); i = a
        while i < b:
            j = i
            while j < b and on[j] == on[i]: j += 1
            if on[i]: c.d.rectangle([W_(i) - 10, y - size * .06, W_(j) + 10, y + size * 1.04], fill=MARK)
            i = j
        c.d.text((L + 90, y), text[a:b], font=f, fill=INK); y += gap
    return y
def card_2():
    c = Card(3750); y = c.head('Lost savings bonds, the federal rule', ['Lost the bond? After six years,', 'no serial number, no claim.'], ['The clock starts when the bond stops earning interest.']) + 90
    b = y; y = passage(c, y, '"' + WORDS['lost_bond_ee_hh'] + '"', ['No claim', 'six years or more', 'unless the claimant supplies the serial number'], 178, 250); c.d.rectangle([L, b, L + 22, y - 30], fill=ACCT)
    c.t(L + 90, y + 30, '31 CFR 353.29(c), for Series EE and HH bonds', 84, INK2, 600); y += 250
    c.foot(y, ['Only for bonds that are lost, stolen or destroyed. A bond you still hold', 'can be cashed at any time. Older series have the same rule in 315.29(c).', 'Source: Code of Federal Regulations, title 31.']); c.save('CARD_2.png')
card(); card_2()
