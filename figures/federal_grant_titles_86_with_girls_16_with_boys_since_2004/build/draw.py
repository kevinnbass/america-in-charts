#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, girls, boys, viol, CO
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
def units(s, y, n, col, hot=0, per=22):
    step = (R - L + 14) / per; z = step - 14
    for k in range(n):
        x = L + (k % per) * step; yy = y + (k // per) * step
        s.d.rectangle([x, yy, x + z, yy + z], fill=ACC if k < hot else col)
    return int(y + ((n - 1) // per + 1) * step)
def card1():
    c = Card(); y = c.title(75, ['Since 2004, Washington named girls', 'in 86 grant notices and boys in 16'], 236)
    f = font('i', 250, 700)
    def head(y, n, txt):
        s = str(n); c.t(L, y - 40, s, 250, INK, 700); c.t(L + int(c.d.textlength(s, font=f)) + 45, y + 72, txt, 112, INK, 650); return y + 275
    y = units(c, head(y, len(girls), 'grant notices with girls in the title'), len(girls), '#b9b3a4') + 75
    y = units(c, head(y, len(boys), 'grant notices with boys in the title'), len(boys), '#b9b3a4', len(viol)) + 30
    c.t(L, y, f'{len(viol)} of the {len(boys)} want men and boys to help stop violence.', 100, ACCT, 700); y += 135
    c.t(L, y, 'None is about how boys do in school.', 100, INK, 650); y += 185
    c.foot(y, ['One square is one grant notice. Titles only: most of the 83,337 name neither,', 'and many of those help boys, too. 6 titles name both. 48 of the 86 are from offices', 'that work abroad, among them all 14 that name school or science.', 'Source: Grants.gov, March 2004 to August 6, 2026. Our count.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['The law said girls took fewer science', "courses. Washington's report said otherwise."], 200)
    c.t(L, y, 'The law, January 2002', 108, INK, 650); y += 155
    y = c.quote(y, words('law_courses'), 'do not take as many', 176) + 95
    c.t(L, y, "The government's report, March 2000", 108, INK, 650); y += 155
    y = c.quote(y, words('report_courses'), 'take similar', 176) + 90
    v = {r['course']: r for r in CO}; c.t(L, y, 'Took the course, class of 1998', 84, INK2, 650)
    c.t(1750, y, 'Girls', 84, INK, 650); c.t(2350, y, 'Boys', 84, INK, 650); y += 125
    for k in ('Biology', 'Chemistry', 'Physics'):
        g, b = float(v[k]['1998_girls']), float(v[k]['1998_boys']); c.t(L, y, k, 92, INK)
        for x, n, m in ((1750, g, b), (2350, b, g)): c.t(x, y, f'{n:.0f}%', 92, ACCT if n > m else INK2, 700 if n > m else 400)
        y += 125
    c.foot(y + 45, ['The sentence in the law was copied from the law of 1994. Boys scored higher in science.', 'Sources: No Child Left Behind Act, section 5611; National Center for Education', 'Statistics, "Trends in Educational Equity of Girls & Women", 2000, page 24.'], 'CARD_2.png')
card1(); card2()
