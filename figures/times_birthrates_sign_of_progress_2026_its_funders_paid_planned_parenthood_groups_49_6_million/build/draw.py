#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PAY, FORD, HEW, YEARS, total, B2007, B2026
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def title(s, y, lines, z=226):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in src: s.t(L, y, l, 66, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card():
    c = Card(3900); y = c.title(75, ['The Times looked at empty cradles', 'and found a sign of progress']) + 55
    c.t(L, y, 'The New York Times, February 4, 2026', 84, INK2, 600); y += 128; top = y
    for l, hot in (('"Birthrates Are Down.', 0), ('That Can Be a Sign of Progress."', 1)):
        f = font('n', 166, 700 if hot else 500); x = L + 75
        if hot: c.d.rectangle([x - 12, y - 2, x + c.d.textlength(l, font=f) + 12, y + 182], fill=MARK)
        c.d.text((x, y), l, font=f, fill=INK); y += 200
    c.d.rectangle([L, top + 10, L + 16, y - 15], fill=ACC); y += 50
    for l in ('The Times team that ran it, Headway, is funded through grants from', 'the Ford and Hewlett foundations, among others.'): c.t(L, y, l, 86, INK); y += 110
    y += 50; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 45
    c.t(L, y, 'What those two paid Planned Parenthood groups, 2016 to 2025', 90, INK, 650); y += 125
    y1, y0, x0, step = y + 130, y + 1330, L + 20, 272; top = max(total(PAY, None, v) for v in YEARS); H = lambda v: v * (y0 - y1) / top
    for i, v in enumerate(YEARS):
        x = x0 + i * step; h, f = total(PAY, HEW, v), total(PAY, FORD, v); a = y0 - H(h)
        c.d.rectangle([x, a, x + 200, y0], fill=ACC); c.d.rectangle([x, a - H(f), x + 200, a - 5], fill=INK2)
        c.t(x + 100, a - H(f) - 22, f'{(h + f) / 1e6:.1f}', 80, INK, 650, 'ms'); c.t(x + 100, y0 + 30, str(v), 78, INK2, 500, 'ma')
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    c.t(R, y1 + 130, f'${total(PAY) / 1e6:.1f} million', 218, ACCT, 750, 'rs')
    for k, (col, n) in enumerate(((INK2, f'Ford ${total(PAY, FORD) / 1e6:.1f} million'), (ACC, f'Hewlett ${total(PAY, HEW) / 1e6:.1f} million'))):
        yy = y1 + 215 + k * 116; c.d.rectangle([1750, yy, 1816, yy + 66], fill=col); c.t(1845, yy + 33, n, 88, INK, 600, 'lm')
    c.foot(y0 + 160, ['Millions of dollars as paid, not adjusted for prices. All purposes, in America and abroad.', "The Times names its funders at the story's foot and says they have no control over stories.", "Sources: the two foundations' tax returns (Form 990-PF), 2016 to 2025; The New York Times."]); c.save('CARD.png')
def card_2():
    c = Card(3900); y = c.title(75, ['America had 720,000 fewer babies', 'in 2026 than in 2007']) + 35
    c.t(L, y, 'Births in the year to June 30 of each, U.S. Census Bureau', 92, INK2); y += 200
    y1, y0 = y + 230, y + 1950; H = lambda v: v * (y0 - y1) / B2007
    c.d.rectangle([1700, y1, 2650, y0], fill='#f1dcd2')
    for x, v, yr, col, tc in ((350, B2007, '2007', INK2, INK), (1700, B2026, '2026', ACC, ACCT)):
        c.d.rectangle([x, y0 - H(v), x + 950, y0], fill=col); c.t(x + 475, y0 + 36, yr, 116, INK, 700, 'ma')
        c.t(x + 475, (y0 - H(v)) + 190, f'{v:,}', 160, '#ffffff', 700, 'ms')
    c.t(2175, y1 - 38, '720,000 fewer', 150, ACCT, 750, 'ms')
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    c.foot(y0 + 225, ['Births per woman: 2.12 in 2007, about 1.6 in 2024. It takes 2.11 to replace the parents.', 'The count for 2026 is an estimate and gets revised. The difference is 722,000.', 'Sources: U.S. Census Bureau, December 2026 and Statistical Abstract 2012; World Bank.']); c.save('CARD_2.png')
card(); card_2()
