#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, B, WORK, couples, church
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, GREEN, GREENT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#3f7d78', '#1f5551'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 80, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 215; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        y += 22
        for l in sub: s.t(L, y, l, 84, INK2); y += 104
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 66, MUTE); y += 82
        s.i = s.i.crop((0, 0, W, y + 30)); s.h = y + 30
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(4200); y = c.head('Births per woman where each one was tried', ['Most theories about the baby bust', 'flunked where they were tried'], []) + 14
    it, se = WORK['Italy'], WORK['Sweden']; lo, hi = couples('under_50k')[0], couples('200k_to_500k')[0]
    T = [('Paid leave, day care', 'Sweden', [('1974', B('Sweden', 1974), 2), ('2025', B('Sweden', 2025), 2)]), ('Tax breaks, loans', 'Hungary', [('2010', B('Hungary', 2010), 2), ('2021', B('Hungary', 2021), 2), ('2025', B('Hungary', 2025), 2)]),
         ('Five times the cash', 'Mongolia, from 2020', [('2019', B('Mongolia', 2019), 1), ('2025', B('Mongolia', 2025), 1)]), ('"Have three, or more"', 'Singapore, 1987', [('1987', B('Singapore', 1987), 2), ('2025', B('Singapore', 2025), 2)]),
         ('Fewer women at work', 'Women with a job, 2024', [(f'Sweden {se[0]:.0f}%', se[1], 2), (f'Italy {it[0]:.0f}%', it[1], 2)]), ('A bigger income', 'Children, U.S. couples', [('Under $50,000', lo, 1), ('$200,000-500,000', hi, 1)])]
    x0, one, bar, gap = 1830, 205, 84, 14
    for name, place, V in T:
        c.d.rectangle([L, y, R, y + 2], fill=LINE); y += 34; h = len(V) * (bar + gap) - gap; top = y + max(0, (200 - h) // 2); mid = y + max(h, 200) / 2
        c.t(L, mid - 12, name, 112, INK, 650, 'ls'); c.t(L, mid + 82, place, 78, MUTE, 400, 'ls')
        for i, (lab, v, dec) in enumerate(V):
            last = i == len(V) - 1; yy = top + i * (bar + gap); c.t(x0 - 30, yy + bar / 2, lab, 70, INK2, 500, 'rm'); c.d.rectangle([x0, yy, x0 + v * one, yy + bar], fill=ACC if last else GREY); c.t(x0 + v * one + 28, yy + bar / 2, f'{v:.{dec}f}', 100, ACCT if last else INK2, 700, 'lm')
        y += max(h, 200) + 34
    c.d.rectangle([L, y, R, y + 2], fill=LINE); y += 34
    c.t(L, y + 88, 'A home of your own', 112, GREENT, 650, 'ls'); c.t(L, y + 182, 'Brazil, loans by lottery', 78, MUTE, 400, 'ls')
    c.t(R, y + 88, 'Helped the young', 112, GREENT, 700, 'rs'); c.t(R, y + 182, 'Joined at 20 to 25: winners a third likelier to have a child', 70, INK2, 500, 'rs'); y += 234
    c.foot(y, ['Before and after, not proof of cause. Couples: woman 40 to 54, surveys 1989 to 2025.', 'Sources: Eurostat; statistics offices of Sweden, Hungary, Mongolia; Singapore;', 'World Bank; Federal Reserve; Central Bank of Brazil.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('United States, surveys of 2021 to 2024', ['Americans in the pews every week', 'have the bigger families'], ['Children on average, men and women aged 40 to 59']) + 60
    x0, one, bar = 1270, 420, 230
    for who, s in (('Men', 1), ('Women', 2)):
        c.t(L, y + 250, who, 160, INK, 650, 'lm', 'n')
        for lab, k, col, ink in (('Every week', True, ACC, ACCT), ('Never', False, GREY, INK2)):
            v = church(s, k)[0]; c.t(x0 - 40, y + bar / 2, lab, 88, INK, 600, 'rm'); c.d.rectangle([x0, y, x0 + v * one, y + bar], fill=col); c.t(x0 + v * one + 40, y + bar / 2, f'{v:.2f}', 170, ink, 700, 'lm'); y += bar + 30
        y += 110
    c.foot(y, ["Religious services of any faith. The survey asks who goes now.", 'Source: General Social Survey, 1,516 people.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
