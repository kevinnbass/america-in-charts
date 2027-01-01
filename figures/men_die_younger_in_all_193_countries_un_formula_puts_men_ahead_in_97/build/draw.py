#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WORDS, v, health, one
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#d9d3c5', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y + 50
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else -9; b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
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
        for l in src: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); us = one('United States'); y = c.title(75, ['Men die five years younger.', "The UN's equality score", 'calls it even.'])
    c.t(L, y, 'United States, 2023', 92, INK2, 600); c.t(R, y, "UN formula's health score", 92, INK2, 600, 'ra'); y += 150
    for who, s, col, tc in (('American women live', 'female', PALE, INK), ('American men live', 'male', ACC, '#ffffff')):
        le = v(us, 'life_expectancy', s); w = le / 82.5 * 1950; c.d.rectangle([L, y, L + w, y + 330], fill=col)
        c.t(L + 45, y + 165, who, 92, tc, 600, 'lm'); c.t(L + w - 45, y + 165, f'{le:.1f} years', 150, tc, 700, 'rm')
        c.t(R, y + 165, f'{health(us, s):.3f}', 250, ACCT, 700, 'rm'); y += 370
    y += 60; c.t(L, y, 'The reason, in the rules of the index:', 92, INK2, 600); y += 150; top = y
    w = WORDS['un_reason']; w = w[w.index('life expectancy at birth'):]
    y = c.marked(y, '"' + w + '"', 'the average five-year biological advantage that women have over men', 142, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); y += 50
    c.foot(y, ['Scores: our arithmetic with the formula and the ages in the report. Women are measured', 'on a scale of 22.5 to 87.5 years, men on one of 17.5 to 82.5. Bars start at zero.', 'Source: UNDP, Human Development Report 2025, technical note 3 and table 4.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Three official yardsticks,', 'and men are the blind spot in each'])
    def part(y, big, sub, text, mark):
        c.t(L, y, big, 108, INK, 700); y += 142
        for l in sub: c.t(L, y, l, 84, INK2); y += 106
        y += 18; top = y; y = c.marked(y, text, mark, 122, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 18], fill=ACC); return y + 85
    y = part(y, 'The UN, scoring equality (report of 2025)', ['Length of life is'], '"' + WORDS['un_reason'][WORDS['un_reason'].index('adjusted'):] + '"', 'biological advantage that women have over men')
    y = part(y, 'The F.B.I., counting rape (until 2013)', ['Only this was in the national count:'], '"' + WORDS['fbi_old_words'] + '"', 'of a female')
    g = ', '.join('"' + WORDS['school_groups_' + k] + '"' for k in 'ABCD') + ', homeless and foster children'
    y = part(y, 'The national school law, on who graduates', ['States must report the rate for these groups:'], g, '')
    y -= 45; c.t(L + 75, y, 'Not on the list: boys or girls.', 108, ACCT, 700); y += 200
    c.foot(y - 20, ['The F.B.I. has counted male victims since 2013. The school law splits tests by sex.',
                    'Sources: UN Development Programme, technical note 3; Bureau of Justice Statistics,', '2014; Congressional Research Service, R45410; 20 U.S.C. 6311(c)(2), (h)(1)(C).'], 'CARD_2.png')
card1(); card2()
