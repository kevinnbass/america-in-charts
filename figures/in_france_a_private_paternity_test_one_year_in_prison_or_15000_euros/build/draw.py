#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, PRISON_OR, ASKING
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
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
    def passage(s, y, text, mark, size, col=INK):
        """the words of the paper beside a bar, the marked ones on yellow"""
        x0 = L + 75; a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK if hot else col)
            y += int(size * 1.27)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 45
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.title(75, ["France made a paternity test", "a crime without a judge"], 236)
    c.t(L, y, 'French Penal Code, article 226-28', 96, INK, 650); y += 145
    y = c.passage(y, '"' + words('article') + '"', "d'un an d'emprisonnement ou de 15 000 euros d'amende.", 118)
    c.t(L, y, 'In English', 96, INK, 650); y += 145
    y = c.passage(y, '"Seeking to identify a person by DNA fingerprint outside the cases provided for in article 16-11 of the Civil Code is punished by one year in prison or a fine of 15,000 euros."', 'one year in prison or a fine of 15,000 euros.', 118, INK2)
    c.t(L, y, 'For a paternity test, that means a judge has to order it.', 92, INK, 500); y += 215
    f = font('n', 260, 700); n = f'€{ASKING:,}'; c.t(L, y - 30, n, 260, ACCT, 700, 'n'); x = L + c.d.textlength(n, font=f) + 60
    c.t(x, y + 32, 'is the fine for the father who', 100, INK, 500); c.t(x, y + 156, 'just orders one on his own', 100, INK, 500); y += 340
    c.foot(y, ['The penalties are the highest the law allows. They cover mothers, too.', 'Sources: Penal Code, articles 226-28 (as reprinted by Kohen Avocats) and 226-28-1;', "Service-Public, the French government's information site. Our translation."], 'CARD.png')
def card_2():
    c = Card(); y = c.title(75, ['Germany gave fathers the right', 'that France refused them'], 236)
    c.t(L, y, 'Germany: if the mother says no', 96, INK, 650); y += 145
    y = c.passage(y, '"On the application of a person entitled to clarification, the family court has to replace a consent that was not given"', 'the family court has to replace a consent', 118)
    c.t(L + 75, y - 30, 'Civil Code, section 1598a. Father, mother and child each have this right.', 76, INK2); y += 130
    c.t(L, y, 'France: if everybody says yes', 96, INK, 650); y += 145
    y = c.passage(y, '"... tests that would only answer a wish for convenience or personal curiosity, without regard for what the best interests of the child may be"', 'convenience or personal curiosity,', 118)
    c.t(L + 75, y - 30, 'What the Justice Ministry said in 2013 the rule prevents, when a senator', 76, INK2); c.t(L + 75, y + 65, 'asked if written consent from both sides could be enough. The answer was no.', 76, INK2); y += 215
    c.foot(y, ['Germany bans secret tests, too, and its court can pause a case to protect the child.', 'Sources: German Civil Code, section 1598a (2); French Senate, written question', 'no. 06644, answer of December 12, 2013. Our translations.'], 'CARD_2.png')
if __name__ == '__main__': card(); card_2()
