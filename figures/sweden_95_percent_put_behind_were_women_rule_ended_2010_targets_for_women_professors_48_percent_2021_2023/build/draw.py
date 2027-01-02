#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, AVG, NUM, english, target, hired, universities
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        top = y
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
    def big(s, y, num, lines):
        b = s.t(L - 10, y, num, 400, ACCT, 700); x = b[2] + 70; h = 112 * len(lines); yy = (b[1] + b[3]) / 2 - h / 2
        for l in lines: s.t(x, yy, l, 92, INK, 600); yy += 112
        return b[3]
def card1():
    c = Card(); y = c.title(75, ['Sweden loved gender balance until', 'men were the ones who needed it'], 236) + 60
    c.t(L, y, '2010: the college tie-break for the sex in short supply ends', 100, INK, 700); y += 95
    y = c.big(y, f"{NUM['percent_women_among_cases']}%", ['of those it put behind', 'in 2009 were women']) + 85
    c.t(L, y, 'The minister for universities, January 2010:', 84, INK2); y += 125
    q = '"' + english('minister_2010') + '"'; y = c.marked(y, q, 'not slam them in the face of young women', 132, L + 75) + 65
    f = font('i', 104, 700); m = 'Two years later'; n = c.d.textlength(m, font=f); x = (W - n) / 2; c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 190
    c.t(L, y, '2012: new targets for women as professors', 100, INK, 700); y += 95
    y = c.big(y, str(universities('2012-2015')), ['universities and colleges got one,', "from the same prime minister's government"]) + 100
    c.foot(y, ['Equal marks on both sides. A tie-break picks a person, a target asks a university.', '5,375 cases at 35 universities, counted by the law center that represented the women.', 'Sources: Ergo; Realtid (translated); Swedish Higher Education Authority, 2024.'], 'CARD.png')
def card2():
    c = Card(); c.t(L, 95, 'SWEDISH UNIVERSITIES, 1997 TO 2023', 72, MUTE, 600); c.d.rectangle([L, 205, R, 208], fill=LINE)
    y = c.title(255, ["Sweden's targets for women", 'professors went from 18% to 48%'], 236) + 30
    for l in ("The government's average target for the share of women", 'among newly hired professors, and the share actually hired'): c.t(L, y, l, 84, INK2); y += 108
    y += 20; x = L
    for col, l in ((ACC, 'Target'), (GREY, 'Hired')): c.d.rectangle([x, y + 12, x + 70, y + 82], fill=col); b = c.t(x + 95, y, l, 84, INK, 600); x = b[2] + 110
    y0, top = 2960, 1240; Y = lambda p: y0 - p * (y0 - top) / 50; ps = list(AVG); bw, gap = 194, 440; X = [150 + i * gap + (110 if i > 2 else 0) for i in range(6)]
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    for p, x in zip(ps, X):
        e = p in (ps[0], ps[-1])
        for v, xx, col, dark in ((target(p), x, ACCT if e else ACC, True), (hired(p), x + bw + 6, GREY, False)):
            c.d.rectangle([xx, Y(v), xx + bw, y0], fill=col); c.t(xx + bw / 2, Y(v) - 18, f'{v:.0f}%', 98 if e and dark else 80, (ACCT if e else INK) if dark else INK2, 700 if dark else 500, 'ms')
        c.t(x + bw + 3, y0 + 35, p[:5], 78, INK if e else INK2, 700 if e else 500, 'ma'); c.t(x + bw + 3, y0 + 125, p[5:], 78, INK if e else INK2, 700 if e else 500, 'ma')
    x = (X[2] + 2 * bw + 6 + X[3]) / 2; z = 1560
    while z < y0: c.d.rectangle([x - 4, z, x + 4, min(z + 32, y0)], fill=INK); z += 56
    for i, (l, w) in enumerate((('August 2010:', 700), ('the tie-break that mostly', 600), ('helped men is gone', 600))): c.t(x - 35, 1550 + 100 * i, l, 84, INK, w, 'ra')
    c.foot(3220, ['Universities with a fixed target: 16 in the first period, 29 in the last. None in 2009 to 2011.', 'Sources: Swedish Higher Education Authority, 2024, table 7;', 'Swedish National Agency for Higher Education, 2012.'], 'CARD_2.png')
card1(); card2()
