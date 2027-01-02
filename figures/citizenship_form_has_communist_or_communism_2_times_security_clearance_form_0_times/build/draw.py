#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png (Python 3 and Pillow); the two counts come from count.py."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, count, pages
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', right=False):
        f = font(k, size, wt); x = x - s.d.textlength(txt, font=f) if right else x; s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def marked(s, y, text, mark, size, x0, x1):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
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
    def said(s, y, who, text, mark, size, x1=R):
        top = y
        if who: s.t(L + 75, y, who, 92, INK2); y += 130
        y = s.marked(y, text, mark, size, L + 75, x1); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 28
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in lines: s.t(L, y, l, 70, MUTE); y += 86
        return y
    def save(s, y, name): i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.title(75, ['The citizenship form asks', "about communism. The", "secrets form doesn't"], 236)
    def block(y, head, sub, k, text, mark):
        c.t(L, y, head, 112, INK, 700); y += 145; c.t(L, y, sub, 80, INK2); y += 135; top = y
        c.t(R, y - 60, str(count(k, 'communis')), 560, ACCT, 700, right=True); c.t(R, y + 560, 'times "Communist"', 72, INK2, right=True); c.t(R, y + 645, 'or "communism"', 72, INK2, right=True)
        y = c.said(y, None, text, mark, 128, 2130); return max(y, top + 760)
    y = block(y, 'To become an American', f"Form N-400, {len(pages('N-400'))} pages, question 5.a", 'N-400', '"Have you EVER: Been a member of, involved in, or in any way associated with any Communist or totalitarian party anywhere in the world?"', 'any Communist or totalitarian party')
    y = block(y + 50, "To see America's secrets", f"Standard Form 86, {len(pages('SF-86'))} pages, question 29.4", 'SF-86', '"Have you EVER been a member of an organization dedicated to the use of violence or force to overthrow the United States Government ...?"', 'violence or force to overthrow') + 10
    y = c.foot(y, ['Count of both words in the whole text of each form. N-400: edition of January 30, 2026.', 'SF 86: revised November 2016, the edition on the website of the Office of Personnel', 'Management on January 1, 2027. Question 29.4 is shortened. Sources: USCIS; OPM.'])
    c.save(y, 'CARD.png')
def two():
    c = Card(); y = c.title(75, ['By 1978 the secrets form had', 'lost its Communist question'], 236)
    c.t(L, y, 'A federal job application in the 1960s', 96, INK, 650); y += 140
    y = c.said(y, None, '"Are you now, or have you ever been a member of the Communist Party, U.S.A. ...?"', 'a member of the Communist Party, U.S.A.', 128) + 45
    c.t(L, y, 'U.S. Senate, February 9, 1978', 96, INK, 650); y += 135
    y = c.said(y, 'Senator Strom Thurmond, on asking about the Communist Party:', '"And is it accurate that the Civil Service Commission, a few months ago, ruled that such questions may not be asked even of applicants for sensitive positions?"', 'may not be asked even of applicants for sensitive positions?', 116)
    y = c.said(y + 10, 'Alan Campbell, head of the Civil Service Commission:', '"Yes, it is true that we were advised by counsel that in relationship to the protections in the Privacy Act, such questions were inappropriate."', 'Yes, it is true', 116) + 10
    y = c.foot(y, ['His colleague said that the questions on Standard Form 86 were unconstitutional', "as worded, in the opinion of the Commission's General Counsel. The Pentagon still asked", 'on its own form in 1992. Sources: Senate hearing, page 215; Soltar v. Postmaster, 1967.'])
    c.save(y, 'CARD_2.png')
one(); two()
