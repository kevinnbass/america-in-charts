#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BEFORE, none, tsv
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, DOT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#a9a396', '#f9e27d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3750): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); rows = sorted(BEFORE, key=lambda r: r['approved']); n = len(rows); one = [i for i, r in enumerate(rows) if none(r)]; assert n == 70657 and len(one) == 1
    y = c.head('Federal aid to restaurants, May 7 to 26, 2021', ['Of the first 70,657 restaurant', 'grants, one went outside', 'the priority groups'], ['Every dot is a grant. First by law: restaurants owned by women,', 'veterans or the "socially and economically disadvantaged"']) + 45
    step = 8; cols = (R - L) // step
    for i in range(n):
        x, v = L + i % cols * step, y + i // cols * step; c.d.rectangle([x + 1, v, x + 4, v + 5], fill=DOT); c.d.rectangle([x, v + 1, x + 5, v + 4], fill=DOT)
    end = y + (n // cols + 1) * step; x, v = L + one[0] % cols * step + 3, y + one[0] // cols * step + 3
    c.d.ellipse([x - 78, v - 78, x + 78, v + 78], fill=PAPER); c.d.rectangle([x - 5, v, x + 5, end + 75], fill=ACCT); c.d.ellipse([x - 52, v - 52, x + 52, v + 52], fill=ACCT)
    f = font('i', 112, 700); t = 'This one: the husband who sued'; w = c.d.textlength(t, font=f); tx = min(max(L, x - w / 2), R - w); c.t(tx, end + 90, t, 112, ACCT, 700)
    c.foot(end + 265, ['He and his wife owned half each. Going first took 51 percent. His dot is drawn larger.', 'In the end, 28,612 grants went outside the groups, after the first 21 days were over.', 'Source: Small Business Administration, grant file; U.S. Court of Appeals, May 27, 2021.']); c.save('CARD.png')
def card2():
    q = [r['words'] for r in tsv('passages.tsv') if r['key'] == 'appeals_one_percent'][0].replace('\u2019', "'"); c = Card()
    y = c.head('Federal aid to restaurants, 2021', ['The wife owned 50 percent.', 'The law wanted 51.'], ['A husband and wife shared a bar and grill in Tennessee, half and half']) + 60
    for x, n, l, k in ((L, '50%', 'what she owned', INK), (1560, '51%', 'what put a restaurant first', ACCT)): c.t(x, y, n, 480, k, 700); c.t(x + 10, y + 530, l, 96, INK2, 600)
    y += 770; c.t(L, y, 'U.S. Court of Appeals, May 27, 2021, page 12', 96, INK, 650); y += 155; top = y
    y = c.marked(y, '"' + q + '"', q[q.index('It is far'):] + '"', 164, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC)
    c.foot(y + 50, ['Two judges against one, in an order while the appeal ran. It was no final verdict.', 'First by law for 21 days: women, veterans, the "socially and economically disadvantaged".', 'Source: Vitolo v. Guzman, Sixth Circuit, Nos. 21-5517 and 21-5528.']); c.save('CARD_2.png')
card1(); card2()
