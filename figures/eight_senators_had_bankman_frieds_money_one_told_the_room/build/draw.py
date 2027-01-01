#!/usr/bin/env python3
"""Draws CARD.png from sources/ and CARD_2.png from the printed page (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, FIRST, PARTY, TOLD, eight
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#b9b4a8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.boxes = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
        for q, n in s.boxes: assert b[2] <= q[0] or b[0] >= q[2] or b[3] <= q[1] or b[1] >= q[3], ('covers', txt, n)
        s.boxes.append((b, txt)); return b
    def parts(s, x, y, bits, size):
        for txt, col, wt in bits: x = s.t(x, y, txt, size, col, wt)[2] + 22
    def head(s, kick, title):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = 232
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 40
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Senate hearing on FTX, December 1, 2022', ['At least eight senators at', 'the FTX hearing had gotten', 'Bankman-Fried\'s money'])
    c.parts(L, y, [('What reached their own campaigns and PACs.', INK2, 400)], 84); y += 108
    y += 27
    E = eight(); x0, x1, h = 1270, 2330, 214; top = max(v[2] for v in E.values())
    for s, v in E.items():
        m = y + h / 2; c.d.rectangle([L, y, R, y + 3], fill=LINE)
        b = c.t(L, m, f'{FIRST[s]} {s}', 96, INK, 600, 'lm'); c.t(b[2] + 24, m + 4, PARTY[s], 70, MUTE, 400, 'lm')
        c.d.rectangle([x0, m - 52, x0 + (x1 - x0) * v[2] / top, m + 52], fill=ACC)
        c.t(R, m, f'${v[2]:,}', 112, ACCT, 700, 'rm'); y += h
    c.foot(y, ['17 senators spoke. Gifts of October 2021 to June 2022, with joint fund shares.', 'Sources: Federal Election Commission; S. Hrg. 117-612.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Senate hearing on FTX, December 1, 2022', ['"You are wrong, Senator.', 'He contributed to you."'])
    c.parts(L, y, [('Dick Durbin tells the other senators about a reporter.', INK2, 400)], 84); y += 150
    p = Image.open(f'{ROOT}/build/page_34_passage.png').convert('L'); p = p.crop((0, 22, p.width, 519)); k = (R - L) / p.width; q = p.resize((R - L, round(p.height * k)), Image.LANCZOS)
    mark = Image.new('RGB', q.size, PAPER); d = ImageDraw.Draw(mark)
    for a, b, e, f in MARKS: d.rectangle([a * k, (b - 22) * k, e * k, (f - 22) * k], fill='#f6c9b4')
    c.i.paste(ImageChops.multiply(mark, Image.merge('RGB', (q, q, q))), (L, y)); y += q.height + 45
    c.foot(y, ['The printed record, page 34. Bankman-Fried gave his campaign and PAC $7,900.', 'Source: U.S. Senate Agriculture Committee, S. Hrg. 117-612.']); c.save('CARD_2.png')
MARKS = [(1210, 349, 2700, 430), (36, 432, 568, 514)]
if __name__ == '__main__': card1(); card2()
