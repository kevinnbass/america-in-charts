#!/usr/bin/env python3
"""Draws CARD.png (the auditors' sentence) and CARD_2.png (one house, eight crossings) from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PASS, fact, house
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#e9b9a5', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, top=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = top
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 30
    def passage(s, x, y, text, marked, size, right):
        """the passage set word for word; each marked phrase gets a marker behind it"""
        ws = text.split(' '); hot = {}
        for m in marked:
            q = m.split(' '); i = next(i for i in range(len(ws)) if ws[i:i + len(q)] == q); hot.update({j: i for j in range(i, i + len(q))})
        f = font('n', size, 480); sp = s.d.textlength(' ', font=f); lines = [[]]; cx = x
        for i, w in enumerate(ws):
            n = s.d.textlength(w, font=f)
            if cx + n > right: lines.append([]); cx = x
            lines[-1].append((i, w, cx, n)); cx += n + sp
        for row in lines:
            for g in {hot[i] for i, *_ in row if i in hot}: p = [r for r in row if hot.get(r[0]) == g]; s.d.rectangle([p[0][2] - 14, y + size * .02, p[-1][2] + p[-1][3] + 14, y + size * 1.12], fill=MARK)
            for _, w, a, _ in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.32)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('United States, fiscal year 2023', ['Washington released children', "to addresses that didn't exist"]); n = str(fact('two_addresses'))
    b = c.t(L - 10, y + 430, n, 560, ACCT, 700, 'ls'); c.t(b[2] + 70, y + 235, 'children', 150, INK, 700, 'ls'); c.t(b[2] + 70, y + 420, 'released to two addresses', 120, INK2, 500, 'ls'); y += 560
    c.t(L, y, "Homeland Security's inspector general found:", 84, INK2, 600); y += 140
    p = PASS['two_addresses']['passage']; text = p[:p.index(' Of the 34')]; top = y; box = c.d; im = c.i.copy()
    end = c.passage(L + 80, y + 60, text, ['these addresses did not exist.', 'released 34 UACs', 'nonexistent addresses.'], 176, R - 70)
    c.i.paste(im); c.d.rectangle([L, top, R, end + 50], fill='white', outline='#cfc9bb', width=4); c.passage(L + 80, y + 60, text, ['these addresses did not exist.', 'released 34 UACs', 'nonexistent addresses.'], 176, R - 70)
    c.foot(end + 120, ["HHS ORR: the health department's refugee office. UACs: children who came without", 'a parent. Where the 34 lived is not in the report. Set in our type, the yellow is ours.', 'Source: Homeland Security inspector general, OIG-25-21, March 25, 2025, page 5.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('United States, border app, 2023', [f'{fact("house")} travelers named one', 'four-bedroom house as their destination'])
    c.t(L, y, 'How many named it at each of the eight border crossings.', 84, INK2); c.t(L, y + 108, 'Each crossing could see only its own appointments.', 84, INK2); y += 300
    h, x0 = 218, 790; k = (2560 - x0) / house()[0][1]
    for i, (p, n) in enumerate(house()):
        top = i == 0; c.d.rectangle([x0, y + 24, x0 + n * k, y + h - 24], fill=ACCT if top else PALE); c.t(x0 - 40, y + h / 2, p, 100, INK, 700 if top else 500, 'rm'); c.t(x0 + n * k + 36, y + h / 2, str(n), 150 if top else 120, ACCT, 700, 'lm'); y += h
    c.foot(y + 70, ['The home they said they were going to, not proof that they lived there. Sign-ups', 'from January 12 to August 18, 2023. Some may be related.', 'Source: Homeland Security inspector general, OIG-24-48, August 19, 2024, page 15.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
