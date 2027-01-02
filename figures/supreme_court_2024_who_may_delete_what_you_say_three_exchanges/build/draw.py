#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png round the passages cut out of the Court's transcript (Python 3 and Pillow).
The passages in sources/*.png are the printed page at 540 dots an inch; here only the yellow is added."""
import os
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, INK2, MUTE, LINE, ACC, YELLOW = '#faf9f5', '#141413', '#4a4843', '#6a665e', '#cfc9bb', '#c96442', (255, 226, 74)
W, L, R, Z = 3000, 110, 2890, 7.5
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def passage(name, marks):          # marks: (line of the cut, from this point on) in points of the page; every line is 24 points high
    g = Image.open(f'{ROOT}/sources/{name}.png').convert('L'); i = Image.merge('RGB', (g, g, g)); y = Image.new('RGB', i.size, 'white'); d = ImageDraw.Draw(y)
    for n, x, end in marks:
        x0 = round((x - 108) * Z); top = round(n * 24 * Z); x1 = round((end - 108) * Z) if end else x0 + ImageChops.invert(g.crop((x0, top, g.width, top + 180))).getbbox()[2]
        d.rectangle([x0 - 16, top + 32, x1 + 14, top + 156], fill=YELLOW)
    return ImageChops.multiply(i, y)
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i); s.y = 70
    def t(s, txt, size, col=INK, wt=400, k='i', step=1.28):
        f = font(k, size, wt); b = s.d.textbbox((L, s.y), txt, font=f); assert b[2] <= W - 50, ('runs out', txt, b); s.d.text((L, s.y), txt, font=f, fill=col); s.y += round(size * step)
    def title(s, lines):
        z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(l, z, INK, 650, 'n', 1.03)
        s.y += 60
    def band(s, parts):            # the printed page, full width
        top = s.y; h = sum(p.height for p in parts) + 50 * (len(parts) + 1); s.d.rectangle([0, top, W, top + h], fill='white'); s.y += 50
        for n, p in enumerate(parts):
            if n: s.d.line([L, s.y - 25, R, s.y - 25], fill=LINE, width=5)
            s.i.paste(p, ((W - p.width) // 2, s.y)); s.y += p.height + 50
        for y in (top, top + h): s.d.line([0, y, W, y], fill=ACC, width=8)
        s.y = top + h + 60
    def save(s, name):
        i = s.i.crop((0, 0, W, s.y + 50)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
c = Card(); c.title(['Delete your Gmail over', "your views? Platforms'", "lawyer wouldn't rule it out"])
c.t('Supreme Court transcript, page 70', 104, INK2, 600); c.y += 20
c.band([passage('transcript_page_70_lines_4_to_10', [(5, 322.9, None), (6, 154.4, 352.1)])])
c.t('Moody v. NetChoice, February 26, 2024', 118, INK, 700); c.y += 14
for l in ('Paul Clement spoke for two trade groups whose members', 'include Facebook and YouTube. He went on: it is "obviously', 'not something that has been the square focus of this', 'litigation". The Court left Gmail open on July 1, 2024.'): c.t(l, 98, INK2)
c.save('CARD.png')
c = Card(); c.title(['Can platforms delete emails', 'over politics? "Probably not', 'in application, but ..."'])
c.t('Supreme Court transcript, pages 75 and 76', 104, INK2, 600); c.y += 20
c.band([passage('transcript_page_75_line_25', []), passage('transcript_page_76_lines_1_to_9', [(3, 322.9, None)] + [(n, 154.4, None) for n in range(4, 9)])])
c.t('Moody v. NetChoice, February 26, 2024', 118, INK, 700); c.y += 14
for l in ('Paul Clement, for the trade groups, added that equal', 'protection law would then decide. The Biden administration\'s', 'lawyer on email: "No, we disagree with that" (page 130).'): c.t(l, 98, INK2)
c.save('CARD_2.png')
