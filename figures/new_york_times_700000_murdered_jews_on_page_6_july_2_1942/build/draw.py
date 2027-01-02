#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, check
from PIL import Image, ImageDraw, ImageFont, ImageOps
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 120, 2880
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 60, ('runs out', txt, b); return x + s.d.textlength(txt, font=f)
    def title(s, y, lines, red, z=300):
        while max(s.w(l, z, 650, 'n') for l in lines) > R - L: z -= 2
        for l in lines:
            x = L
            a, r, b = l.partition(red) if red and red in l else (l, '', '')
            for part, col in ((a, INK), (r, ACCT), (b, INK)):
                if part: x = s.t(x, y, part, z, col, 650, 'n')
            y += int(z * 1.04)
        return y + 50
    def para(s, x0, x1, y, text, size, mark=None, wt=500, k='n', col=INK):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); sp = s.w(' ', size, wt, k); x = x0; p = 0; line = []
        def flush():
            for j, (x, w, n, hot) in enumerate(line):
                if hot: s.d.rectangle([x - 8, y + size * .04, x + n + (sp + 1 if j + 1 < len(line) and line[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in line: s.d.text((x, y), w, font=font(k, size, wt), fill=col)
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.w(w, size, wt, k)
            if x + n > x1: flush(); line = []; x = x0; y += int(size * 1.24)
            line.append((x, w, n, hot)); x += n + sp
        flush(); return y + int(size * 1.24)
    def clip(s, name, x, y, width):
        i = Image.open(f'{ROOT}/sources/{name}').convert('L'); i = i.resize((width, round(i.height * width / i.width)), Image.LANCZOS); i = ImageOps.expand(ImageOps.expand(i, 36, 255), 5, 0x77); s.i.paste(i.convert('RGB'), (x, y)); return y + i.height, x + i.width
    def rule(s, y): s.d.rectangle([L, y, R, y + 4], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 34
        for l in lines: s.t(L, y, l, 72, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 50)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(70, ['The New York Times put', '700,000 murdered Jews', 'on page 6'], '700,000', 272)
    x = L + 560
    c.t(L, y + 12, 'Page 6', 136, ACCT, 700); c.t(L, y + 180, 'July 2, 1942', 84, INK2)
    y = c.para(x + 70, R, y, '"Children in orphanages, old persons in almshouses, the sick in hospitals and women were slain in the streets."', 126, 'slain in the streets."') + 40
    c.t(L, y + 8, 'Page 1', 136, INK, 700); c.t(L, y + 176, 'the same day', 84, INK2)
    y = c.para(x + 70, R, y + 4, "The governor of New York gives his tennis shoes to the scrap rubber drive.", 126, 'tennis shoes', 400, 'i') + 75
    c.rule(y); y += 50
    c.t(L, y, 'It printed this, too', 100, INK, 700); m = 1830; c.t(m, y, 'What came', 100, ACCT, 700); y += 160
    b, _ = c.clip('hitler_tamed_by_prison_1924.png', L, y, 1500); c.t(L, b + 18, 'Headline, December 21, 1924', 84, INK2)
    c.t(m, y - 30, '6 million', 220, ACCT, 700); c.t(m, y + 225, 'Jews murdered', 104, INK, 500); y = b + 175
    for q, sub, n, what in (('"made doubt impossible"', "A confession at a Stalin show trial, 1937", '681,692', 'people shot in two years'), ('"For Most, A Better Life"', 'Headline on Cambodia, April 13, 1975', '1.7 million', 'dead by 1979')):
        c.rule(y); y += 45; c.t(L, y + 10, q, 138, INK, 600, 'n'); c.t(L, y + 200, sub, 84, INK2)
        c.t(m, y - 15, n, 180, ACCT, 700); c.t(m, y + 200, what, 92, INK, 500); y += 345
    c.foot(y, ['The Times as quoted in papers named on our page; 1924 is a scan, enlarged.', 'Counts: U.S. Holocaust Memorial Museum; American Historical Review, 1993; Yale.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(70, ['The Times was wrong about Hitler', 'in 1922, 1923, 1924 and 1933'], None, 240); x = L + 560
    def row(y, year, sub): c.t(L, y, year, 150, ACCT, 700); c.t(L, y + 185, sub, 76, INK2)
    top = y
    row(y, '1922', 'November 21'); b, e = c.clip('new_popular_idol_1922.png', x, y + 10, 800)
    z = c.para(e + 60, R, y, 'His hatred of Jews "was not so genuine or violent as it sounded"', 124, '"was not so genuine or violent as it sounded"'); c.t(e + 60, z + 10, "The Times's sources", 84, INK2); y = b + 70
    for year, sub, txt, mark, who in (('1923', 'November 10', 'His failed revolt "definitely eliminates Hitler"', '"definitely eliminates Hitler"', "The Times's reporter, page 1"),
        ('1924', 'December 21', '"Hitler Tamed by Prison"', '"Hitler Tamed by Prison"', 'Headline'),
        ('1933', 'January 31', 'His cabinet leaves him "no scope for gratification of any dictatorial ambition"', '"no scope for gratification of any dictatorial ambition"', 'The day after he became chancellor')):
        c.rule(y); y += 45; row(y, year, sub); z = c.para(x, R, y, txt, 130, mark); c.t(x, z + 6, who, 84, INK2); y = max(z + 150, y + 320)
    c.d.rectangle([L, y, R, y + 8], fill=ACCT); y += 50
    row(y, '1942', 'July 2'); z = c.para(x, R, y, 'The murder of 700,000 Jews was on page 6 of the Times.', 130, None, 700, 'i', ACCT); y = z + 60
    c.foot(y, ['The Times as quoted in papers named on our page. 1922 is a scan, enlarged.', 'The 1922 article also called his propaganda violently anti-Semitic.'], 'CARD_2.png')
if __name__ == '__main__':
    assert 'tennis and donating his playing shoes' in words(9) and words(2) == 'definitely eliminates Hitler' and 'made doubt impossible' in words(6)
    card(); card2()
