#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BILLS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa'
W, L, R = 3000, 135, 2865
N = {k: len(b) for k, b in BILLS.items()}
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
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
def curve(*p):
    """cubic Bezier pieces: start, then (control, control, end) again and again"""
    out = [p[0]]; a = p[0]
    for i in range(1, len(p), 3):
        b, c, d = p[i:i + 3]
        for k in range(1, 25):
            t = k / 24; out.append(tuple((1 - t) ** 3 * a[j] + 3 * (1 - t) ** 2 * t * b[j] + 3 * (1 - t) * t * t * c[j] + t ** 3 * d[j] for j in (0, 1)))
        a = d
    return out
def mark(kind, w, h, col):
    """one bill: a shoe or a heart, each w wide and h tall"""
    z = 4; m = Image.new('L', (w * z, h * z), 0); d = ImageDraw.Draw(m); S = lambda P: [(x * w * z, y * h * z) for x, y in P]
    if kind == 'shoe':
        d.polygon(S(curve((.05, .10), (.14, .17), (.28, .17), (.38, .06), (.46, .22), (.56, .36), (.68, .42), (.84, .48), (.97, .54), (.97, .76)) + [(.04, .76)] + curve((.04, .76), (.01, .5), (.07, .3), (.05, .10))), fill=255)
        d.polygon(S([(.04, .81), (.975, .81), (.96, .91), (.42, .91), (.36, .87), (.33, .87), (.33, .98), (.04, .98)]), fill=255)
        for x, y in ((.445, .20), (.515, .29), (.585, .36)): d.line(S([(x, y), (x - .075, y + .11)]), fill=0, width=int(.022 * w * z))
    else:
        a, b = (1 - h / w * 1.02) / 2, (1 + h / w * 1.02) / 2; X = lambda x: a + (b - a) * x
        d.polygon(S([(X(x), y) for x, y in curve((.5, .97), (.2, .72), (0, .55), (0, .30), (0, .02), (.38, -.04), (.5, .24), (.62, -.04), (1, .02), (1, .30), (1, .55), (.8, .72), (.5, .97))]), fill=255)
    m = m.resize((w, h), Image.LANCZOS); return Image.new('RGB', (w, h), col), m
def pile(c, x, base, n, per, kind, col):
    w, h, gx, gy = 206, 124, 20, 32; im, m = mark(kind, w, h, col)
    for i in range(n): c.i.paste(im, (x + (i % per) * (w + gx), base - (i // per) * (h + gy) - h), m)
    return base - ((n - 1) // per) * (h + gy) - h
def card():
    c = Card(3750); c.head('Bills in Congress, 1993 to 2026', ["Bill titles in Congress:", "men's shoes 47, men's health 17"], ['House and Senate bills by title. One mark is one bill.', 'Shoes: the title says footwear or boots.'])
    base = 2700; x1, x2 = L, 1535
    for x, k, n, kind, col, colt, words in ((x1, "men's shoes", N["men's shoes"], 'shoe', GREY, INK, "men's shoes"), (x2, "men's health", N["men's health"], 'heart', ACC, ACCT, "men's health")):
        y = pile(c, x, base, n, 6, kind, col); x += 42 * (kind == 'heart'); c.t(x - 8, y - 165, str(n), 330, colt, 700, 'ls'); c.t(x, y - 50, words, 96, INK2, 600, 'ls')
    c.d.rectangle([L, base + 30, R, base + 34], fill=INK2)
    c.foot(2820, ["The shoe bills, all from 2005 to 2012, asked for cuts in the import tax.", "The health bills are from 2000 to 2026, one is the Men and Families Health Care Act.", f"Not in the 17: {N['prostate']} bills with prostate in the title, and resolutions.", 'Source: U.S. Government Publishing Office, titles to December 31, 2026.']); c.save('CARD.png')
def card_2():
    c = Card(3750); y = c.head('Bills in Congress, 1993 to 2026', ['For women, health beat shoes.', 'For men, shoes beat health.'], ['House and Senate bills by title. Shoes: the title says footwear or boots.']) + 90
    x0, full = 640, 1850; top = max(N[k] for k in ("women's health", "women's shoes", "men's health", "men's shoes"))
    for who, rows in (('Women', (("women's health", 'health'), ("women's shoes", 'shoes'))), ('Men', (("men's shoes", 'shoes'), ("men's health", 'health')))):
        c.t(L, y, who, 130, INK, 700); y += 190
        for k, word in rows:
            hl = word == 'health'; w = N[k] * full / top; c.d.rectangle([x0, y, x0 + w, y + 300], fill=ACC if hl else GREY)
            c.t(x0 - 45, y + 150, word, 120, INK, 600, 'rm'); c.t(x0 + w + 45, y + 150, str(N[k]), 210, ACCT if hl else INK, 700, 'lm'); y += 345
        y += 75
    c.foot(y + 10, ["Women's health includes bills on abortion and on naming a clinic.", 'The shoe bills, all from 2005 to 2012, asked for cuts in the import tax.', 'Source: U.S. Government Publishing Office, titles to December 31, 2026.']); c.save('CARD_2.png')
card(); card_2()
