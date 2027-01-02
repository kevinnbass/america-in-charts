#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, S, bars
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, BAND, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#ebe6da', '#8d877b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=230):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.04)
        return y + 50
    def marked(s, y, text, marks, size, x0=L + 75, x1=R):
        f, g = font('n', size, 480), font('n', size, 720); sp = s.d.textlength(' ', font=f); span = [(text.index(m), text.index(m) + len(m)) for m in marks]; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p < b for a, b in span); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y + size * .06, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.16], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK if hot else INK2)
            y += int(size * 1.3)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.title(85, ['Laws against the Communist Party', 'began before McCarthy', 'and outlived him'])
    c.t(L, y, 'From the year of each law to 2026, when it still stood in the code', 84, INK2); y += 170
    X = lambda v: L + (v - 1940) * (2500 - L) / 86; B = bars(); mc = [b for b in B if b[0] == 'Joe McCarthy'][0]; top = y
    label = {'Kansas: off the ballot': 'Kansas law bars the party from the ballot', 'Joe McCarthy': 'Joe McCarthy, from fame to death', 'Congress: Communist Control Act': 'Communist Control Act', 'Congress: Civil Rights Act': 'Civil Rights Act: no job protection for members', 'Louisiana: register': 'Louisiana wants fingerprints every January'}
    step, h = 375, 150; bottom = top + step * len(B) - 40
    c.d.rectangle([X(mc[1]), top - 20, X(mc[2]), bottom], fill=BAND)
    for n, a, b in B:
        m = n == 'Joe McCarthy'; col = GREY if m else ACC
        c.t(X(a) + (0 if a < 1950 else 0), y, label[n], 94, INK, 650)
        yy = y + 128; c.d.rectangle([X(a), yy, X(b), yy + h], fill=col)
        if m: c.t(X(b) + 35, yy + h / 2, f'{b - a} years', 130, INK2, 700, 'lm'); c.t(X(b) + 590, yy + h / 2, f'{a} to {b}', 84, MUTE, 400, 'lm')
        else: c.t(X(a) + 35, yy + h / 2, str(a), 100, PAPER, 700, 'lm'); c.t(X(b) + 30, yy + h / 2, str(b - a), 150, ACCT, 700, 'lm')
        if n.startswith('Kansas'): c.t(X(b) + 34, yy - 22, 'years', 84, ACCT, 600, 'ls')
        y += step
    y = bottom + 30
    for v in (1941, 1957, 1980, 2000, 2026): c.t(X(v), y, str(v), 80, MUTE, 400, 'ma' if v > 1941 else 'la')
    c.foot(y + 150, ['McCarthy: known since February 1950, died in 1957. In Louisiana a court must first', 'find that somebody is a Communist. Courts have struck down several laws like these.', 'Sources: Kansas and Louisiana codes, U.S. Code, Eisenhower Library, U.S. Senate.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(85, ["The Civil Rights Act doesn't protect", "a Communist Party member's job"])
    c.t(L, y, 'Civil Rights Act of 1964, Title VII, on jobs, section 703(f)', 92, INK, 650); y += 175; top = y
    w = S['civil_rights']['words'].replace('"', "'"); y = c.marked(y, '"... ' + w + ' ..."', ["shall not be deemed to include any action", 'member of the Communist Party of the United States'], 148)
    c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC); y += 55
    c.t(L, y, "So turning away a member doesn't count as job discrimination", 88, INK); c.t(L, y + 112, 'under this law. The words still stand in the U.S. Code.', 88, INK)
    c.foot(y + 285, ['Other laws may still protect the person. The same sentence names groups that a federal', 'board had ordered to register. Source: 42 U.S.C. 2000e-2(f).'], 'CARD_2.png')
card1(); card2()
