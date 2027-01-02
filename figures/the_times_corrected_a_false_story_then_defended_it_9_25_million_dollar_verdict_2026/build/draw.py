#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow). The cut passages are the court's own page; only the yellow is added."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#ffe27a'
W, L, R = 3000, 135, 2865; X = L + 95
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[2] <= R + 5, ('runs out', txt, b); return b[2]
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 80
    def head(s, y, when, what):
        s.d.ellipse([L - 2, y + 26, L + 46, y + 74], fill=ACC); s.t(s.t(X, y, when, 88, INK, 700) + 36, y, what, 88, INK2); return y + 126
    def crop(s, y, name, box, origin, pt):
        """box: the marked words in points on the page; origin: the cut's upper left corner; pt: pixels a point"""
        p = Image.open(f'{ROOT}/sources/{name}.png').convert('RGB'); k = pt / 12.5; p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        m = Image.new('RGB', p.size, 'white'); ImageDraw.Draw(m).rectangle([(box[0] - origin[0]) * pt - 6, (box[1] - origin[1]) * pt, (box[2] - origin[0]) * pt + 6, (box[3] - origin[1]) * pt], fill=MARK)
        p = ImageChops.multiply(p, m); s.d.rectangle([X, y, X + p.width + 70, y + p.height + 60], fill='#ffffff', outline=LINE, width=4); s.i.paste(p, (X + 35, y + 30)); return y + p.height + 60 + 70
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.title(75, ['The Times corrected a false', 'story, then defended it in court'], 226); top = y + 50
    y = c.head(y, 'March 2023', 'The story'); c.t(X, y, 'It puts a college freshman in the car at a', 100, k='n', wt=500); c.t(X, y + 118, "deadly shooting. He wasn't there.", 100, k='n', wt=500); y += 118 * 2 + 64
    y = c.head(y, 'June 2023', 'The correction'); c.t(X, y, 'It came days after he sued.', 100, k='n', wt=500); y += 118 + 64
    y = c.head(y, 'In court', 'What the Times argued'); y = c.crop(y, 'order_page_13_substantially_true', (245.6, 277.8, 356.5, 293.4), (153, 276), 7.9)
    y = c.head(y, 'May 2026', 'What the judge wrote of its statements'); y = c.crop(y, 'order_page_2_were_false', (170.9, 137, 228.3, 152.6), (169.2, 135), 11.6)
    last = y; y = c.head(y, 'August 2026', 'The jury finds defamation'); c.t(X - 8, y + 30, '$9.25 million', 330, ACC, 700, 'n'); y += 440
    c.d.rectangle([L + 18, top, L + 26, last + 50], fill=ACC)
    c.foot(y, ["He had ridden in that car earlier that night. Alabama law caps such awards: the court has", 'cut this one, and motions were open in November 2026. The yellow is added.', 'Sources: U.S. District Court, Northern District of Alabama, 7:23-cv-00692, order of', 'May 28, 2026, pages 2, 3 and 13; Associated Press, August 21, 2026.'], 'CARD.png')
def two():
    c = Card(); y = c.title(75, ["The Times hadn't lost a case", 'like this in 50 years'], 226)
    c.t(L, y, 'The New York Times on the verdict, August 20, 2026', 92, INK, 650); y += 150; top = y; f = font('n', 142, 500); g = font('n', 142, 700)
    for l, m in (('The newspaper "had not lost a', ''), ('defamation lawsuit brought in the', ''), ('United States over one of its articles', ''), ('in ', 'more than 50 years"')):
        if m: x = X + c.d.textlength(l, font=f); c.d.rectangle([x - 8, y, x + c.d.textlength(m, font=g) + 8, y + 156], fill=MARK); c.d.text((x, y), m, font=g, fill=INK)
        c.d.text((X, y), l, font=f, fill=INK); y += 178
    assert words(7) == 'had not lost a defamation lawsuit brought in the United States over one of its articles in more than 50 years'
    c.d.rectangle([L, top + 10, L + 16, y - 10], fill=ACC); y += 70
    c.t(L, y, 'Then came a jury in Alabama', 92, INK, 650); y += 180; c.t(L - 8, y, '$9.25 million', 400, ACC, 700, 'n'); y += 480
    c.foot(y, ["The 50 years are the paper's own count. Alabama law caps such awards: the court has", 'cut this one, and motions were open in November 2026.', 'Source: The New York Times, "New York Times Loses Defamation Lawsuit in Alabama".'], 'CARD_2.png')
one(); two()
