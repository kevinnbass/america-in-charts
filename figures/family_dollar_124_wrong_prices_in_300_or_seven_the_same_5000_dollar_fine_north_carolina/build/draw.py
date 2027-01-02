#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#ddd7c8'
W, L, R = 3000, 135, 2865
FIVE = {(r[1], r[2]): r for r in count()['1_fines_of_5000_dollars.tsv'][1:]}
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.12)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ['124 wrong prices or seven:', 'the same $5,000 fine'], 250) + 40
    c.t(L, y, 'Two Family Dollar stores in North Carolina, 300 items scanned in each', 78, INK2); y += 175
    step, mark, cols = 64, 52, 20; wide = cols * step - (step - mark); bottom = y
    for x, key in ((L, ('New Bern', 'September 2026')), (R - wide, ('Indian Trail', 'May 2025'))):
        r = FIVE[key]; n, m = int(r[3]), int(r[4]); assert m == 300 and r[6] == '5000'
        c.t(x, y, f'{key[0]}, {key[1]}', 84, INK, 650)
        b = c.t(x, y + 330, str(n), 230, ACCT, 750, 'ls'); c.t(b[2] + 35, y + 330, 'rang up too high', 80, INK, 650, 'ls')
        top = y + 400
        for k in range(m):
            px, py = x + k % cols * step, top + k // cols * step; c.d.rectangle([px, py, px + mark, py + mark], fill=ACC if k < n else PALE)
        bottom = top + (m // cols) * step
        b = c.t(x, bottom + 235, '$5,000', 230, INK, 750, 'ls'); c.t(b[2] + 35, bottom + 235, 'fine', 100, INK, 650, 'ls')
    y = bottom + 310
    c.foot(y, ["$5,000 is the most the state's law allows for a violation, since 1991. Smaller fines exist.",
               'New Bern was at its fourth failed inspection. Indian Trail had failed about every other',
               'month for two years. A store fails when more than 2 percent ring up too high.',
               'Source: N.C. Department of Agriculture and Consumer Services, October 19, 2026, and',
               'July 10, 2025; General Statutes, section 81A-30.1.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["What Dollar General's own", 'audits found is blacked out'], 250) + 40
    c.t(L, y, 'Lawsuit of the FTC and 30 states, page 40, blacked out in the public copy:', 78, INK2); y += 125
    p = Image.open(f'{ROOT}/sources/lawsuit_page_40_paragraphs_90_and_91.png').convert('RGB'); n = R - L - 40; h = round(p.height * n / p.width); p = p.resize((n, h), Image.LANCZOS)
    s = p.width / 2655
    px = p.load(); box = [int(v * s) for v in (430, 22, 1652, 108)]
    mr, mg, mb = (int(MARK[j:j + 2], 16) for j in (1, 3, 5))
    for yy in range(box[1], box[3]):
        for xx in range(box[0], box[2]): g = px[xx, yy][0] / 255; px[xx, yy] = (int(mr * g), int(mg * g), int(mb * g))
    c.d.rectangle([L, y, L + 14, y + h], fill=ACC); c.i.paste(p, (L + 40, y)); c.d.rectangle([L + 40, y, R, y + h], outline=LINE, width=3); y += h + 60
    c.t(L, y, 'Who shops there, same lawsuit, page 4:', 84, INK, 650); y += 125
    f = font('n', 124, 600)
    for l in ('"Households earning $35,000 or less', "represent 60% of the company's total revenue.\""):
        if '60%' in l: a = L + c.d.textlength('represent ', font=f); c.d.rectangle([a - 10, y - 14, a + c.d.textlength('60%', font=f) + 10, y + 126], fill=MARK)
        c.d.text((L, y), l, font=f, fill=INK); y += 145
    y += 45
    c.foot(y, ["Yellow added. These are the lawsuit's claims.", 'Dollar General says its goal is "100% accuracy" and that it will fight the case.',
               'Source: FTC and others v. Dollar General Corporation, No. 3:26-cv-01693, document 102,', 'November 20, 2026, paragraphs 5, 90 and 91; Dollar General, November 20, 2026.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
