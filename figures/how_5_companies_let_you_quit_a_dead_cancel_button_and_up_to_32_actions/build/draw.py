#!/usr/bin/env python3
"""Draws CARD.png (one passage of the Equinox settlement) and CARD_2.png (the Uber One actions). Python 3 and Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Q, STEPS, PAGES
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#8d897f', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, lines, z):
        y = 80
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y + 45
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in src: s.t(L, y, l, 70, MUTE); y += 86
        s.i = s.i.crop((0, 0, W, y + 30))
    def passage(s, x, y, text, marked, size, right):
        words = text.split(' '); hot = set()
        for m in marked:
            q = m.split(' '); i = next(i for i in range(len(words)) if words[i:i + len(q)] == q); hot |= set(range(i, i + len(q)))
        f = font('n', size, 480); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(words):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        for row in rows:
            for j, (i, w, a, n) in enumerate(row):
                if i in hot: s.d.rectangle([a - 12, y + size * .06, a + n + (sp + 2 if j + 1 < len(row) and i + 1 in hot else 12), y + size * 1.12], fill=MARK)
            for i, w, a, n in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.3)
        return y
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.title(['Equinox had a', '"Cancel Membership" button.', "It didn't cancel."], 236)
    c.t(L, y, "What New York's Attorney General found about the gym chain's app", 84, INK2); y += 185
    b = c.t(L, y, str(PAGES), 330, ACCT, 700); c.t(b[2] + 50, b[1] + 8, 'pages to join', 120, INK, 650); c.t(b[2] + 50, b[1] + 140, 'on the website', 84, INK2); y = b[3] + 95
    c.t(L, y, 'And to quit in the app:', 120, INK, 650); y += 185
    top = y; y = c.passage(L + 75, y + 50, Q['e_app']['words'], ['was not actually allowed to cancel their membership.'], 132, R - 50); c.d.rectangle([L, top + 50, L + 16, y - 8], fill=ACC); y += 65
    c.foot(y, ['The chat in the app could cancel, behind the choice "Something Else". Up to March 2023.', 'New York members can quit online since July 2024. Settled without admitting the findings.', 'Source: New York Attorney General, Assurance 24-099, May 2025, pages 15, 16, 18.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.title(['FTC: 2 taps into Uber One,', 'up to 32 actions out'], 236)
    c.t(L, y, 'The FTC and 21 states say so in court. Uber disputes it.', 92, INK2); y += 200
    top = max(s[1] for s in STEPS); full = R - L - 330
    for (head, sub), (_, n, _), col in zip((('To join', 'check a box, press "Start saving"'), ('To quit', 'at least, more than 48 hours before the next payment'), ('To quit in the last 48 hours', 'as many as, then wait for an answer')), (STEPS[0], STEPS[1], STEPS[3]), (GREY, ACC, ACCT)):
        c.t(L, y, head, 112, INK, 650); c.t(L, y + 138, sub, 84, INK2); y += 265
        c.d.rectangle([L, y, L + full * n / top, y + 300], fill=col); c.t(L + full * n / top + 45, y + 150, str(n), 290, ACCT if col != GREY else INK, 700, 'lm'); y += 420
    c.foot(y - 10, ['Actions are taps, scrolls and typing. A shorter path through the Help page: at least 14.', 'Uber said in April 2025 that it now takes most people 20 seconds or less.', 'Source: FTC v. Uber, First Amended Complaint, December 2025, pages 4, 12, 13, 25, 36.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
