#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, DEF
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        return y
    def quote(s, y, text, mark, size):
        top = y; y = s.marked(y, '"' + text + '"', mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 34)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(75, ["For 80 years, the FBI's definition", 'of rape left men out'], 236)
    c.t(L, y, 'Rape, for more than 80 years, until the end of 2012', 100, INK, 650); y += 145
    y = c.quote(y, words('fbi_old'), 'of a female', 166) + 45
    c.t(L + 75, y, 'An attack on a man was counted as an aggravated assault', 84, INK2); y += 108
    c.t(L + 75, y, 'or a sex offense.', 84, INK2); y += 190
    c.t(L, y, 'Rape, since January 2013', 100, INK, 650); y += 145
    y = c.quote(y, words('fbi_new'), 'the victim.', 136) + 70
    c.foot(y, ['The definitions of the national count, word for word. A second, more detailed FBI', 'system already took male victims. Most rape victims are women.', 'Sources: FBI, Crime in the United States, 2012 and 2013.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Three official texts said a rape', 'victim had to be a female'], 236)
    rows = (("The FBI's national count", 'until the end of 2012, for more than 80 years', 0), ('American military law', 'from 1951 until October 23, 1992', 1), ('Georgia law', 'in the code of 2025, unchanged by the 2026 session', 2))
    for who, when, n in rows:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 45
        c.t(L, y, who, 112, INK, 650); y += 145; c.t(L, y, when, 84, INK2); y += 135
        text = words(DEF[n]['passage_key']); y = c.quote(y, text, ('of ' if n == 0 else 'with ' if n == 1 else '') + DEF[n]['words_on_the_victim'], 136) + 55
    c.foot(y, ['Attacks on men were and are crimes under other names, in Georgia aggravated sodomy.', 'Sources: FBI, Crime in the United States 2012; Uniform Code of Military Justice,', 'Article 120, 1950; Official Code of Georgia, section 16-6-1, 2025 Supplement.'], 'CARD_2.png')
card1(); card2()
