#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, S, TOP, NAMES, WORDS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#bdb7aa', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def marked(c, y, text, mark, size):
    f, g = font('n', size, 500), font('n', size, 700); sp = c.d.textlength(' ', font=f); a = text.index(mark); b = a + len(mark); x = L + 75; p = 0; lines = [[]]
    for w in text.split(' '):
        hot = a <= p < b; p += len(w) + 1; n = c.d.textlength(w, font=g if hot else f)
        if x + n > R: lines.append([]); x = L + 75
        lines[-1].append((x, w, n, hot)); x += n + sp
    for l in lines:
        for j, (x, w, n, hot) in enumerate(l):
            if hot: c.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
        for x, w, n, hot in l: c.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
        y += int(size * 1.28)
    return y
def card1():
    c = Card(); y = c.title(80, ['The law protects a prisoner', 'better than a schoolboy']) + 75
    c.t(L, y, 'Prisoners in Arkansas', 104, INK, 650); y += 125; c.t(L, y, 'whipping banned, 1968', 250, INK2, 700); y += 345
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 55
    c.t(L, y, 'Schoolboys in Arkansas', 104, INK, 650); y += 125; b = c.t(L, y, f"{S['AR'][0]:,} hit", 400, ACCT, 700); c.t(b[2] + 70, y + 130, 'at public schools,', 104, INK2); c.t(b[2] + 70, y + 255, 'school year 2017-18', 104, INK2); y += 540
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 55
    c.t(L, y, 'U.S. Supreme Court, 1977, on paddling at school', 96, INK, 650); y += 150; top = y
    y = marked(c, y, '"' + WORDS['need'] + '"', 'little need', 168); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC); y += 20
    c.t(L + 75, y, 'The Eighth Amendment bans cruel and unusual punishment.', 84, INK2); y += 165
    c.foot(y, ["Hit: paddled, spanked or otherwise struck as punishment, by the schools' own count.", 'Girls: 1,652. Fewer since: 19,851 pupils in the whole country in 2023-24.', 'Sources: Jackson v. Bishop, 404 F.2d 571; Ingraham v. Wright, 430 U.S. 651, page 670;', 'Education Department, Civil Rights Data Collection 2017-18.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(80, ["Mississippi's public schools hit", '15,623 boys in one school year']) + 30
    assert S['MS'][0] == 15623
    for l in ('Boys and girls hit as punishment at public schools, school year', '2017-18, the eight States with the most'): c.t(L, y, l, 84, INK2); y += 108
    y += 20; c.d.rectangle([L, y + 12, L + 60, y + 72], fill=ACCT); c.t(L + 85, y, 'boys', 84, ACCT, 700); c.d.rectangle([L + 400, y + 12, L + 460, y + 72], fill=PALE); c.t(L + 485, y, 'girls', 84, INK2, 600); y += 160
    x0 = 790; u = (2380 - x0) / S['MS'][0]; top = y
    for s in TOP[:8]:
        b, g = S[s][:2]; c.t(x0 - 40, y + 102, NAMES[s], 100, INK, 600, 'rm')
        c.d.rectangle([x0, y, x0 + b * u, y + 116], fill=ACCT); c.t(x0 + b * u + 28, y + 58, f'{b:,}', 104, ACCT, 700, 'lm')
        c.d.rectangle([x0, y + 122, x0 + g * u, y + 204], fill=PALE); c.t(x0 + g * u + 28, y + 163, f'{g:,}', 78, INK2, 500, 'lm'); y += 268
    c.d.rectangle([x0 - 5, top - 20, x0, y - 40], fill=GREY); y += 10
    c.foot(y, ["Kindergarten to 12th grade, by the schools' own count. Fewer since: 19,851 pupils", 'in the whole country in 2023-24. Source: Education Department, Civil Rights Data', 'Collection 2017-18, added up school by school.'], 'CARD_2.png')
card1(); card2()
