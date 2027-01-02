#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MAY, NOV, passage, number, days
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def top(s, kicker, lines, z):
        s.t(L, 95, kicker, 74, MUTE, 500); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 75
    def quote(s, y, text, marks, size):
        """The words of text in quotation marks, the parts in marks on color, a bar at the left."""
        text = '\u201c' + text + '\u201d'; spans = [(text.index(m), text.index(m) + len(m)) for m in marks]
        x0 = L + 75; top = y; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            a = p + (w[0] == '\u201c'); hot = any(i <= a < j for i, j in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for l in rows:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 45
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.top("THE ATTORNEY GENERAL'S NOTE ON THE CABINET, 1944", ['Washington kept Japanese', 'Americans from going home', 'until after the election'], 250)
    c.t(L, y, 'May 26, 1944', 132, INK, 700); y += 170
    c.t(L, y, 'On canceling the order and letting them go home:', 88, INK2); y += 140
    y = c.quote(y, passage("the Attorney General's note, second sentence"), ['without danger', 'before the election.'], 142) + 5
    n = str(days(MAY, NOV)); c.t(L, y, n, 340, ACCT, 800); w = c.d.textlength(n, font=font('i', 340, 800))
    c.t(L + w + 90, y + 88, 'days later', 180, ACCT, 700); y += 430
    c.t(L, y, 'November 10, 1944', 132, INK, 700); y += 175
    c.t(L, y, 'First Cabinet meeting after the election:', 104, INK2); y += 130
    c.t(L, y, "it's decided to lift the order.", 104, INK2); y += 175
    c.foot(y, ['The order was lifted on December 17, 1944. People cleared as loyal could move to other', 'States before that, but not go home. Source: Personal Justice Denied, report of a', 'commission set up by Congress, 1982, pages 2, 228, 232, 233 and 235. Days: own count.'], 'CARD.png')
def two():
    c = Card(); y = c.top('JULY 29, 1944: 64 DAYS AFTER THE CABINET MEETING OF MAY 26', ['61,002 people were in the', 'camps while Washington', 'waited for the election'], 250); top = number('people in the camps')
    for name, sub, v, col in (('In the camps other than Tule Lake', None, top, ACCT), ('On leave from the camps', 'Allowed to live elsewhere, but the West Coast stayed closed', number('people on indefinite leave'), '#bdb6a8'), ('In the camp at Tule Lake', 'Held apart as disloyal or for refusing an oath, with their children', number('people in the group held'), '#bdb6a8')):
        c.t(L, y, name, 104, INK, 700); y += 150; w = (R - L) * v / top; c.d.rectangle([L, y, L + w, y + 250], fill=col); s = f'{v:,}'; f = font('i', 190, 700)
        c.t(L + w - c.d.textlength(s, font=f) - 50 if col == ACCT else L + w + 50, y + 8, s, 190, PAPER if col == ACCT else INK, 700); y += 285
        if sub: c.t(L, y, sub, 80, INK2); y += 105
        y += 90
    c.foot(y, ['Counts as the Supreme Court gives them. Bars start at zero, on one scale.', 'Sources: Ex parte Endo, 323 U.S. 283, page 296, note 19 (December 18, 1944);', 'for the closed coast, Personal Justice Denied, 1982, page 2.'], 'CARD_2.png')
if __name__ == '__main__': one(); two()
