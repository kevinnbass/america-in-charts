#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BAN, NEW, added, items, words, years, DIS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b[2]
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def flow(s, y, text, size, x0, x1, marks=(), col=INK, wt=500, k='n', lead=1.24):
        """text word by word; the passages in marks stand on yellow, bold"""
        hot = [False] * len(text)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        f, g = font(k, size, wt), font(k, size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            parts = []
            for i, ch in enumerate(w):
                h = hot[p + i]
                if parts and parts[-1][1] == h: parts[-1][0] += ch
                else: parts.append([ch, h])
            p += len(w) + 1; n = sum(s.d.textlength(q, font=g if h else f) for q, h in parts)
            if x + n > x1 and lines[-1]: lines.append([]); x = x0
            for q, h in parts: m = s.d.textlength(q, font=g if h else f); lines[-1].append((x, q, m, h)); x += m
            x += sp
        for l in lines:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y - size * .02, (l[j + 1][0] if j + 1 < len(l) and l[j + 1][3] else x + n + 10), y + size * 1.1], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK if h else col)
            y += int(size * lead)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 36))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); n = years(BAN, NEW); y0 = c.head('United States, food stamps (SNAP)', [f'For {n} years: tomato plant', 'yes, hot chicken no'], ["The Agriculture Department's lists, November 4, 2026, in its own words"]) + 25
    mid = 1500; ends = []
    for k, head, big, x0, x1, when in (('allowed', 'ALLOWED', 'Seeds and plants', L, mid - 70, 'In the law since 1973'), ('not allowed', 'NOT ALLOWED', 'Foods that are hot', mid + 70, R, 'Barred since 1977')):
        c.d.rectangle([x0, y0, x1, y0 + 12], fill=INK if k == 'allowed' else ACC); c.t(x0, y0 + 42, head, 104, INK if k == 'allowed' else ACCT, 700); y = y0 + 195
        L0 = items(k); key = next(i for i in L0 if i.startswith(big)); y = c.flow(y, key, 114, x0 + 12, x1, [key], lead=1.2) + 12; c.t(x0, y, when, 84, INK, 650); y += 132
        for i in L0:
            if i == key: continue
            s = i.replace('; and', ';'); cut = s.find(' If an item'); s = s[:cut] + ' [...]' if cut > 0 else s; s = 'Any nonfood items [...]' if s.startswith('Any nonfood') else s
            y = c.flow(y, s, 78, x0, x1, ['except shellfish'] if 'shellfish' in s else (), INK2, 400, lead=1.16) + 10
        ends.append(y)
    y = max(ends) + 20; c.d.rectangle([mid - 2, y0, mid + 1, y - 30], fill=LINE)
    c.d.rectangle([L, y, R, y + 12], fill=INK); y += 45; c.t(L, y, 'December 23, 2026: four words let the chicken in', 104, INK, 700); y += 155
    ban = words(6); a = ban.index('those authorized'); y = c.flow(y, '"' + ban[:a] + added() + ' ' + ban[a:] + ' ..."', 112, L + 12, R, [added()]) + 30
    c.foot(y, ["The ban had exceptions, such as meals at senior centers and approvals after disasters.", "The two large lines are moved to the top. A tomato plant is one example of a food plant.", "The last passage is the old ban with the four new words put in.", 'Sources: USDA, "What Can SNAP Buy?"; Public Laws 93-86 and 95-113; H.R. 11270.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('United States, food stamps (SNAP)', ['Washington called frying the', 'chicken for a dollar a loophole'], ['The Agriculture Department on hot food, in its own words']) + 50
    def block(y, head, text, marks, size):
        c.t(L, y, head, 96, INK, 650); y += 150; top = y; y = c.flow(y, text, size, L + 75, R, marks); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 65
    q = words(10); i = q.index(' For example, ') if ' For example, ' in q else 0; y = block(y, 'Federal Register, December 15, 2016', '"' + q + '"', ['cold, breaded chicken strips.', 'fry this chicken', 'one dollar in cash.', 'a loophole'], 112)
    y = block(y, 'Notice to stores, October 2021', '"' + words(9) + ' ..."', ['Even if a customer says it is an emergency', 'Hot Food'], 112)
    s = {r['state'] for r in DIS}; y += 5
    c.foot(y, [f'After disasters the department allowed hot food for a time: {len(s)} states in 2025 and 2026.', 'Hot food is the first thing on the notice\'s list; beer, cigarettes and gasoline follow.', 'Sources: 81 Federal Register 90683; USDA, "SNAP Retailer Notice - Allowable Items".']); c.save('CARD_2.png')
card1(); card2()
