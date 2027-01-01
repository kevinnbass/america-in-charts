#!/usr/bin/env python3
"""Draws CARD.png (the passage of the audit, cut out of its page 11) and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
# the passage picture is page 11 at 600 dots an inch, its corner at 2310, 1690; words to mark in points of the page: left, right, top of the line
DPI, X0, Y0 = 600 / 72, 2310, 1690
def passage(width):
    p = Image.open(f'{ROOT}/sources/audit_page_11_passage.png').convert('RGB'); m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for a, b, y in ((297.7, 379.8, 202.12), (344.9, 483.0, 214.12), (297.7, 411.0, 250.12), (388.3, 472.7, 262.12)):
        d.rectangle([(a - 1.2) * DPI - X0, (y + 1.6) * DPI - Y0, (b + 1.2) * DPI - X0, (y + 13.6) * DPI - Y0], fill=MARK)
    return ImageChops.multiply(p, m).resize((width, p.height * width // p.width), Image.LANCZOS)
def card1():
    c = Card(); y = c.head('Michigan, January 2023 through June 2024', [f"{N['met']} child deaths called for", f"a review. Michigan picked {N['picked']}."], []) + 65
    b = c.t(L - 10, y + 330, str(N['not_picked']), 460, ACCT, 700, 'ls')
    for j, (l, w) in enumerate((("didn't get that review.", 700), ("The state's own protocol said", 400), ('that it "will be completed".', 400))): c.t(b[2] + 70, y + 20 + 112 * j, l, 98, INK if w == 700 else INK2, w)
    y += 440; c.t(L, y, 'The state auditor, April 10, 2025, page 11:', 84, INK, 650); y += 130
    p = passage(R - L - 60); c.d.rectangle([L, y, R, y + p.height + 50], fill='white', outline=GREY, width=4); c.i.paste(p, (L + 30, y + 25)); y += p.height + 105
    c.t(L, y, "The office's reason: many cases and limited resources.", 84, INK, 650); y += 125
    for l in ('OFA: Office of Family Advocate. MDHHS: the state health department.', "SSR: Safe Systems Review, a look back at a child's case to improve the system."): c.t(L, y, l, 74, INK2); y += 96
    c.foot(y + 20, [f"{N['not_picked']} is {N['met']} minus {N['picked']}. Other investigations of these deaths aren't counted here.", 'Source: Michigan Office of the Auditor General, report 491-2201-24.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Michigan, January 2023 through June 2024', [f"{N['no_review']} child deaths met Michigan's", 'rule and got no such review'], [f"Each square is one of the {N['all_met']} reported child deaths that met", "the state's own rule for a Safe Systems Review"]) + 50
    cols = 17; g = (R - L) / cols; q = int(g - 22); kinds = [GREY] * N['picked'] + [ACCT] * N['not_picked'] + [PALE] * N['outside']
    for i, k in enumerate(kinds): x, v = L + (i % cols) * g, y + (i // cols) * (q + 22); c.d.rectangle([x, v, x + q, v + q], fill=k)
    y += (len(kinds) + cols - 1) // cols * (q + 22) + 45
    for k, n, a in ((GREY, N['picked'], 'picked for a review'), (ACCT, N['not_picked'], 'not picked'), (PALE, N['outside'], 'never screened by the office, no review')):
        c.d.rectangle([L, y + 12, L + 100, y + 112], fill=k); b = c.t(L + 150, y + 112, str(n), 150, ACCT if k != GREY else INK2, 700, 'ls'); c.t(L + 470, y + 108, a, 100, INK, 600 if k != GREY else 400, 'ls'); y += 165
    c.foot(y + 15, ["Other investigations of these deaths aren't counted here. Sums: 143 + 27 and 108 + 27.", 'Source: Michigan Office of the Auditor General, April 10, 2025, pages 1 and 11.']); c.save('CARD_2.png')
card1(); card2()
