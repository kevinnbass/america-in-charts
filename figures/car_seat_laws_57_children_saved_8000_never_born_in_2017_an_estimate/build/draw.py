#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, S, need, facts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#d9d4c7'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 50
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); f = facts(); cols = 125; p = (R - L) / cols; q = p * .74
    def squares(y, n, col, per=cols):
        for i in range(n): x0, y0 = L + (i % per) * p, y + (i // per) * p; c.d.rectangle([round(x0), round(y0), round(x0 + q), round(y0 + q)], fill=col)
        return y + -(-n // per) * p
    y = c.title(75, ['Lawmakers turned the', 'back seat into birth control'])
    for l in ("What State car seat laws did in 2017, by two economists' estimate.", 'Each square is one child.'): c.t(L, y, l, 84, INK2); y += 108
    y += 70; b = c.t(L, y, str(f['saved']), 250, INK, 700); c.t(b[2] + 50, b[3], 'saved from death in a crash', 116, INK, 600, a='ls'); y = squares(b[3] + 65, f['saved'], INK, 19) + 100
    b = c.t(L, y, f'About {f["born"]:,}', 250, ACCT, 700); c.t(b[2] + 50, b[1] + (b[3] - b[1]) * .84, 'never born', 116, ACCT, 600, a='ls'); y = squares(b[3] + 50, f['born'], ACC) + 75
    c.foot(y, ['An estimate from one study, not a count. The births are third children. For the lives saved,', 'a review of its 2020 version gives a range of 0 to 140. Injuries prevented are not in it.', 'Source: Nickerson and Solomon, Journal of Law and Economics, 2024.'], 'CARD.png')
GRID = {'AK': (0, 0), 'ME': (0, 10), 'VT': (1, 9), 'NH': (1, 10), 'WA': (2, 0), 'ID': (2, 1), 'MT': (2, 2), 'ND': (2, 3), 'MN': (2, 4), 'IL': (2, 5), 'WI': (1, 5), 'MI': (2, 6), 'NY': (2, 8), 'RI': (2, 9), 'MA': (2, 10), 'OR': (3, 0), 'NV': (3, 1), 'WY': (3, 2), 'SD': (3, 3), 'IA': (3, 4), 'IN': (3, 5), 'OH': (3, 6), 'PA': (3, 7), 'NJ': (3, 8), 'CT': (3, 9), 'CA': (4, 0), 'UT': (4, 1), 'CO': (4, 2), 'NE': (4, 3), 'MO': (4, 4), 'KY': (4, 5), 'WV': (4, 6), 'VA': (4, 7), 'MD': (4, 8), 'DE': (4, 9), 'AZ': (5, 1), 'NM': (5, 2), 'KS': (5, 3), 'AR': (5, 4), 'TN': (5, 5), 'NC': (5, 6), 'SC': (5, 7), 'DC': (5, 8), 'OK': (6, 3), 'LA': (6, 4), 'MS': (6, 5), 'AL': (6, 6), 'GA': (6, 7), 'HI': (7, 0), 'TX': (7, 3), 'FL': (7, 8)}
def card2():
    c = Card(); f = facts(); assert len(set(GRID.values())) == len(GRID) == 51 and f['dc']
    y = c.title(75, [f'In {f["states"]} States, a 7-year-old', 'still needs a seat'])
    for l in ('Can a child of 7 who is 4 feet tall and weighs 50 pounds', 'ride with a seat belt alone? State laws, January 2027'): c.t(L, y, l, 84, INK2); y += 108
    y += 60
    for x, col, tx, lab in ((L, ACC, ACCT, 'No, seat or booster'), (L + 1330, GREY, INK2, 'Yes, the belt is enough')): c.d.rectangle([x, y, x + 90, y + 90], fill=col); c.t(x + 120, y + 45, lab, 96, tx, 700, a='lm')
    y += 160; p = (R - L) / 11; h = 236
    for r in S:
        a, b = GRID[r['code']]; x0, y0 = L + b * p, y + a * h; n = need(r)
        c.d.rectangle([x0 + 5, y0 + 5, x0 + p - 5, y0 + h - 5], fill=ACC if n else GREY); c.t(x0 + p / 2, y0 + h / 2, r['code'], 100, PAPER if n else INK, 700, a='mm')
    y += 8 * h + 60
    c.foot(y, ['Washington, D.C., needs a seat too. A lap belt without a shoulder belt, a medical', 'reason and the like can change the rule. In the mid-1980s the average State let a child', 'out before 3. Sources: Insurance Institute for Highway Safety; Reason, 2020.'], 'CARD_2.png')
card1(); card2()
