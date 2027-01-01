#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, TOTAL, money, floor_2026
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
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
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
def card1():
    c = Card(3750); c.head('The FBI kept count, 1958 on', ["Moscow paid America's Communist", 'Party over $28 million in cash'], ["Soviet cash received by the FBI's man inside the party,", 'all money up to each date, in dollars of the day'])
    base, top = 2830, 1130; n = len(TOTAL); g = (R - L) / n; w = 330; most = TOTAL[-1][2]
    lab = {'solo_1959': ('$0.17', 'May', '1959'), 'solo_1960': ('$0.52', 'Sept.', '1960'), 'solo_1963': ('$1.64', 'Sept.', '1963'), 'solo_1965': ('$3.26', 'mid-', '1965'), 'solo_1968': ('$5.78', 'April', '1968'), 'solo_total': ('$28', 'In all', '')}
    for i, (k, when, v, _) in enumerate(TOTAL):
        last = k == 'solo_total'; mid = L + g * (i + .5); h = v / most * (base - top); c.d.rectangle([mid - w / 2, base - h, mid + w / 2, base], fill=ACCT if last else ACC)
        txt, a, b = lab[k]; assert last or f'{v / 1e6:.2f}' == txt[1:], (v, txt)
        if last: c.t(mid - w / 2 - 60, top - 20, 'over $28', 250, ACCT, 700, 'ra'); c.t(mid - w / 2 - 60, top + 250, 'million', 150, ACCT, 700, 'ra')
        else: c.t(mid, base - h - 85, txt, 118, INK, 700, 'ms'); c.t(mid, base - h - 22, 'million', 62, INK2, 600, 'ms')
        c.t(mid, base + 30, a, 84, INK if last else INK2, 700 if last else 400, 'ma'); b and c.t(mid, base + 125, b, 84, INK2, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    assert floor_2026()[4] > 140e6
    c.foot(3110, ['The source gives no sums between April 1968 and the total. In dollars of 2026 the', 'total is over $140 million (consumer price index, lowest reckoning). Source: Klehr and', "Haynes, Studies in Intelligence, March 2022, from the FBI's files; the authors' views."]); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('The Supreme Court, June 5, 1961', ['The record said "no evidence."', 'The FBI had counted $519,885.'], ["The Court repeats a federal board's finding on Soviet aid to the party:"])
    p = Image.open(f'{ROOT}/sources/page_57_cut.png').convert('L'); s = (R - L - 120) / p.width; p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS).convert('RGB')
    m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for x0, y0, x1, y1 in MARKS: d.rectangle([x0 * s, y0 * s, x1 * s, y1 * s], fill=MARK)
    p = ImageChops.multiply(p, m); y += 50; c.d.rectangle([L, y, R, y + p.height + 90], fill='white', outline=LINE, width=4); c.i.paste(p, (L + 60, y + 45)); y += p.height + 90 + 110
    b = c.t(L, y, f'${money("solo_1960"):,}', 330, ACCT, 700); c.t(L + 1480, y + 70, 'in Soviet cash, counted by', 92, INK2, 600); c.t(L + 1480, y + 185, 'the FBI by September 1960', 92, INK2, 600)
    c.foot(b[3] + 90, ['The board closed its main hearings in 1952; the count began in 1958. The Court ruled', 'against the party all the same. Sources: 367 U.S. 1, page 57; Klehr and Haynes,', "Studies in Intelligence, March 2022, from the FBI's files; the authors' views."]); c.save('CARD_2.png')
MARKS = [(535, 380, 1948, 460), (28, 472, 890, 548)]  # "there was no evidence that these activities continued after that time"
if __name__ == '__main__': card1(); card2()
