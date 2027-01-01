#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, counts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, BLUE, RED, YEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#2456a6', '#b8322a', '#ffe14d'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=3900): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def w(s, txt, size, wt=400, k='i'): return s.d.textlength(txt, font=font(k, size, wt))
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, title, sub):
        y, z = 90, 262
        while max(s.w(l, z, 650, 'n') for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        y += 42
        for l in sub:
            q = 84
            while s.w(l, q) > R - L: q -= 1
            s.t(L, y, l, q, INK2); y += 108
        return y
    def quote(s, y, txt, z, bar=True):
        """Sets a quotation word for word; what stands between * and * is marked in yellow."""
        x0 = L + 60; lines, cur, on = [], [], False
        for word in txt.split(' '):
            a = word.startswith('*'); e = word.endswith('*'); on = on or a; cur2 = cur + [(word.strip('*'), on)]
            if s.w(' '.join(q for q, _ in cur2), z, 500, 'n') > R - x0: lines.append(cur); cur = [(word.strip('*'), on)]
            else: cur = cur2
            if e: on = False
        lines.append(cur); top = y; step = int(z * 1.27)
        for l in lines:
            x = x0; sp = s.w(' ', z, 500, 'n')
            for i, (q, m) in enumerate(l):
                n = s.w(q, z, 500, 'n')
                if m: s.d.rectangle([x - 8, y - z * .06, x + n + (sp + 8 if i + 1 < len(l) and l[i + 1][1] else 8), y + z * 1.02], fill=YEL)
                x += n + sp
            x = x0
            for q, m in l: s.t(x, y, q, z, INK, 500, k='n'); x += s.w(q, z, 500, 'n') + sp
            y += step
        s.d.rectangle([L, top + 12, L + 16, y - 6], fill=INK); return y
    def bars(s, y, n, yes, no, h, z, lab):
        k = (R - L - 50) / (n['D'][0] + n['R'][1]); ax = L + round(n['D'][0] * k) + 13
        s.t(ax - 30, y, yes, 84, INK, 750, 'ra'); s.t(ax + 30, y, no, 84, INK, 750); top = y + 110; y += 30
        for p, name, col in (('D', 'Democrats', BLUE), ('R', 'Republicans', RED)):
            a, b = n[p][:2]; s.t(L, y, name, lab, col, 750); y += lab + 32
            s.d.rectangle([ax - 12 - a * k, y, ax - 12, y + h], fill=col); s.d.rectangle([ax + 12, y, ax + 12 + b * k, y + h], fill=col)
            if a * k > 420: s.t(ax - 50, y + h // 2, str(a), z, PAPER, 800, 'rm')
            else: s.t(ax - 12 - a * k - 40, y + h // 2, str(a), z, col, 800, 'rm')
            if b * k > 420: s.t(ax + 50, y + h // 2, str(b), z, PAPER, 800, 'lm')
            else: s.t(ax + 12 + b * k + 40, y + h // 2, str(b), z, col, 800, 'lm')
            y += h + 40
        s.d.rectangle([ax - 3, top, ax + 3, y - 20], fill=INK); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 66, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 36)); s.h = y + 36
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head(['On jailing Communists,', 'Democrats outdid', 'J. Edgar Hoover'], ['The House, August 17, 1954: make it a crime to knowingly', 'belong to the Communist Party?']) + 40
    y = c.bars(y, counts()['House'], 'Yes', 'No', 270, 220, 88) + 35
    c.t(L, y, 'Hoover, head of the FBI, under oath in 1947', 84, INK, 750); y += 108
    c.t(L, y, 'on laws to outlaw communism:', 84, INK, 750); y += 128
    y = c.quote(y, '"I wouldn\'t want to say that I am unalterably opposed to it, but *I have my grave doubts as to its wisdom."*', 124) + 40
    c.foot(y, ['In 1954 the House\'s Republican leader said that Hoover was against this crime.', 'It was dropped two days later. One independent voted yes; 124 members didn\'t vote.', 'Counted by party from the Congressional Record, August 17, 1954, page 14851.', 'Hoover: August 16 and 17, 1954, pages 14615 and 14850.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head(['A Democrat scolded his own', 'party for ignoring Hoover'], ['Senator Estes Kefauver of Tennessee, August 19, 1954']) + 70
    y = c.quote(y, '"... certain Democrats were *much more eager to take the biggest and most drastic step possible against the Communists,* without regard to what Mr. J. Edgar Hoover, the Department of Justice, and the President thought about it, than were the members of the Republican Party."', 124) + 70
    c.t(L, y, 'The Senate\'s vote on that step, two days before', 84, INK, 750); y += 150
    y = c.bars(y, counts()['Senate'], 'Yes', 'No', 210, 180, 80) + 30
    c.foot(y, ['The step: making it a crime to knowingly belong to the Communist Party. One', 'independent voted yes: 41 to 39 in all. 16 didn\'t vote; Kefauver said he would vote no.', 'Source: Congressional Record, August 17 and 19, 1954, pages 14726 and 15108.']); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
