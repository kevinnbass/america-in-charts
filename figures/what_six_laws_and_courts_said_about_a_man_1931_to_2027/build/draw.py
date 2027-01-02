#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#d9d3c5', '#c96442', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(k, z, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if k == 'n' else 'inter') + '.woff2'), z); f.set_variation_by_axes([wt, 60] if k == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, z, col=INK, wt=400, k='i', x1=W - 60):
        f = font(k, z, wt); b = s.d.textbbox((x, y), txt, font=f); assert b[2] <= x1 and b[3] <= 3750, ('runs out', txt, b); s.d.text((x, y), txt, font=f, fill=col)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 60
    def marked(s, y, text, mark, z, x0, x1=R):
        S = [(text.index(m), text.index(m) + len(m)) for m in mark]; f, g = font('n', z, 500), font('n', z, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in S); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y + z * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + z * 1.14], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(z * 1.27)
        return y
    def rule(s, y, col=LINE, h=3): s.d.rectangle([L, y, R, y + h], fill=col)
    def foot(s, y, lines):
        s.rule(y); y += 34; f = font('i', 68)
        for part in lines:
            l = ''
            for w in part.split(' ') + [None]:
                if w is None or s.d.textlength((l + ' ' + w).strip(), font=f) > R - L: s.t(L, y, l, 68, MUTE); y += 86; l = w or ''
                else: l = (l + ' ' + w).strip()
        return y
    def save(s, n, y): i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def quoted(c, y, text, mark, z):
    top = y; y = c.marked(y, '"' + text + '"', mark, z, L + 75); c.d.rectangle([L, top + 15, L + 16, y - 25], fill=ACC); return y
def card():
    c = Card(); y = c.title(80, ['In Michigan, only a man', 'can be guilty of seduction'], 250)
    c.t(L, y, 'Michigan Penal Code, section 750.532, as shown on January 1, 2027:', 82, INK2, 500); y += 150
    full = words(1); cut = full[:full.index(', punishable')]
    y = quoted(c, y, cut, ('Any man', 'any unmarried woman'), 212) + 60
    c.rule(y, INK, 6); y += 40
    f = font('n', 420, 700); c.d.text((L, y + 25), '5 years', font=f, fill=ACC); x = L + int(c.d.textlength('5 years', font=f)) + 90
    for j, v in enumerate(('in prison is the most', 'that he can get.')): c.t(x, y + 155 + j * 122, v, 104, INK, 600)
    y += 510
    return c.save('CARD.png', c.foot(y, ('Or a fine of up to $2,500. The law took effect in 1931. A case must begin within a year. The yellow is ours.', 'Source: Michigan Legislature, MCL 750.532.')))
def card2():
    c = Card(); y = c.title(80, ['Russia has life in prison for men', 'and forbids it for women'], 220)
    c.t(L, y, "Article 57 of Russia's Criminal Code, in the European court's English:", 80, INK2, 500); y += 145
    y = quoted(c, y, words(29).replace('sixty- five', 'sixty-five'), ('may not be imposed on women',), 146) + 55
    c.rule(y, INK, 6); y += 40
    f = font('n', 420, 700); c.d.text((L, y + 25), '10 to 7', font=f, fill=ACC); x = L + int(c.d.textlength('10 to 7', font=f)) + 90
    for j, v in enumerate(("In 2017 Europe's human", 'rights court let it stand.')): c.t(x, y + 155 + j * 122, v, 104, INK, 600)
    y += 510
    return c.save('CARD_2.png', c.foot(y, ('The article still says so in the edition of December 28, 2026. The court pointed to the protection of women from abuse in prison and to motherhood. Russia named 1,802 people with life sentences as of November 1, 2011.', 'Source: Khamtokhu and Aksenchik v. Russia, January 24, 2017, paragraphs 16, 48, 82.')))
if __name__ == '__main__': card(); card2()
