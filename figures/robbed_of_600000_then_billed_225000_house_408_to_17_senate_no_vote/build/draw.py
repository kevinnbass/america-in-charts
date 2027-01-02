#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, dollars, house, senate, QUO
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#b9b3a6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ['Robbed of her savings, then billed', '$225,000 in taxes'], 240) + 50
    lost, tax = dollars('woman', 'lost to the thief'), dollars('woman', 'taxes and penalties')
    c.t(L, y, 'A woman in North Carolina who was tricked by a man online', 88, INK2); y += 165
    for head, n, col, txt in (('What the thief took', lost, PALE, INK), ('What she owed in taxes and penalties', tax, ACC, ACCT)):
        c.t(L, y, head, 104, txt, 700); y += 145
        w = (R - L) * n / lost; c.d.rectangle([L, y, L + w, y + 260], fill=col)
        c.t(L + 45, y + 132, f'about ${n:,.0f}' if n == lost else f'about ${n:,.0f}', 128 if n == lost else 112, INK if n == lost else '#ffffff', 750, 'lm'); y += 330
    y += 25; c.rule(y); y += 50
    c.t(L, y, 'A federal judge in 2023, on a robbed couple in Florida:', 88, INK2); y += 140
    q = QUO[0]['exact_words']; assert q.endswith('the outcome seems unjust.')
    rows = [('"The Court is bound to follow', 0), ('the law, even where, as here,', 0), ('the outcome seems unjust."', 1)]
    assert ' '.join(r for r, _ in rows).strip('"') == q
    f = font('n', 166, 650)
    for l, m in rows:
        n = c.d.textlength(l, font=f)
        if m: c.d.rectangle([L - 10, y - 8, L + n + 14, y + 178], fill=MARK)
        assert L + n <= R, l; c.d.text((L, y), l, font=f, fill=INK); y += 192
    y += 45
    c.foot(y, ['Two cases, no average. AARP puts her loss at $675,000, loans included.', 'People robbed through some fake investments can still deduct the loss.', 'Sources: CPA Practice Advisor, September 29, 2026; Gomas v. United States, 8:22-cv-01271,', 'July 17, 2023, as quoted by Current Federal Tax Developments.'], 'CARD.png')
def card2():
    yes, no = house('Yea'), house('Nay'); assert senate('H.R. 9500') == 0
    c = Card(); y = c.title(75, ['408 to 17 in the House,', 'and no vote in the Senate'], 250) + 50
    c.t(L, y, 'The bill to let fraud victims deduct what was stolen from them', 86, INK2); y += 190
    cols = 50; step = (R - L) / cols
    def grid(y, n, col, out=None, start=0):
        for i in range(start, start + n):
            a, r = i % cols, i // cols; X, Y = L + a * step, y + r * step
            c.d.rectangle([X, Y, X + step - 12, Y + step - 12], fill=col, outline=out, width=5)
    b = c.t(L, y + 120, f'{yes} yes', 170, ACCT, 750, 'ls'); c.t(b[2] + 60, y + 120, f'{no} no', 170, INK, 750, 'ls'); c.t(R, y + 120, 'House, September 15, 2026', 82, INK2, 500, 'rs'); y += 185
    grid(y, yes, ACC); grid(y, no, INK, start=yes); y += int(9 * step) + 85
    c.t(L, y + 120, 'No vote', 170, INK, 750, 'ls'); c.t(R, y + 120, 'Senate, 100 seats', 82, INK2, 500, 'rs'); y += 185
    grid(y, 100, PAPER, PALE); y += int(2 * step) + 70
    c.foot(y, ['Each square is one member. Eight members of the House did not vote.', "The Senate received the bill on September 16, 2026. Its list of recorded votes for 2026,", 'as of January 2, 2027, has none on it.', 'Sources: Clerk of the House, roll call 305; U.S. Senate, roll call votes; H.R. 9500, govinfo.gov.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
