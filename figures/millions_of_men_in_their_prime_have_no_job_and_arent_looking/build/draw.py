#!/usr/bin/env python3
"""python3 build/draw.py [SECOND_FILE]   draws CARD.png and the three previews from sources/, and the second form of the picture if a file is named. Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFont
import count
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(f'{HERE}/fonts/' + ('newsreader' if kind == 'n' else 'inter') + '.woff2', size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
s = count.series(); OUT = {y: 100 * o / a for y, (n, a, o, u, e) in s.items()}; LOOK = {y: 100 * u / a for y, (n, a, o, u, e) in s.items()}

class Card:
    def __init__(self, kicker, title, under, h):
        self.im = Image.new('RGB', (W, h), PAPER); self.d = ImageDraw.Draw(self.im); self.h = h; x = L; f = font('i', 72, 600)
        for ch in kicker: self.d.text((x, 105), ch, font=f, fill=MUTE); x += self.d.textlength(ch, font=f) + 8
        assert x < R; self.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(self.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): self.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        self.y = 280 + len(title) * int(z * 1.07) + 45; self.t(L, self.y, under, 90, INK2)
    def t(self, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = self.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= self.h - 60, ('past the margin', q, b)
        self.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(self, y, bold, small):
        self.d.rectangle([L, y, R, y + 3], fill=LINE); self.t(L, y + 42, bold, 84, wt=600)
        for k, q in enumerate(small): b = self.t(L, y + 155 + k * 95, q, 72, MUTE)
        self.im = self.im.crop((0, 0, W, int(b[3]) + 95))
    def save(self, p): assert self.im.size[1] <= 1.2 * W, self.im.size; self.im.save(p, optimize=True); print(os.path.basename(p), self.im.size)
KICK, TITLE = 'AMERICAN MEN AGED 25 TO 54, 1955 TO 2026', ['6.7 million men in their prime', "have no job and aren't looking"]
SRC = ['2026: January to November. Men in prison or in uniform are not counted.', 'Source: U.S. Current Population Survey (Census Bureau, OECD).']

def card():
    c = Card(KICK, TITLE, 'Share of all men this age who have no job', 3700); d = c.d
    X0, X1, Y1, Y0 = 330, 2070, c.y + 260, 2830; X = lambda q: X0 + (q - 1955) * (X1 - X0) / 71; Y = lambda p: Y0 - p * (Y0 - Y1) / 12.5
    for p in (0, 5, 10): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); c.t(X0 - 30, Y(p), f'{p}%', 78, MUTE, a='rm')
    for q in (1955, 1983, 2000, 2026): b = q != 2000; c.t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    d.rectangle([X(1983) - 2, Y(13.15), X(1983) + 1, Y0], fill=MUTE)
    for v, col in ((LOOK, BLUE), (OUT, ACC)):
        p = [(X(q), Y(v[q])) for q in sorted(v)]; d.line(p, fill=col, width=26 if col == ACC else 15, joint='curve')
        for x, y in p: g = 12 if col == ACC else 7; d.ellipse([x - g, y - g, x + g, y + g], fill=col)
        for q in (1955, 2026): x, y = X(q), Y(v[q]); d.ellipse([x - 27, y - 27, x + 27, y + 27], fill=col)
    for v, col, w in ((OUT, ACC, 'not looking'), (LOOK, BLUE, 'looking')):
        y = Y(v[2026]); c.t(X1 + 75, y - 8, f'{v[2026]:.1f}%', 190, col, 700, 'lm'); c.t(X1 + 80, y + 128, w, 100, col, 700, 'lm')
    c.t(X(1955) + 5, Y(OUT[1955]) + 62, f'{OUT[1955]:.1f}%', 92, ACC, 700, 'la')
    c.t(X(1983) - 38, Y(13.15), '1983', 92, wt=700, a='ra')
    for k, q in enumerate(('the last year', 'more were looking', 'than not')): c.t(X(1983) - 38, Y(13.15) + 118 + k * 100, q, 80, INK2, 600, 'ra')
    c.foot(3000, 'The unemployment rate leaves out every man on the red line.', SRC); c.save(f'{ROOT}/CARD.png')
    for w in (390, 430, 1000): c.im.resize((w, round(c.im.size[1] * w / W)), Image.LANCZOS).save(f'{ROOT}/preview{w}.png')

def spare(path):
    c = Card(KICK, TITLE, 'Of 39 men, how many have no job and aren\'t looking', 3700); d = c.d; y0 = c.y + 250
    for k, q in enumerate((1955, 2026)):
        n = round(39 * OUT[q] / 100); y = y0 + k * 930; c.t(L, y, str(q), 120, wt=700); c.t(R, y - 25, f'{n} of 39', 150, ACC, 700, 'ra'); g = (R - L) / 13
        for i in range(39):
            x, v = L + g * (i % 13) + g / 2, y + 290 + (i // 13) * 212; col = ACC if i < n else '#cfc9bb'
            d.ellipse([x - 34, v - 82, x + 34, v - 14], fill=col); d.rounded_rectangle([x - 56, v - 2, x + 56, v + 92], radius=46, fill=col)
    c.foot(y0 + 1920, f'{OUT[1955]:.1f}% in 1955, {OUT[2026]:.1f}% in 2026.', SRC); c.save(path)

card()
if len(sys.argv) == 2: spare(sys.argv[1])
