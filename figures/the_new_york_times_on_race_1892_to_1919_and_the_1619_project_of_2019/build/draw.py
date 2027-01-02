#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CASES
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#ffe27a'
W, L, R = 3000, 110, 2890
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 60 and b[3] <= 3750, ('runs out', txt, b)
        s.d.text((x, y), txt, font=f, fill=col); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l, _ in lines) > R - L: z -= 2
        for l, c in lines: s.t(L, y, l, z, c, 650, 'n'); y += int(z * 1.04)
        return y
    def quote(s, x, y, lines, size):
        f = font('n', size, 600)
        for l in lines:
            b = s.d.textlength(l, font=f); assert x + b <= W - 70, l
            s.d.rectangle([x - 16, y - size * .04, x + b + 16, y + size * 1.1], fill=MARK); s.d.text((x, y), l, font=f, fill=INK); y += int(size * 1.22)
        return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def same(lines, day):
    words = next(c[2] for c in CASES if c[0] == day); assert ' '.join(lines).strip('"') in words, lines; return lines
def card1():
    c = Card(); y = c.title(70, [('The New York Times had no business', INK), ('lecturing America about racism', ACCT)], 250) + 70
    for head, day, q, size, after in (
        ('The Times, August 2, 1894, editorial on Ida B. Wells', '1894-08-02', ['"a slanderous and nasty-minded', 'mulattress"'], 178, 'She was the journalist who exposed lynchings.'),
        ('The Times, September 11, 1906, on a man in the Bronx Zoo', '1906-09-11', ['"absurd to make moan over the', 'imagined humiliation"'], 178, 'Ota Benga was on show in the Monkey House.'),
        ('The Times, October 6, 1919, headline on Arkansas', '1919-10-06', ['"Planned Massacre', 'of Whites Today"'], 178, '200 or more Black people had been killed there.')):
        same(q, day); c.t(L, y, head, 96, INK2, 600); y += 150
        y = c.quote(L + 16, y, q, size) + 22; c.t(L, y, after, 104, ACCT, 650); y += 205
    y -= 25
    c.foot(y, ['Words of the New York Times. The headline passed on what Arkansas officials said.', 'A week later the Times also printed a denial. 1619 Project: published in August 2019.', 'Sources: ThinkProgress; a typed copy of the 1906 column; Stuyvesant Spectator; EJI.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(70, [('Three Black men were lynched.', INK), ('The Times called them ringleaders.', ACCT)], 250) + 60
    im = Image.open(os.path.join(ROOT, 'sources', 'new_york_times_march_10_1892_page_1.jpg')).convert('L')
    box = (164, 290, 468, 550); h = im.crop(box); k = 1500 / h.width; h = h.resize((1500, int(h.height * k)), Image.LANCZOS).convert('RGB')
    m = Image.new('RGB', h.size, MARK); from PIL import ImageChops
    a, b = int((384 - box[1]) * k), int((434 - box[1]) * k); band = ImageChops.multiply(h.crop((0, a, h.width, b)), m.crop((0, a, h.width, b))); h.paste(band, (0, a))
    c.i.paste(h, (L, y)); c.d.rectangle([L - 2, y - 2, L + h.width + 1, y + h.height + 1], outline=MUTE, width=3)
    x = L + 1500 + 80; z = y
    for l, s, col, wt, st in (('The New York Times,', 92, INK, 650, 112), ('March 10, 1892, page 1', 92, INK, 650, 190)): c.t(x, z, l, s, col, wt); z += st
    for l in ('"Ringleaders of a', 'party which', 'ambushed and', 'shot four deputy', 'sheriffs"'): z = c.quote(x + 16, z, [l], 136)
    y += h.height + 75
    for l in ('A mob had taken them out of a Memphis jail. None had been tried.', 'They ran a grocery that took business from a white grocer.', 'Their friend Ida B. Wells gave the rest of her life to exposing lynching.'): c.t(L, y, l, 84, INK, 500); y += 122
    y += 40
    c.foot(y, ['News report. It also spoke of "the terrible work of masked men".', 'Scan: the Lynching Sites Project of Memphis.', 'What had happened: Equal Justice Initiative.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
