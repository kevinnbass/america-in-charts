#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow). The pieces of the form are enlarged and marked, not set again; only the grey noise of the scan around the letters is made white."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, before, after
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#ffe45c'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
I = Image.new('RGB', (W, 3750), PAPER); D = ImageDraw.Draw(I)
def t(x, y, txt, size, col=INK, wt=400, a='la', k='i'):
    f = font(k, size, wt); D.text((x, y), txt, font=f, fill=col, anchor=a); b = D.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
def crop(y, name, box, mark, width):
    """box and mark in pixels of the saved piece"""
    i = Image.open(f'{ROOT}/sources/{name}').convert('RGB').crop(box); z = width / i.width; h = round(i.height * z)
    i = i.resize((width, h), Image.BICUBIC).point([min(255, round(v * 255 / 225)) for v in range(256)] * 3).filter(ImageFilter.UnsharpMask(z * .5, 60, 0))
    m = Image.new('RGB', i.size, 'white'); ImageDraw.Draw(m).rectangle([(mark[0] - box[0]) * z, (mark[1] - box[1]) * z, (mark[2] - box[0]) * z, (mark[3] - box[1]) * z], fill=YEL); i = ImageChops.multiply(i, m)
    x = (W - width) // 2; I.paste(i, (x, y)); D.rectangle([x - 4, y - 4, x + width + 3, y + h + 3], outline=PALE, width=4); return y + h
y = 75; z = 236; T = ("Injured school aides shouldn't pay", "for their pension fund's mistake")
while max(D.textlength(l, font=font('n', z, 650)) for l in T) > R - L: z -= 2
for l in T: t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
y += 60; t(L, y, 'Average pension, 183 New York City aides hurt at work', 96, INK, 650); y += 150
full = R - L
for v, col, ink, lab in ((before(), PALE, INK, 'a year before the cut'), (after(), ACCT, '#ffffff', 'a year after it')):
    w = full * v / before(); D.rectangle([L, y, L + w, y + 210], fill=col); b = t(L + 45, y + 105, f'${v:,}', 150, ink, 700, 'lm')
    if v == before(): t(b[2] + 50, y + 112, lab, 92, ink, 500, 'lm')
    else: t(L + w + 45, y + 112, lab, 92, ACCT, 600, 'lm')
    y += 240
y += 55; t(L, y, "The fund's appeal form, page 2: it filled in the reason", 96, INK, 650); y += 145
y = crop(y, 'form_rp55_page_2_question_1.png', (8, 53, 706, 101), (224, 76, 475, 95), R - L) + 90
k = (R - L) / 698
for a, b in ((224, 450), (475, 2550)): D.line([L + (a - 8) * k, y - 90 - 6 * k, b, y], fill=ACC, width=6)
t(2590, y + 84, 'enlarged', 62, MUTE, 400, 'lm'); y = crop(y, 'form_rp55_page_2_question_1.png', (206, 75, 493, 96), (224, 77, 475, 95), 2100) + 75
t(L, y, 'The same form, page 1', 96, INK, 650); y += 145
y = crop(y, 'form_rp55_page_1_first_point.png', (30, 61, 449, 81), (36, 63, 442, 79), R - L) + 65
D.rectangle([L, y, R, y + 3], fill=LINE); y += 32
for l in ("TRS is the fund. $22,882 is the teachers' union's count. The form is for the 1 percent of", 'each check that the fund also planned to take back. For aides who asked, the cut is', 'put off until February 28, 2027. The union has sued.', "Sources: the fund's form RP55; Chalkbeat and The City Reporter, December 2 and 22,", "2026; the NYC Organization of Public Service Retirees; a former trustee of the fund."): t(L, y, l, 68, MUTE); y += 86
I = I.crop((0, 0, W, y + 30)); assert I.height <= 1.25 * W, I.height; I.save(f'{ROOT}/CARD.png', optimize=True); print('CARD.png', I.size)
