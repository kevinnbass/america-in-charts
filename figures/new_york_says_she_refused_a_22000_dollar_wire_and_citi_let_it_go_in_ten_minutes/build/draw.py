#!/usr/bin/env python3
"""Draws CARD.png (three passages of New York's complaint) and CARD_2.png (Zelle fraud claims paid back, by year), both from sources/. Python 3 and Pillow."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SAID, YEARS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, LINE, RUST, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#c4beb0', '#ffe27a'
W, L, R = 3000, 110, 2890
def font(kind, size, wt):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 48] if kind == 'n' else [24, wt]); return f
def curl(s): return s.replace("'", '\u2019')
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); txt = curl(txt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, rows, sub):
        """rows of (text, color) parts; the biggest size at which every row fits"""
        z = 240
        while max(s.d.textlength(curl(''.join(p for p, _ in r)), font=font('n', z, 650)) for r in rows) > R - L: z -= 2
        y = 90
        for r in rows:
            x = L
            for p, c in r: s.t(x, y, p, z, c, 650, k='n'); x += s.d.textlength(curl(p), font=font('n', z, 650))
            y += int(z * 1.04)
        y += 34
        for l in sub: s.t(L, y, l, 76, INK2, 500); y += 98
        return y + 62
    def passage(s, y, text, marked, size=138):
        """a passage of the paper in a white box, word by word, the marked words on yellow"""
        words = text.split(' '); q = marked.split(' '); k = next(i for i in range(len(words)) if words[i:i + len(q)] == q); hot = set(range(k, k + len(q)))
        f = font('n', size, 450); sp = s.d.textlength(' ', font=f); rows = [[]]; x0 = L + 70; x = x0
        for i, w in enumerate(words):
            n = s.d.textlength(curl(w), font=f)
            if x + n > R - 60: rows.append([]); x = x0
            rows[-1].append((i, curl(w), x, n)); x += n + sp
        h = int(size * 1.32); end = y + 40 + h * len(rows) + 34
        s.d.rectangle([L, y, R, end], fill='white', outline=LINE, width=5); y += 40
        for row in rows:
            for i, w, a, n in row:
                if i in hot: s.d.rectangle([a - 12, y + size * .03, a + n + (sp + 12 if i + 1 in hot and i != row[-1][0] else 12), y + size * 1.08], fill=MARK)
            for i, w, a, n in row: s.d.text((a, y), w, font=f, fill=INK)
            y += h
        return end
    def foot(s, y, src):
        for l in src: s.t(L, y, l, 62, INK2, 400); y += 80
        s.i = s.i.crop((0, 0, W, y + 50))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def said(start):
    return next(r['exact_words'] for r in SAID if r['exact_words'].startswith(start))
def card1():
    c = Card(); y = c.title([[('New York says she refused the wire,', INK)], [('and ', INK), ('Citi sent $22,000 anyway.', RUST)]], ["Consumer B in the State's lawsuit against Citibank, March 3, 2022"])
    first = said('Consumer B pressed').split(' She was')[0]; assert first.endswith('transaction.')
    for head, text, mark in (('2:00 p.m. Her phone rings, a machine asks about the wire', first, 'deny the legitimacy'),
                             ('Ten minutes later', '... ' + said('at 2:10 p.m.') + ' ...', 'Citi accepted a $22,000 Payment Order'),
                             ("April 18, 2022, Citi's letter to her", said('You did not take'), 'You did not take adequate steps')):
        c.t(L, y, head, 88, INK, 650); y = c.passage(y + 122, text, mark) + 58
    c.foot(y + 6, ['Allegations; in January 2025 a judge threw out part of the lawsuit and let the rest go on.', 'Two days before the wire she gave personal information to a scammer posing as Citi.', "Citi argues that the federal law on electronic payments doesn't cover wires.", 'Source: New York Attorney General, complaint, January 30, 2024, paragraphs 140 to 152.', 'Set in our type. The yellow is ours.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.title([[('Three banks refunded ', INK), ('38%', RUST), (' of Zelle', INK)], [('fraud claims. It was 62%.', INK)]], ['Share of Zelle payments disputed as fraud that were paid back in full,', 'JPMorgan Chase, Bank of America and Wells Fargo together'])
    base = y + 1480; step = (R - L) / len(YEARS); bw = step * .74; H = 1300; top = max(v for _, v in YEARS)
    for i, (a, v) in enumerate(YEARS):
        x = L + i * step + (step - bw) / 2; last = a == YEARS[-1][0]
        c.d.rectangle([x, base - v / top * H, x + bw, base], fill=RUST if last else GREY)
        c.t(x + bw / 2, base - v / top * H - 24, f'{v}%', 150, RUST if last else INK, 700, 'mb'); c.t(x + bw / 2, base + 34, str(a), 92, INK2, 500, 'ma')
    c.d.rectangle([L, base, R, base + 6], fill=INK)
    c.foot(base + 190, ['Counted in payments. Some claims filed as fraud can turn out to be something else, such as', "scams in which the customer sent the money. The law doesn't make banks pay those back.", "Source: Senate Permanent Subcommittee on Investigations, majority staff, July 23, 2024, Figure 5."]); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
