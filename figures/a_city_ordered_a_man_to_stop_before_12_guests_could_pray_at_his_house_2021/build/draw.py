#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow). The passage is the city's own page, cut into pieces at its word gaps and set in shorter lines; only the yellow is added."""
import datetime, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, DAT, days
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, DEEP, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3c1e', '#ffe27a'
W, L, R = 3000, 135, 2865
PT, OX, OY = 14, 150, 570                      # pixels a point, and the cut's upper left corner on page 12 of the brief, in points
ROWS = [574.5, 588.5, 602.5, 616.5]            # the four printed lines, top, in points
# (printed line, from, to, marked), in points on the page; each inner list is one line on the card
SET = [[(0, 249.0, 420.6, 0)], [(0, 423.4, 455.6, 0), (1, 156.2, 298.9, 0)], [(1, 299.7, 338.2, 0), (1, 339.4, 455.6, 1)],
       [(2, 156.2, 192.6, 1), (2, 195.0, 296.0, 0)], [(2, 298.4, 397.2, 0), (2, 399.3, 455.6, 1)], [(3, 156.2, 339.2, 1)]]
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[2] <= R + 5, ('runs out', txt, b); return b[2]
    def title(s, lines):
        y, z = 75, 222
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.03)
        return y + 70
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 64, MUTE); y += 82
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def passage(c, y):
    src = Image.open(f'{ROOT}/sources/city_brief_page_12_the_commissioner.png').convert('RGB'); h = 14 * PT; step = h + 34; gap = 3 * PT
    end = y + len(SET) * step + 66
    c.d.rectangle([L + 50, y, R, end], fill='#ffffff', outline=LINE, width=4); c.d.rectangle([L, y, L + 16, end], fill=ACC); y += 50
    for row in SET:
        x = L + 95
        for j, (n, a, b, m) in enumerate(row):
            top = round((ROWS[n] - OY) * PT); p = src.crop((round((a - OX) * PT), top, round((b - OX) * PT), top + h))
            if m: p = ImageChops.multiply(p, Image.new('RGB', p.size, MARK))
            c.i.paste(p, (x, y)); x += p.width + gap; assert x - gap <= R - 20, ('runs out', row)
        y += step
    return end
def one():
    c = Card(); y = c.title(['A city told a man: get a permit', 'to pray at home'])
    c.t(L, y, "The city's own brief, on one of its planning commissioners:", 100, INK, 700); y += 150
    y = passage(c, y) + 95
    x = c.t(L, y, 'about 12', 330, DEEP, 650, 'n') + 90
    for k, l in enumerate(['people invited to pray,', 'more than 3 hours', 'of hearing about it']): c.t(x, y + 40 + k * 118, l, 96, INK, 700)
    c.foot(y + 455, ['The city took the invitation for a new synagogue. The commissioner added that a group', 'with a name and a prayer leader "may be qualitatively different".', "Passage: the city's brief, Supreme Court, No. 25-965, October 23, 2026, page 12; lines reset,", 'yellow added. Numbers: U.S. Court of Appeals, No. 24-3876, page 2; Joint Appendix, page 337.'], 'CARD.png')
def two():
    c = Card(); y = c.title(['Two days to stop his prayer,', 'more than a year to relent'])
    c.t(L, y, 'Days since he invited about 12 people to pray, drawn to scale', 88, INK2); y += 190
    X, top = L + 190, y; have = {r['date'] for r in DAT}
    Y = lambda n: top + n                      # one pixel a day
    last = days('2026-12-09'); c.d.rectangle([X - 7, Y(0), X + 7, Y(last)], fill=ACC)
    for yr in range(2022, 2027):
        n = days(f'{yr}-01-01'); c.d.rectangle([X - 40, Y(n) - 2, X, Y(n) + 2], fill=MUTE); c.t(X - 55, Y(n), str(yr), 58, MUTE, a='rm')
    rows = [('2021-01-19', 'He invites them', INK, 0), ('2021-01-21', "The city's letter: stop", DEEP, 225), ('2021-01-22', '$400 to ask for a permit', INK, 450), ('2021-03-04', 'The hearing', INK, 675), ('2022-02-18', 'Offered a paper: no permit needed', DEEP, 900), ('2026-12-09', 'The Supreme Court hears it', INK, last - 30)]
    for d, w, col, at in rows:
        assert d in have, d
        n = days(d); yy = top + at + 30
        c.d.line([(X, Y(n)), (X + 190, yy)], fill=col, width=6); c.d.ellipse([X - 20, Y(n) - 20, X + 20, Y(n) + 20], fill=col)
        c.t(X + 225, yy, f'Day {n:,}', 100, col, 700, a='lm'); z = 116
        while c.d.textlength(w, font=font('n', z, 650)) > R - (X + 775): z -= 2
        c.t(X + 775, yy, w, z, col, 650, 'n', 'lm')
    c.foot(top + last + 130, ['The paper of February 2022 was for small private prayer groups. The city says that they', 'never needed a permit. He sued in September 2022 and moved away in 2026.', "Sources: Supreme Court, No. 25-965, Joint Appendix, pages 13, 190 to 201 and 337;", "the city's brief, pages 2, 15, 17 and 24; transcript of December 9, 2026."], 'CARD_2.png')
one(); two()
