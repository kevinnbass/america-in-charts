#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SIX, CAP, SIZE, REVENUE, total, name
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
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
        s.i = s.i.crop((0, 0, W, y + 40))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Paycheck Protection Program, March 2021', ['Six radio companies, one suite:', '$2 under the $20 million cap'], ['Each bar is one loan and starts where the one above it ends.', 'All six list 3280 Peachtree Road NW, Suite 2200, Atlanta.'])
    X = lambda v: L + float(v) * (R - 60 - L) / float(CAP); top = y + 180; h, gap = 150, 42; end = top + 6 * (h + gap)
    c.t(X(CAP) + 50, y + 65, f'The cap for one corporate group: ${CAP:,}', 84, INK, 650, 'ra')
    at = 0
    for i, r in enumerate(SIX):
        v = int(r['InitialApprovalAmount']); t = top + i * (h + gap); x0, x1 = X(at), X(at + v); big = i < 2
        c.d.rectangle([x0, t, x1, t + h], fill=ACCT if big else ACC); n = name(r).replace(' LLC', '')
        if big: c.t(x0 + 28, t + h / 2, n, 70, PAPER, 600, 'lm'); c.t(x1 - 30 if i == 0 else x0 - 35, t + h / 2, f'${v:,}', 84, PAPER if i == 0 else INK2, 700, 'rm')
        else: q = f'${v:,}'; c.t(x0 - 35, t + h / 2, q, 84, INK2, 700, 'rm'); c.t(x0 - 35 - c.d.textlength(q, font=font('i', 84, 700)) - 40, t + h / 2, n, 74, INK, 600, 'rm')
        at += v
    c.d.rectangle([L - 3, top - 20, L + 1, end], fill=MUTE); c.d.rectangle([X(CAP) - 4, top - 20, X(CAP) + 4, end], fill=INK)
    c.t(L, end + 20, '$0', 78, MUTE)
    c.t(R, end + 95, f'${total(SIX):,}', 330, ACCT, 700, 'ra'); c.t(R, end + 470, 'the six loans together, all forgiven in October 2021', 92, INK2, 600, 'ra')
    c.foot(end + 640, ['The cap covers companies with one majority owner. The loan file names no owners and', 'gives no reason for the sum. Own addition from the loan file ($150,000 and more).', 'Sources: Small Business Administration; Federal Register, January 14, 2021, p. 3702.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Radio companies, dollars a year', ['Small radio stopped at $41.5 million.', 'Cumulus took in $916 million'], ["The Small Business Administration's size line for radio stations,", 'subsidiaries included, and the yearly revenue of Cumulus Media'])
    y += 90; m = float(REVENUE[2021])
    for who, what, v, col, ink in (('Largest "small" radio company', 'size table in force from August 2019', SIZE, PALE, INK2), ('Cumulus Media, 2020', 'the year before the loans', REVENUE[2020], ACC, INK2), ('Cumulus Media, 2021', 'its subsidiaries got $20.0 million in the loans', REVENUE[2021], ACCT, ACCT)):
        b = c.t(L, y, who, 96, INK, 650); c.t(b[2] + 40, y + 12, what, 80, MUTE); y += 150; w = float(v) / m * (R - L); c.d.rectangle([L, y, L + w, y + 260], fill=col)
        q = f'${float(v) / 1e6:.1f} million' if v == SIZE else f'${float(v) / 1e6:.0f} million'
        c.t(L + w + 45 if v == SIZE else L + w - 45, y + 130, q, 170, ink if v == SIZE else PAPER, 700, 'lm' if v == SIZE else 'rm'); y += 400
    c.foot(y, ['Congress let radio groups qualify by location, with up to 500 workers at each, so being', 'over this line did not shut them out. The $20.0 million is from the company\'s own filing.', 'Sources: Small Business Administration, size table of August 19, 2019; Cumulus Media,', 'annual report for 2021 (Form 10-K).']); c.save('CARD_2.png')
card1(); card2()
