#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, TEAMS, teams, words, men
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#fbe38a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(85, ['A law against sex discrimination', "cost seven men's teams"], 250)
    c.t(L, y, 'What the law itself says, since 1972', 100, INK, 650); y += 175
    full = words(11); cut = 'on account of an imbalance'; text = '"' + full[:full.index(cut) + len(cut)] + ' ..."'
    top = y; y = c.marked(y, text, 'preferential or disparate treatment to the members of one sex on account of an imbalance', 148, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 75
    c.t(L, y, 'What happened at James Madison University in 2006', 100, INK, 650); y += 175
    share = f"{men('James Madison University, students, fall 2006'):.0f}%"; n = len(teams('men', 'ended')); mid = 1560
    for x, big, l in ((L, share, 'of the students were men'), (mid, str(n), "men's teams were voted out")):
        c.t(x, y + 420, big, 560, ACCT, 700, a='ls'); c.t(x, y + 480, l, 98, INK, 600)
    y += 680
    c.foot(y, ["The sentence goes on and lets such numbers count as evidence. Courts upheld the cuts.", "Men were 49.3% of the athletes. Three women's teams ended, too.", 'Sources: 20 U.S.C. 1681(b); James Madison University, September 29, 2006.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(85, ['James Madison University ended', "seven of its 13 men's teams"], 236)
    for l in ('Varsity teams in 2006. Crossed out: ended on July 1, 2007,', 'to match teams to students, 39% men and 61% women'): c.t(L, y, l, 88, INK2); y += 112
    y += 70; half = 1560
    for x, side, head in ((L, 'men', 'Men'), (half, 'women', 'Women')):
        c.t(x, y, head, 120, INK, 700); c.t(x, y + 150, f"{len(teams(side))} teams, then {len(teams(side, 'kept'))}", 96, ACCT if side == 'men' else INK2, 650); z = y + 320
        for t in teams(side, 'ended') + teams(side, 'kept'):
            gone = t in teams(side, 'ended'); b = c.t(x, z, t, 98, ACCT if gone else INK, 650 if gone else 400)
            if gone: c.d.rectangle([x - 14, z + 62, b[2] + 14, z + 72], fill=ACCT)
            z += 131
    y += 320 + 131 * 15 + 45
    c.foot(y, ['144 athletes were on the ten teams. Football, which fills many places for men, was kept.', 'Source: James Madison University, September 29, 2006.'], 'CARD_2.png')
card1(); card2()
