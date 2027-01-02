#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, count
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#b9b3a6'
W, L, R = 3000, 135, 2865
T = count(); V = T['votes.tsv'][1:]; H = T['carriers.tsv'][1:]
PROXY = sum(r[4] not in ('the member', 'nobody') for r in V); OWN = sum(r[4] == 'the member' for r in V)
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)
def card1():
    c = Card(); y = c.title(75, ['Most of the House had somebody', 'else vote on $1.7 trillion'], 250) + 40
    c.t(L, y, 'Each square is one vote, December 23, 2022', 84, INK2); y += 150
    rows = 14; cols = [-(-n // rows) for n in (PROXY, OWN)]; gap = 150; step = (R - L - gap) / sum(cols); x0 = [L, L + cols[0] * step + gap]
    for x, n, head, col, txt in ((x0[0], PROXY, 'cast by somebody else', ACC, ACCT), (x0[1], OWN, 'cast in person', PALE, INK)):
        b = c.t(x, y + 200, str(n), 250, txt, 750, 'ls'); c.t(b[2] + 40, y + 200, head, 88, txt, 650, 'ls')
        for i in range(n):
            a, r = divmod(i, rows); X, Y = x + a * step, y + 260 + r * step
            c.d.rectangle([X, Y, X + step - 13, Y + step - 13], fill=col)
    y += 260 + int(rows * step) + 55; c.rule(y); y += 55
    c.t(L, y, 'A federal appeals court, November 2026:', 84, INK2); y += 120
    q = '"Proxy presence" does not count.'; f = font('n', 168, 700); n = c.d.textlength(q, font=f)
    c.d.rectangle([L - 10, y - 12, L + n + 14, y + 176], fill=MARK); c.d.text((L, y), q, font=f, fill=INK); y += 245
    top = [h for h in H if h[4] == '10']; assert len(top) == 6
    c.t(L, y, 'Six members each cast ten votes for colleagues.', 96, INK, 650); y += 165
    c.foot(y, ['The rule was made for Covid, and both parties used it. Four members did not vote.', 'The ruling stops one part of the law, for the State of Texas only.', 'Sources: Congressional Record, pages H10526 to H10529, and Clerk of the House, roll call 549,', 'matched name by name; Fifth Circuit, Texas v. Blanche, November 20, 2026, page 3.'], 'CARD.png')
NAMES = {'Beyer': 'Don Beyer', 'Correa': 'Lou Correa', 'Evans': 'Dwight Evans', 'Pallone': 'Frank Pallone', 'Pappas': 'Chris Pappas', 'Perlmutter': 'Ed Perlmutter', 'Blunt Rochester': 'Lisa Blunt Rochester', 'Nehls': 'Troy Nehls', 'Weber (TX)': 'Randy Weber', 'Fleischmann': 'Chuck Fleischmann'}
def card2():
    top = H[:10]; n = sum(int(h[4]) for h in top); assert n == 95 and int(H[10][4]) < int(top[-1][4])
    c = Card(); y = c.title(75, ['Ten members cast 95 votes for', "colleagues who weren't there"], 250) + 40
    c.t(L, y, 'Votes cast for others on the $1.7 trillion bill, December 23, 2022', 84, INK2); y += 165
    x = 1330; step = (R - x - 150) / 10
    for h in top:
        c.t(L, y + 78, NAMES[h[0]], 88, INK, 650, 'lm'); c.t(x - 50, y + 78, f'{h[1]}, {h[2]}', 76, MUTE, 400, 'rm')
        c.d.rectangle([x, y, x + int(h[4]) * step, y + 156], fill=ACC); c.t(x + int(h[4]) * step + 30, y + 78, h[4], 116, ACCT, 750, 'lm'); y += 196
    y += 30
    c.foot(y, ["Ten was the most the House's rule allowed. Fifty-nine members cast votes for 226 others:", '135 Democrats (D) and 91 Republicans (R). They had to vote as the absent member told them to.', 'Sources: Congressional Record, December 23, 2022, page H10529; Clerk of the House,', 'roll call 549; House Resolution 965, May 15, 2020.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
