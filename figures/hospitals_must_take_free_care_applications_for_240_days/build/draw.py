#!/usr/bin/env python3
"""Draws CARD.png (the 240 days and the refund passage) and CARD_2.png (income limits) from sources/. Python 3 and Pillow."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DAYS, DOLLARS, P
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#f3d9a4'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 35
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 35))
    def passage(s, x, y, text, marked, size, right):
        words = text.split(' '); q = marked.split(' '); i0 = next(i for i in range(len(words)) if words[i:i + len(q)] == q); hot = set(range(i0, i0 + len(q)))
        f = font('n', size, 450); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(words):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        for row in rows:
            for c in row:
                if c[0] in hot: s.d.rectangle([c[2] - 10, y - size * .02, c[2] + c[3] + (sp + 10 if c[0] + 1 in hot and c is not row[-1] else 10), y + size * 1.06], fill=MARK)
            for _, w, a, _ in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.3)
        return y
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('IRS rules for nonprofit hospitals', ['You have 240 days to ask', 'your hospital for free care'], ['Counted from the first bill after you leave the hospital'])
    y += 70; X = lambda d: L + (R - L) * d / DAYS[1]
    for d, col, big, l1 in ((DAYS[1], ACCT, f'{DAYS[1]} days', 'The hospital must take your application'), (DAYS[0], GREY, f'{DAYS[0]} days', 'No lawsuit, no credit report')):
        c.t(L, y, l1, 92, INK if col == ACCT else INK2, 600); y += 130
        c.d.rectangle([L, y, X(d), y + 300], fill=col); c.t(L + 50, y + 150, big, 210, PAPER if col == ACCT else INK, 700, 'lm'); y += 385
    y += 5; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 45
    c.t(L, y, 'If you already paid and you qualify', 92, ACCT, 700); y += 145
    y = c.passage(L + 60, y, '"' + P['irs_refund'].replace('the hospital facility is', '... the hospital facility is', 1).split(' for the care (')[0] + ' ..."', 'refund any excess payments', 136, R) + 40
    c.foot(y, ['FAP-eligible: you qualify under the hospital\'s financial assistance policy. Each', 'hospital sets its own limits. Both times can be longer. Refunds from $5.', 'Source: IRS, Billing and Collections, Section 501(r)(6), July 2, 2026.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Five big nonprofit hospital groups', ['At two big hospitals, a family', 'making $82,500 can get free care'], ['Yearly income limits for a family of four without insurance,', 'by each group\'s own rules and the 2026 poverty line of $33,000'])
    y += 45; c.d.rectangle([L, y, L + 70, y + 70], fill=ACCT); c.t(L + 95, y + 35, 'free care', 84, INK, 600, 'lm'); c.d.rectangle([L + 620, y, L + 690, y + 70], fill=PALE); c.t(L + 715, y + 35, 'lower prices', 84, INK, 600, 'lm'); y += 145
    top = 198000; X = lambda v: L + (R - L - 10) * v / top
    for g, _, _, f, l, _ in DOLLARS:
        c.t(L, y, g, 88, INK, 600); y += 115; c.d.rectangle([L, y, X(l), y + 200], fill=PALE); c.d.rectangle([L, y, X(f), y + 200], fill=ACCT)
        c.t(X(f) - 30, y + 100, f'${f:,}', 120, PAPER, 700, 'rm'); c.t(X(l) - 30, y + 100, f'${l:,}', 120, ACCT, 700, 'rm'); y += 262
    c.foot(y + 15, ['Most groups ask for residents of their State, and the Mayo and Kaiser rules are of', '2025. Savings may count. Sources: the policies of Northwestern, Cleveland Clinic,', 'Kaiser and Mass General Brigham; Mayo Clinic\'s tax return; HHS. Own arithmetic.']); c.save('CARD_2.png')
card1(); card2()
