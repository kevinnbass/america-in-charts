"""Draws CARD.png. Colours and type in one table at the top."""
import os
from PIL import Image, ImageDraw, ImageFont
from data import *
PAPER, INK, INK2, MUTED, LINE, PANEL, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#9a3e20', '#b9b3a5'
W, M = 3000, 135
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
def inter(s, w=400): f = ImageFont.truetype(os.path.join(F, 'inter.woff2'), s); f.set_variation_by_axes([32 if s > 60 else 14, w]); return f
def news(s, w=650): f = ImageFont.truetype(os.path.join(F, 'newsreader.woff2'), s); f.set_variation_by_axes([w, 72]); return f
class Card:
    def __init__(s, h, kicker, title, sub, size=212):
        s.h = h; s.im = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.im); x = M
        for ch in kicker.upper(): s.d.text((x, 108), ch, font=inter(72, 600), fill=MUTED); x += s.d.textlength(ch, font=inter(72, 600)) + 9
        s.rule(212); s.y = 292
        for l in title: s.fit(l, news(size)); s.d.text((M, s.y), l, font=news(size), fill=INK); s.y += int(size * 1.08)
        s.y += 34
        for l in sub: s.fit(l, inter(88)); s.d.text((M, s.y), l, font=inter(88), fill=INK2); s.y += 112
    def fit(s, t, f): assert s.d.textlength(t, font=f) <= W - 2 * M + 2, (t, s.d.textlength(t, font=f))
    def rule(s, y, c=LINE, w=4): s.d.line((M, y, W - M, y), fill=c, width=w)
    def t(s, x, y, t, f, c=INK, a='ls'): s.d.text((x, y), t, font=f, fill=c, anchor=a)
    def foot(s, bold, lines):
        out = ['']
        for w in ' '.join(lines).split():
            if s.d.textlength((out[-1] + ' ' + w).strip(), font=inter(72)) <= W - 2 * M: out[-1] = (out[-1] + ' ' + w).strip()
            else: out.append(w)
        lines = out
        y = s.h - 100 - 92 * len(lines) - (104 if bold else 0); s.rule(y - 50)
        if bold: s.fit(bold, inter(76, 600)); s.t(M, y + 62, bold, inter(76, 600), INK2); y += 104
        for l in lines: s.fit(l, inter(72)); s.t(M, y + 58, l, inter(72), MUTED); y += 92
    def path(s, p, c, w):
        # drawn three times as large on a layer of its own size, so that the line is smooth
        ax, ay = int(min(q[0] for q in p)) - w - 4, int(min(q[1] for q in p)) - w - 4
        bw, bh = int(max(q[0] for q in p)) + w + 4 - ax, int(max(q[1] for q in p)) + w + 4 - ay
        L = Image.new('L', (bw * 3, bh * 3), 0); d = ImageDraw.Draw(L); q = [((x - ax) * 3, (y - ay) * 3) for x, y in p]; r = w * 1.5
        d.line(q, fill=255, width=w * 3, joint='curve')
        for x, y in q: d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        s.im.paste(Image.new('RGB', (bw, bh), c), (ax, ay), L.resize((bw, bh), Image.LANCZOS))
    def dot(s, x, y, r, c): s.path([(x, y), (x, y)], c, 2 * r)
    def save(s, *f):
        assert s.h <= 1.25 * W
        for p in f: s.im.save(p, optimize=True)
def draw(D):
    c = Card(3740, 'Income per person, 1950 to 2018', ['Under socialism they fell', 'behind Southern Europe.', 'Then they dropped it.'], ['100 = the average of Spain, Portugal and Greece'], 220)
    x0, x1, top, bot = 440, 2042, c.y + 160, 3130
    X = lambda y: x0 + (y - 1950) / 68 * (x1 - x0); Y = lambda v: bot - (v - 25) / 155 * (bot - top)
    c.d.rectangle((X(1950), top - 110, X(1989), bot), fill=PANEL)
    c.t((X(1950) + X(1989)) / 2, top - 22, 'SOCIALISM', inter(84, 700), INK2, 'ms'); c.t((X(1989) + X(2018)) / 2, top - 22, 'AFTER', inter(84, 700), INK2, 'ms')
    for v in (50, 100, 150):
        if v != 100: c.d.line((x0, Y(v), x1, Y(v)), fill='#d8d2c4', width=4)
        c.t(x0 - 45, Y(v), str(v), inter(84, 700 if v == 100 else 400), INK if v == 100 else MUTED, 'rm')
    c.path([(x0, Y(100)), (x1, Y(100))], INK, 14)
    c.t(X(1991), Y(100) - 135, 'Spain, Portugal', inter(80, 700)); c.t(X(1991), Y(100) - 40, 'and Greece', inter(80, 700))
    wide = dict(SUN=11, CSK=11, HUN=11, POL=30)     # Poland is the thick line
    for k in ('SUN', 'CSK', 'HUN', 'POL'): c.path([(X(y), Y(D.rel(k, y))) for y in range(1950, 2019)], GREY if k == 'SUN' else ACC, wide[k])
    for k, dy in (('CSK', -45), ('POL', -5), ('HUN', 45), ('SUN', 0)):
        v = D.rel(k, 2018); g = k == 'SUN'; tc = MUTED if g else ACCT; y = Y(v) + dy
        c.dot(x1, Y(v), 32 if k == 'POL' else 20, GREY if g else ACC)
        c.t(x1 + 243, y, f'{v:.0f}', inter(100, 700), tc, 'rm'); c.t(x1 + 268, y, NAME[k], inter(76, 700 if k == 'POL' else 500), tc, 'lm')
    c.dot(x0, Y(D.rel('CSK', 1950)), 20, ACC); c.t(x0 + 45, Y(D.rel('CSK', 1950)) - 12, f"Czechoslovakia {D.rel('CSK', 1950):.0f}", inter(84, 700), ACCT)
    y = Y(D.rel('POL', 1950)); c.dot(x0, y, 32, ACC); c.t(x0 - 50, y - 18, 'Poland', inter(76, 700), ACCT, 'rs'); c.t(x0 - 50, y + 72, f"{D.rel('POL', 1950):.0f}", inter(92, 700), ACCT, 'rs')
    y = Y(D.rel('POL', 1989)); c.dot(X(1989), y, 32, ACC); c.t(X(1989) - 55, y + 146, f"Poland {D.rel('POL', 1989):.0f}", inter(92, 700), ACCT, 'rs')
    for y, a in ((1950, 'ls'), (1989, 'ms'), (2018, 'ms')): c.t(X(y), bot + 105, str(y), inter(84, 600), INK, a)
    c.foot('Spain was recovering from its civil war in 1950.', ['Socialist until about 1989, Soviet Union 1917 to 1991. Successor states added up.', 'Source: Maddison Project Database 2020, University of Groningen, 2011 prices.'])
    c.save(os.path.join(H, 'CARD.png'))
