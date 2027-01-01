#!/usr/bin/env python3
"""Draws CARD.png (the two numbers, from sources/) and CARD_2.png (one passage of the IRS). Python 3 and Pillow."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, P, waiver
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 36
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40))
    def passage(s, x, y, text, marked, size, right):
        words = text.split(' '); hot = set()
        for m in marked:
            q = m.split(' '); i = next(i for i in range(len(words)) if words[i:i + len(q)] == q); hot |= set(range(i, i + len(q)))
        f = font('n', size, 480); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(words):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        for row in rows:
            for i, w, a, n in row:
                if i in hot: s.d.rectangle([a - 10, y - size * .01, a + n + (sp + 10 if i + 1 in hot and i != row[-1][0] else 10), y + size * 1.09], fill=MARK)
            for i, w, a, n in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.34)
        return y
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    g, c, *_ = waiver(); k = Card()
    y = k.head('IRS penalties for filing or paying late, fiscal 2025', ['The IRS forgave penalties.', 'You had to know to ask.'], ['Taxpayers with a clean record could get the penalty waived,', 'but generally had to ask for it'])
    y += 110; full = R - L
    for n, big, line, col in ((g, f'nearly {g:,}', 'taxpayers got the waiver', INK), (c, f'over {c / 1e6:.1f} million', 'would have gotten it if it had been automatic', ACCT)):
        k.t(L, y, big, 230, col, 700); y += 275; k.t(L, y, line, 96, INK2, 600); y += 150
        k.d.rectangle([L, y, L + full * n / c, y + 300], fill=GREY if n == g else ACCT); y += 430
    k.foot(y - 20, ['Taxpayers are people and businesses. The second number is an estimate by the', 'Taxpayer Advocate, an office inside the IRS. In July 2026 the IRS announced', 'automatic waivers. Source: National Taxpayer Advocate, July 8, 2026.']); k.save('CARD.png')
def card2():
    k = Card(); y = k.head('IRS, Topic no. 415, minimal rental use', ['Rent your home for 14 days:', '\u201cdon\u2019t report\u201d the income'], ['For a home that you also use yourself for more than 14 days that year'])
    y += 70; s = P['rent_irs']['passage'].replace("'", '\u2019'); top = y; b = k.passage(L + 75, y + 60, s, ['fewer than 15 days.', 'don\u2019t report any of the rental income'], 158, R - 75) + 50
    k.d.rectangle([L, top, R, b], outline='#cfc9bb', width=4)
    k.foot(b + 90, ['From day 15 on, all of the rent counts. Federal income tax only: cities and States', 'have rules of their own. Source: IRS, Topic no. 415, January 1, 2027, and Publication 527.', 'Set in our type. The yellow is ours.']); k.save('CARD_2.png')
card1(); card2()
