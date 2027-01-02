#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, STEPS, THEN, NOW, empty, friend, name, pick, share
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
    def clock(s, x, y, r):
        """nine o'clock, drawn four times too large and made small, so that the edges are smooth"""
        k = 4; q = 2 * r * k; i = Image.new('RGB', (q, q), PAPER); d = ImageDraw.Draw(i); c = q / 2; d.ellipse([8, 8, q - 8, q - 8], outline=INK, width=18 * k)
        for h in range(12): a = math.radians(30 * h); o, n = c * .84, c * (.66 if h % 3 == 0 else .75); d.line([(c + o * math.sin(a), c - o * math.cos(a)), (c + n * math.sin(a), c - n * math.cos(a))], fill=MUTE, width=10 * k)
        d.line([(c, c), (c, c - c * .62)], fill=INK, width=14 * k); d.line([(c, c), (c - c * .46, c)], fill=ACCT, width=22 * k); d.ellipse([c - 18 * k, c - 18 * k, c + 18 * k, c + 18 * k], fill=INK)
        s.i.paste(i.resize((2 * r, 2 * r), Image.LANCZOS), (x - r, y - r))
def card1():
    c = Card(3750); y = c.head('American men aged 15 to 34', ['Saturday, 9 p.m.: half the friends,', 'twice the empty rooms'], ['Of 100 young men, how many were with', 'a friend at that minute, and how many were', 'awake at home with nobody in the room']); c.clock(2640, y - 190, 205)
    base, unit, b, gap = 2860, 41, 560, 60
    for p, mid in ((THEN, L + 660), (NOW, R - 660)):
        for f, x, col, lab in ((friend, mid - b - gap / 2, GREY, ('with', 'a friend')), (empty, mid + gap / 2, ACCT, ('home, nobody', 'in the room'))):
            v = round(share(pick(p), f)); c.d.rectangle([x, base - v * unit, x + b, base], fill=col); c.t(x + b / 2, base - v * unit - 30, str(v), 250, ACCT if f is empty else INK, 700, 'ms')
            for j, t in enumerate(lab): c.t(x + b / 2, base + 30 + 92 * j, t, 80, INK2, 600, 'ma')
        c.t(mid, base + 245, name(p), 110, INK, 700, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3270, ['The rest were with others, asleep, at work or elsewhere. "Friend" includes neighbors.', 'Young women: with a friend 18, then 10; empty room 12, then 20.', '2,375 and 885 men asked; 2020 left out. Our count.', 'Source: American Time Use Survey, Bureau of Labor Statistics.']); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('Americans aged 15 to 34, Saturday at 9 p.m.', ["Young men's empty rooms grew", 'before the pandemic, and after'], ['Share awake at home with nobody in the room'])
    x0, x1, y0, y1 = 300, 2370, 2900, 1180; X = lambda i: x0 + i * (x1 - x0) / (len(STEPS) - 1); Y = lambda p: y0 - p * (y0 - y1) / 40
    for p in (0, 10, 20, 30, 40): c.d.rectangle([x0, Y(p) - 2, x1, Y(p) + 1], fill=LINE); c.t(x0 - 30, Y(p), f'{p}%', 78, MUTE, 400, 'rm')
    for s, col, ink in (('women', GREY, INK2), ('men', ACCT, ACCT)):
        v = [share(pick(p, s), empty) for p in STEPS]; pts = [(X(i), Y(q)) for i, q in enumerate(v)]; c.d.line(pts, fill=col, width=24, joint='curve')
        for i, (x, y) in enumerate(pts): r = 36 if i in (0, 5, 7) else 20; c.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        c.t(X(7) + 60, pts[7][1], f'{v[7]:.0f}%', 170, ink, 700, 'lm'); c.t(X(7) + 65, pts[7][1] + 130, 'young ' + s, 70, ink, 600, 'lm')
        if s == 'men': c.t(X(0) - 20, pts[0][1] - 130, f'{v[0]:.0f}%', 130, ink, 700, 'ls'); c.t(X(5) - 20, pts[5][1] - 70, f'{v[5]:.0f}%', 130, ink, 700, 'rs')
        else: c.t(X(0) + 60, pts[0][1] + 90, f'{v[0]:.0f}%', 130, ink, 700, 'la')
    for i, p in enumerate(STEPS): c.t(X(i), y0 + 35, f"{p[0]}", 72, INK if i in (0, 5, 7) else MUTE, 600, 'ma'); c.t(X(i), y0 + 120, f"to {p[1]}", 72, INK if i in (0, 5, 7) else MUTE, 600, 'ma')
    c.foot(3160, ['2020 is left out: the survey stopped for weeks. The fewest asked in a step: 376 men,', '447 women. The newest numbers can be off by 4 to 5 points. Our count.', 'Source: American Time Use Survey, Bureau of Labor Statistics.']); c.save('CARD_2.png')
card1(); card2()
