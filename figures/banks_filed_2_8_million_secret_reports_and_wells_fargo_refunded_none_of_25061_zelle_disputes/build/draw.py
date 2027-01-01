#!/usr/bin/env python3
"""Draws CARD.png (the law's own words) and CARD_2.png (the Zelle disputes) from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Z, Z23, FILED, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#f7dc7a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, top):
        s.t(L, 90, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 195, R, 198], fill=LINE); y = 240; z = top
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y + 60
    def passage(s, y, text, mark, size):
        """a passage set word for word, the key words marked"""
        a = text.index(mark); b = a + len(mark); f, g = font('n', size, 480), font('n', size, 680); sp = s.d.textlength(' ', font=f); x0 = L + 75; x = x0; p = 0; lines = [[]]; top = y
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y + size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.14], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 12, L + 16, y - 20], fill=ACC); return y + 45
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 35
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 35)); assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Federal law on suspicious activity reports', ['Your bank can report you', "to the government.", "It can't tell you."], 252)
    c.t(L, y, 'The law: no bank', 96, INK2); y += 150
    y = c.passage(y, f'"{words("may notify any person")}"', 'that the transaction has been reported"', 158)
    y += 35; c.t(L, y, 'Under subpoena, the rule says, the bank', 96, INK2); y += 150
    y = c.passage(y, f'"{words("shall decline to produce")}"', 'shall decline to produce', 130) + 55
    b = c.t(L, y, f'{FILED[0][1] / 1e6:.1f} million', 400, ACCT, 700); y = b[3] + 60
    for l in ('reports that banks and credit unions', 'sent the government in fiscal 2025'): c.t(L, y, l, 104, INK, 600); y += 132
    c.foot(y + 50, ['SAR: suspicious activity report. A bank may tell a customer that something looked', "wrong, but not that it filed a report. The reports also help to catch criminals.", 'Sources: 31 U.S.C. 5318(g)(2); 31 CFR 1020.320(e); FinCEN, Year in Review 2025.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Zelle payments that customers sent, then disputed, 2020', ['25,061 Zelle disputes over', 'scams and bad deals. Wells', 'Fargo refunded none.'], 252)
    m = max(d for yr, _, d, _ in Z if yr == 2020); y += 15
    for b in ('JPMorgan Chase', 'Wells Fargo'):
        d, p = next((d, p) for yr, k, d, p in Z if yr == 2020 and k == b)
        c.t(L, y, b, 120, INK, 700); y += 175
        for lab, v, col, ink in (('disputed', d, GREY, INK), ('paid back', p, ACCT, ACCT)):
            x = L + 480; c.t(L, y + 85, lab, 92, INK2, 400, 'lm'); w = v / m * 1690; c.d.rectangle([x, y, x + max(w, 0), y + 170], fill=col) if v else None; c.d.rectangle([x - 4, y - 12, x, y + 182], fill=MUTE); c.t(x + w + 35, y + 85, f'{v:,}', 190 if ink == ACCT else 150, ink, 700, 'lm'); y += 205
        y += 70
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
    c.t(L, y, 'Paid back in 2023, share of disputes', 96, INK, 650); y += 145; g = (R - L) / 3
    for i, (b, p) in enumerate(Z23[:3]): c.t(L + g * i, y, f'{p}%', 210, ACCT, 700); c.t(L + g * i, y + 250, b, 88, INK2)
    c.foot(y + 400, ['Both banks counted disputes over goods and services with the scams. Bank of America', 'had no full count for 2020. The law generally makes no bank refund a payment that the', 'customer sent. Source: U.S. Senate investigations subcommittee, majority staff, 2024.'], 'CARD_2.png')
card1(); card2()
