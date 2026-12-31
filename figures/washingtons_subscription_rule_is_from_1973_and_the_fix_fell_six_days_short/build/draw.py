#!/usr/bin/env python3
"""python3 build/draw.py : draws CARD.png and its two smaller copies from tables/1_dates.tsv, to scale (needs Pillow)."""
import os, sys
from datetime import date
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from count import dates, ROOT
from PIL import Image, ImageDraw, ImageFont
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#c4beb0'
def font(n, w, serif=False):
    f = ImageFont.truetype(f"{HERE}/fonts/{'newsreader' if serif else 'inter'}.woff2", n); f.set_variation_by_axes([w, 48] if serif else [24, w]); return f
d = dates(); a, z = d['rule_1973'], d['last_day']
X = lambda t: L + (R-L) * (t-a).days / (z-a).days
im = Image.new('RGB', (W, 3000), PAPER); g = ImageDraw.Draw(im)
def say(x, y, s, f, c=INK, anchor='ls'):
    l, _, r, _ = g.textbbox((x, y), s, font=f, anchor=anchor); assert l >= L-12 and r <= R+12, (s, l, r); g.text((x, y), s, font=f, fill=c, anchor=anchor)
f = font(134, 650, True)
say(L, 235, "Washington's subscription rule is from 1973.".replace("'", '\u2019'), f)
x = L
for s, c in (('The fix fell ', INK), ('six days short.', RUST)): say(x, 412, s, f, c); x += f.getlength(s)
say(L, 548, 'The federal rule for sellers who keep charging until you say no', font(80, 520), SEC)
t, b = 660, 1060
g.rectangle((L, t, R, b), fill=GRAY)
say(L+60, t+215, '53 years', font(210, 650, True)); say(L+64, t+330, 'The rule of 1973. Think book-of-the-month clubs.', font(82, 560))
yt = font(74, 560)
for y in (1973, 1980, 1990, 2000, 2010): say(L if y == 1973 else X(date(y, 1, 1)), b+95, str(y), yt, SEC, 'ls' if y == 1973 else 'ms')
x0, x1 = X(d['first_notice']), X(d['court'])
g.rectangle((x0, b+30, x1, b+430), fill=RUST)
say(x0-60, b+330, '5 years to write', font(210, 650, True), RUST, 'rs')
big = font(88, 600)
for i, s in enumerate(('It said: canceling has to be as easy as signing up.', 'A court threw it out six days before companies', 'had to make canceling easy.')): say(x1, b+590+i*118, s, big, INK, 'rs')
y = b+590+3*118+10; f = font(58, 500)
for s in ('To scale. Red: from the first notice, Oct. 2, 2019, to the ruling, July 8, 2025. Deadline: July 14, 2025.', "Today the rule covers no more than 25 sellers, by the agency's estimate.".replace("'", '\u2019'), 'A law of 2010 covers online sign-ups. Sources: Eighth Circuit; Federal Register.'):
    y += 80; say(L, y, s, f, SEC)
im = im.crop((0, 0, W, y+75)); im.save(f'{ROOT}/CARD.png'); print(im.size, 'red', round(x1-x0, 1), 'px')
for w in (390, 1000): im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(f'{ROOT}/CARD_{w}.png')
