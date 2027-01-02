#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/quotations.tsv and sources/casey_page_134_passage.png (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 4600, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def quote(s, y, text, marks, size):
        """marks: list of phrases set bold on yellow"""
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x0 = L + 75; lines, x, p, top = [[]], x0, 0, y
        for w in text.split(' '):
            hot = next((i for i, (a, b) in enumerate(spans) if a <= p + (w[0] == '"') < b), None); p += len(w) + 1; n = s.d.textlength(w, font=f if hot is None else g)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot is not None: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f if hot is None else g, fill=INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 64, MUTE); y += 84
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ['"Demagogy" in January.', 'A national inquiry in June'], 250)
    c.t(L, y, 'The New York Times, Opinion, January 6, 2025', 96, INK, 650); y += 122
    c.t(L, y, "A columnist on Elon Musk's campaign on Britain's grooming gangs", 72, INK2); y += 130
    y = c.quote(y, '"' + words(2) + '"', ['"' + words(2) + '"'], 244) + 85
    c.t(L, y, 'The New York Times, June 14, 2025', 96, INK, 650); y += 122
    c.t(L, y, 'Five months later, under its own headline', 72, INK2); y += 130
    y = c.quote(y, '"' + words(4) + '"', ['has reversed his position', 'after criticism by Elon Musk.'], 164) + 60
    c.foot(y, ['The column calls the crimes real and takes no side on an inquiry. The government says that it', "followed Louise Casey's audit. Titles: \"Elon Musk's Dishonest Demagogy on Grooming Gangs\";", '"Britain Agrees to Open New Inquiry Into Child Sex Abuse". Source: The New York Times.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['265 allegations.', 'No officer lost their job'], 250)
    c.t(L, y, 'How police in Rotherham, England, handled child sexual abuse', 84, INK2); y += 105
    c.t(L, y, 'and exploitation, 1997 to 2013', 84, INK2); y += 165
    c.t(L, y, "Louise Casey's audit for the British government, June 2025, page 134", 74, INK, 650); y += 125
    p = Image.open(f'{ROOT}/sources/casey_page_134_passage.png').convert('RGB'); w = R - L - 30; k = w / p.width; p = p.resize((w, round(p.height * k)), Image.LANCZOS)
    u = k * 450 / 72; m = Image.new('RGB', p.size, '#ffffff'); md = ImageDraw.Draw(m)
    for a, b0, b, b1 in ((114.1, 394.3, 244.9, 407.7), (72.0, 409.2, 175.8, 422.6)): md.rectangle([(a - 66) * u - 8, (b0 - 377.5) * u, (b - 66) * u + 8, (b1 - 377.5) * u], fill=MARK)
    p = ImageChops.multiply(p, m); c.d.rectangle([L, y, R, y + p.height + 40], fill='#ffffff', outline=LINE, width=4); c.i.paste(p, (L + 15, y + 20)); y += p.height + 110
    c.t(L, y, 'What the police watchdog lists in 13 cases', 74, INK, 650); y += 125
    for n, l in (('7', 'the officer had retired: no further action'), ('3', 'words of advice'), ('2', 'a written warning'), ('1', 'dismissed by the panel: no case to answer')): c.t(L, y - 36, n, 150, ACC, 700, 'i'); c.t(L + 150, y, l, 96, INK); y += 150
    c.foot(y + 30, ['Yellow added. The watchdog upheld 43 of the 164 allegations that it decided on.', 'Sources: National Audit, page 134; Independent Office for Police Conduct, 2022.'], 'CARD_2.png')
card(); card2()
