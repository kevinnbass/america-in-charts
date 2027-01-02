#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, series
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y = 110; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.06)
        y += 45
        for l in sub: s.t(L, y, l, 88, INK2); y += 112
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 92
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    v = {k: x[13] for k, _, x in series()}
    c = Card(3750); y = c.head(['Washington lent to parents', 'it rated at $0. 39% defaulted.'], ['Parents with federal college loans, the group of 2007:', 'share that had ever defaulted by year 14'])
    bars = [('Zero EFC', 'Washington expected $0 from them'), ('Pell Eligible', 'Above $0, poor enough for a Pell Grant'), ('Not Pell Eligible Bottom 50 Percent', 'No Pell Grant, lower half'),
            ('Not Pell Eligible 50th to 75th Percential', 'No Pell Grant, next quarter'), ('Not Pell Eligible 75th Perctile Or Greater', 'No Pell Grant, top quarter')]
    y += 60; full = R - L - 640
    for i, (k, l) in enumerate(bars):
        hot = i == 0; h = 215 if hot else 135; c.t(L, y, l, 96 if hot else 84, INK, 700 if hot else 500); y += 130 if hot else 112
        w = full * v[k] / 39; c.d.rectangle([L, y, L + w, y + h], fill=ACCT if hot else PALE); c.t(L + w + 45, y + h / 2, f'{v[k]}%', 260 if hot else 150, ACCT if hot else INK2, 700, 'lm'); y += h + (95 if hot else 62)
    c.foot(y + 25, ['The Education Department gave out the data with little explanation. New America', 'takes each step as a year. A Pell Grant is federal aid for poorer students.', 'Source: New America, figure 1, November 17, 2026.']); c.save('CARD.png')
def card2():
    q = [r['words'] for r in csv.DictReader(open(os.path.join(ROOT, 'sources', 'passages.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
    c = Card(3750); y = c.head(['Can this parent pay? The Department', "says it can't consider that."], []) + 20
    def quote(y, day, asked, lines, mark):
        full = ' '.join(lines); assert any(full in w for w in q), full
        c.t(L, y, day, 96, INK, 700); y += 128
        for a in asked: c.t(L, y, a, 80, INK2); y += 104
        y += 25; top = y; f = font('n', 142, 500); a, b = full.index(mark), full.index(mark) + len(mark); pos = 0
        for n, l in enumerate(lines):
            s = ('"' if n == 0 else '') + l + ('"' if n == len(lines) - 1 else ''); off = 1 if n == 0 else 0
            i, j = max(a - pos, 0), min(b - pos, len(l))
            if i < j: c.d.rectangle([L + 75 + c.d.textlength(s[:i + off], font=f) - 8, y - 4, L + 75 + c.d.textlength(s[:j + off], font=f) + 8, y + 152], fill=MARK)
            c.t(L + 75, y, s, 142, INK, 500, k='n'); pos += len(l) + 1; y += 178
        c.d.rectangle([L, top + 10, L + 18, y - 5], fill=ACC); return y + 85
    y = quote(y, 'Education Department, August 2014', ['People at the table wanted it to weigh whether a parent can repay.'], ['We noted that the HEA would need to be', 'amended to allow consideration of the', "applicant's ability to repay."], 'would need to be amended')
    y = quote(y, 'Education Department, May 2026', ["Somebody asked for limits based on parents' actual income."], ['Congress did not authorize the', 'Department to change the process to', 'determine Parent PLUS eligibility'], 'Congress did not authorize')
    c.foot(y - 15, ['HEA is the Higher Education Act. The loan has a check for bad debts.', 'A college may refuse a loan case by case. The yellow is ours.', 'Sources: Federal Register, 79 FR 46645 and 91 FR 23821 (sentence shortened).']); c.save('CARD_2.png')
card1(); card2()
