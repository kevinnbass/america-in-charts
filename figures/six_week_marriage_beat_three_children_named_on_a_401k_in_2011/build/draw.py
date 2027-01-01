#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, shares
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe270'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def passage(s, y, text, marks, size, x0):
        spans = []
        for m in marks: a = text.index(m); spans.append((a, a + len(m)))
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p < b for a, b in spans); n = s.d.textlength(w, font=g if hot else f); p += len(w) + 1
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for r in rows:
            for j, (x, w, n, hot) in enumerate(r):
                if hot: s.d.rectangle([x - 8, y + size * .02, x + n + (sp + 1 if j + 1 < len(r) and r[j + 1][3] else 8), y + size * 1.12], fill=YELLOW)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.3)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{name}', optimize=True); print(name, s.i.size)
def card1():
    assert 'six weeks' in words('la_six_weeks') and 'three children' in words('la_named')
    c = Card(); y = c.head('Federal court, Louisiana, 2011', ['A six-week marriage beat three', 'children named on a 401(k)'], [])
    y += 40; b = c.t(L - 12, y, '6 weeks', 440, ACCT, 700); x = b[2] + 90
    for j, l in enumerate(('is about how long', "the father's new", 'marriage lasted')): c.t(x, y + 85 + j * 125, l, 98, INK2)
    y = b[3] + 120; c.t(L, y, "The plan's rule, as the court quoted it:", 96, INK, 650); y += 155; top = y
    y = c.passage(y, '"' + words('la_plan') + '"', ['"the participant\'s spouse will be the Beneficiary', 'unless an election is made to waive the spouse'], 152, L + 75)
    c.d.rectangle([L, top + 12, L + 16, y - 22], fill=ACC); y += 45
    c.t(L, y, 'The new wife had signed no waiver. The children lost.', 96, INK, 650); y += 185
    c.foot(y, ["One case, one plan. A plan may ask for one year of marriage first. IRAs, government", 'plans and, generally, church plans are outside this law.', 'Sources: M.D. La., No. 09-267, April 26, 2011, affirmed on appeal; 29 U.S.C. 1055.'], 'CARD.png')
def card2():
    S = shares(); short = {'Pooled investment funds (excluding money market funds)': 'Investment funds', 'Transaction accounts': 'Checking, savings', 'Other managed assets': 'Trusts, annuities', 'Certificates of deposit': 'CDs', 'Cash value life insurance': 'Life insurance'}
    c = Card(); y = c.head('American families, 2025', ["Retirement accounts were 40% of", "families' financial assets"], ['Each kind of financial asset as a share of all of them', '(homes, cars and businesses not counted)'])
    y += 70; x0 = 1010; f = (R - 330 - x0) / S[0][1]; h = 150; step = 194
    for i, (k, v) in enumerate(S):
        m = y + i * step + h / 2; hot = i == 0; c.t(x0 - 40, m, short.get(k, k), 84, INK if hot else INK2, 700 if hot else 400, 'rm')
        c.d.rectangle([x0, m - h / 2, x0 + v * f, m + h / 2], fill=ACCT if hot else PALE); c.t(x0 + v * f + 34, m, f'{v:.0f}%' if v >= .5 else 'under 1%', 130 if hot else 92, ACCT if hot else INK2, 700 if hot else 600, 'lm')
    end = y + len(S) * step - (step - h); c.d.rectangle([x0 - 4, y - 20, x0, end + 20], fill=GREY)
    c.foot(int(end + 90), ['Includes IRAs, which the spouse rule leaves out. Not counted: Social Security, pensions.', 'Survey of 4,367 families. Source: Federal Reserve, Survey of Consumer Finances, 2025.'], 'CARD_2.png')
card1(); card2()
