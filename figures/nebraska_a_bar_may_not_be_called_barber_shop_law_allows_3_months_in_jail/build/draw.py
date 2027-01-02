#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow). The passages are cut word by word out of the court's order and set in new lines; only the yellow is added."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, number
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, DEEP, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3c1e', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[2] <= R + 5, ('runs out', txt, b); return b[2]
    def title(s, lines):
        y, z = 75, 222
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.03)
        return y + 65
    def passage(s, y, cut, marks, step=188):
        """marks: first and last word of each marked run, counted from 1."""
        src = Image.open(f'{ROOT}/sources/{cut}').convert('RGB'); ws = [w for w in WORDS if w['cut'] == cut]; x0, xr, gap = L + 95, R - 35, 40
        on = lambda n: any(a <= n <= b for a, b in marks); rows, row, x = [], [], x0
        for w in ws:
            n, l, t, r, b = (int(w[k]) for k in ('order', 'left', 'top', 'right', 'bottom'))
            if x + r - l > xr: rows.append(row); row, x = [], x0
            row.append((n, x, l, t, r, b)); x += r - l + gap
        rows.append(row); end = y + len(rows) * step + 62
        s.d.rectangle([L + 50, y, R, end], fill='#ffffff', outline=LINE, width=4); s.d.rectangle([L, y, L + 16, end], fill=ACC); y += 45
        for row in rows:
            for k, (n, x, l, t, r, b) in enumerate(row):
                if on(n):
                    last = k == len(row) - 1 or not on(n + 1)
                    s.d.rectangle([x - 12, y - 4, x + r - l + (12 if last else gap), y + b - t + 8], fill=MARK)
            for n, x, l, t, r, b in row:
                p = src.crop((l - 6, t, r + 6, b)); s.i.paste(ImageChops.multiply(s.i.crop((x - 6, y, x - 6 + p.width, y + p.height)), p), (x - 6, y))
            y += step
        return end
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 64, MUTE); y += 82
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def one():
    c = Card(); y = c.title(['Naming your bar Barber Shop', 'is a crime in Nebraska'])
    p = Image.open(f'{ROOT}/sources/order_page_3_the_room_at_the_door.png').convert('RGB'); w = 1230; h = round(w * p.height / p.width)
    c.i.paste(p.resize((w, h), Image.LANCZOS), (L, y)); x = L + w + 85
    c.t(x, y + 5, f'{number("jail, at most")} months', 310, DEEP, 650, 'n')
    for k, l in enumerate(['in jail, at most, for using', "the name without a", "barber's license"]): c.t(x, y + 390 + k * 122, l, 100, INK, 700)
    for k, l in enumerate(["The room at the bar's door,", "from the court's order.", 'Behind it: a bouncer and a bar.']): c.t(x, y + h - 285 + k * 100, l, 80, INK2)
    y += h + 65
    c.t(L, y, 'The law, Nebraska Revised Statute 71-201, paragraph 5:', 96, INK, 700); y += 140
    y = c.passage(y, 'order_page_23_the_law.png', [(14, 17)]) + 60
    c.foot(y, ['Or a $500 fine, or both (28-106 and 71-220). The state says that the name misleads people.', 'A first ruling in April 2026 agreed; the bar appealed.', "Photo and passage: U.S. District Court, Nebraska, No. 8:26CV65, order of April 20, 2026,", 'pages 3 and 23; photo cropped, lines reset, yellow added.'], 'CARD.png')
def two():
    c = Card(); y = c.title(['Nebraska approved the name, then', 'told the bar it broke the law'])
    for day, who, cut, marks in (('February 2025', "The court, on what the bar did and got:", 'order_page_2_the_name_approved.png', [(4, 5), (29, 33)]),
                                 ('April 2025', "The state's barber board writes to the bar:", 'order_page_9_the_letter.png', [(10, 11), (16, 18), (29, 31)])):
        c.t(L, y, day, 180, DEEP, 650, 'n'); y += 215
        c.t(L, y, who, 96, INK, 700); y += 140
        y = c.passage(y, cut, marks, 180) + 70
    c.foot(y, ['The name was registered by the Secretary of State. The board\'s letter also says: "We are', 'confident that this matter can be resolved amicably." The bar sued in February 2026.', 'Passages: U.S. District Court, Nebraska, No. 8:26CV65, order of April 20, 2026,', 'pages 2 and 9; lines reset, yellow added.'], 'CARD_2.png')
if __name__ == '__main__': one(); two()
