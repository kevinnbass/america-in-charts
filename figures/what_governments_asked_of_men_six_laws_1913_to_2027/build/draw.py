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
        a = text.index(mark); b = a + len(mark); f, g = font('n', z, 500), font('n', z, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"(' and not mark.startswith(w[0])) < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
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
def card():
    c = Card(); y = c.title(80, ["Governments treat a man's body", 'as public property'], 232)
    c.t(L, y, "The world's treaty against forced labor, 1930, on who could still be forced:", 76, INK2, 500); y += 130
    top = y; y = c.marked(y, '"' + words(2) + '"', 'Only adult able-bodied males', 140, L + 75); c.d.rectangle([L, top + 15, L + 16, y - 25], fill=ACC); y += 45
    X = (L, 1210, 1930)
    for x, h in zip(X, ('What the state wanted', 'Where and when', "Who, in the law's words")): c.t(x, y, h, 70, INK2, 650)
    y += 105; c.rule(y, INK, 6); y += 34
    rows = [(('Six days of roadwork', 'a year, without pay'), ('Florida,', '1916'), ('"Every able-bodied', 'male person"'), 8), (('75 marks for', 'the fire brigade'), ('A German town,', '1982'), ('"All the male', 'residents", 18 to 50'), 14),
            (('His name on', 'the draft list'), ('United States,', 'since Dec. 2026'), ('"every male citizen",', 'few exceptions'), 22), (('Seven or nine months', 'of military service'), ('Austria,', 'from 2027'), ('all citizens', '"of the male sex"'), None)]
    for k, (a, b, w, n) in enumerate(rows):
        assert n is None or ' '.join(w).split('"')[1].rstrip(',') in words(n)
        for j, v in enumerate(a): c.t(X[0], y + j * 104, v, 88, INK, 600, x1=X[1] - 30)
        for j, v in enumerate(b): c.t(X[1], y + j * 104, v, 82, INK2, x1=X[2] - 30)
        for j, v in enumerate(w): c.t(X[2], y + 4 + j * 104, v, 96, INK, 650, 'n', x1=R + 5)
        y += 240; k < 3 and c.rule(y - 14)
    return c.save('CARD.png', c.foot(y + 6, ("The treaty's line was for a transition; a protocol of 2014 deletes it. In Florida $3 bought a man out. Europe's human rights court ruled against the fee in 1994. America has a list and no draft. Austria: men first found fit from 2027; our translation. Sweden calls women, too.", 'Sources: UN, U.S. Supreme Court, European human rights court, U.S. and Austrian laws.')))
def card2():
    c = Card(); y = c.title(80, ["Malaysia's law spares women the whip,", 'and its highest court backed that'], 200)
    c.t(L, y, "Who can't be whipped, by Malaysia's Criminal Procedure Code, section 289:", 76, INK2, 500); y += 130
    full = words(32); cut = full[:full.index(', except males')]; top = y
    for part in (cut[:cut.index('(a)')].strip(), *(cut[cut.index(a):(cut.index(b) if b else None)].strip() for a, b in (('(a)', '(b)'), ('(b)', '(c)'), ('(c)', None)))):
        q = ('"' if part.startswith('none') else '') + part + ('"' if part.startswith('(c)') else ''); y = c.marked(y, q, '(a) females;', 132, L + 75) if '(a)' in part else c.plain(y, q, 132)
    c.d.rectangle([L, top + 15, L + 16, y - 25], fill=ACC); y += 60
    c.t(L, y, "Malaysia's highest court, April 22, 2026:", 76, INK2, 500); y += 130
    top = y; y = c.marked(y, '"' + words(34) + '"', 'does not constitute an unfavourable bias against males', 132, L + 75); c.d.rectangle([L, top + 15, L + 16, y - 25], fill=ACC); y += 55
    return c.save('CARD_2.png', c.foot(y, ('The vote was two to one. Men over 50 can be whipped under four sections of the Penal Code. The most for an adult is 24 strokes. Religious courts are not part of this law.', 'Source: Federal Court of Malaysia, [2026] 4 MLRA 764, paragraphs 95, 102 and 192.')))
def plain_(s, y, text, z):
    f = font('n', z, 500); x0 = L + 75; line = ''
    for w in text.split(' '):
        if s.d.textlength((line + ' ' + w).strip(), font=f) > R - x0: s.d.text((x0, y), line, font=f, fill=INK); y += int(z * 1.27); line = w
        else: line = (line + ' ' + w).strip()
    s.d.text((x0, y), line, font=f, fill=INK); return y + int(z * 1.27)
Card.plain = plain_
if __name__ == '__main__': card(); card2()
