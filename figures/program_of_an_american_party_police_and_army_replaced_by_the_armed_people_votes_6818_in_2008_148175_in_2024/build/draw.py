#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Q, votes
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=5000): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 45
    def quote(s, y, txt, marks, size):
        """the words of the page, set word for word; the passages in marks stand on yellow"""
        txt = '“' + txt + '”'; f = font('n', size, 450); on = [False] * len(txt)
        for m in marks: a = txt.index(m); on[a:a + len(m)] = [True] * len(m)
        x0, x1 = L + 75, R - 75; lines, a = [], 0
        while a < len(txt):
            b = len(txt)
            while s.d.textlength(txt[a:b], font=f) > x1 - x0: b = txt.rindex(' ', a, b)
            lines.append((a, b)); a = b + 1
        lh = int(size * 1.34); h = lh * len(lines) + 90; s.d.rectangle([L, y, R, y + h], fill='white', outline=LINE, width=4); q = y + 64
        for a, b in lines:
            i = a
            while i < b:
                j = i
                while j < b and on[j] == on[i]: j += 1
                if on[i]: s.d.rectangle([x0 + s.d.textlength(txt[a:i], font=f) - 6, q - 14, x0 + s.d.textlength(txt[a:j], font=f) + 6, q + lh - 30], fill=MARK)
                i = j
            s.d.text((x0, q), txt[a:b], font=f, fill=INK); q += lh
        return y + h
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def cut(key, a, b): q = Q[key]; i = q.index(a); return q[i:q.index(b, i) + len(b)]
def card1():
    c = Card(); y = c.head('Program of the Party for Socialism and Liberation', ['This American party wants', 'police and army replaced', 'by "the armed people"'])
    y = c.quote(y, cut('police_and_army', 'The standing', 'defense councils.'), ['standing army and police must be disbanded and replaced by the armed people'], 128) + 40
    y = c.quote(y, cut('revolution', 'Capitalism cannot', 'revolution.'), ['cannot be voted out of power', 'it will take a revolution'], 128) + 65
    c.t(L, y, 'Votes for its candidates for President', 104, INK, 700); y += 165
    v = votes(); top = max(v.values()); h = 620; base = y + 125 + h; w = 430; gap = (R - L - 5 * w) / 4
    for i, (yr, n) in enumerate(v.items()):
        x = L + i * (w + gap); t = base - h * n / top; last = yr == 2024; c.d.rectangle([x, t, x + w, base], fill=ACCT if last else ACC)
        c.t(x + w / 2, t - 24, f'{n:,}', 128, ACCT if last else INK, 700, 'ms'); c.t(x + w / 2, base + 32, str(yr), 92, INK2, 600, 'ma')
        if last: c.t(x + w / 2, t + 40, 'at least', 84, 'white', 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=MUTE)
    c.foot(base + 170, ["The program sets no day for it. In some states another party's line carried the candidate.", '2012: two candidates, added up. Votes 2008 to 2020: Federal Election Commission.', '2024: 21 states only, by the House Clerk and state certificates. Words: pslweb.org/program']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Program of the Party for Socialism and Liberation', ['In their program, free', 'speech has an exception:', 'bringing capitalism back'])
    c.t(L, y, 'On free speech', 104, ACCT, 700); y += 155
    y = c.quote(y, Q['speech'], ['only be abridged', 'to prevent the re-establishment of the capitalist system'], 114) + 65
    c.t(L, y, 'On banks, industry, agribusiness and mines', 104, ACCT, 700); y += 155
    y = c.quote(y, cut('property', 'This would be done', 'peoples of the world.'), ['without compensation to the capitalist owners'], 114) + 75
    c.foot(y, ['The program was adopted in February 2010 and last amended in 2022. It also promises', 'elected committees and a new Constitution. Source: pslweb.org/program, sections', '"A Revolutionary Socialist Government" and "Socialism and communism".']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
