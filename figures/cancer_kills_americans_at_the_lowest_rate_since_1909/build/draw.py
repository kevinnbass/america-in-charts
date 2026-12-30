#!/usr/bin/env python3
"""Draws CARD.png and, with --spare FILE, the same finding as bars. Needs Pillow. Numbers come from count.py."""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from count import rate
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#a8a397'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f

def card(out, bars=False):
    r = rate(); H = 3560; im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 4 and b[3] <= H - 50, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in 'CANCER DEATHS IN THE UNITED STATES, 1900 TO 2024': d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    assert x < R; d.rectangle([L, 218, R, 221], fill=LINE)
    title = ['Cancer kills Americans at', 'the lowest rate since 1909']; z = 236
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 275 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 275 + 2 * int(z * 1.07) + 45; t(L, y, 'Deaths a year per 100,000 people, adjusted for age', 90, INK2)
    X0, X1, Y1, Y0 = 345, 2440, y + 420, 2850; X = lambda q: X0 + (q - 1900) * (X1 - X0) / 124; Y = lambda p: Y0 - p * (Y0 - Y1) / 216
    for p in (0, 50, 100, 200): d.rectangle([X0, Y(p) - 2, X1, Y(p) + 1], fill=LINE); t(X0 - 35, Y(p), str(p), 78, MUTE, a='rm')
    now = r[2024]
    if bars:
        for q in r: d.rectangle([X(q) - 6, Y(r[q]), X(q) + 6, Y0], fill=ACC if r[q] <= now else GREY)
    q = X(1909) if not bars else X0
    while q < X1: d.rectangle([q, Y(now) - 3, min(q + 34, X1), Y(now) + 3], fill=INK2); q += 58
    if not bars:
        for a, b, col in ((1900, 1990, GREY), (1990, 2024, ACC)):
            p = [(X(q), Y(r[q])) for q in range(a, b + 1)]; d.line(p, fill=col, width=24, joint='curve')
            for u, v in p: d.ellipse([u - 11, v - 11, u + 11, v + 11], fill=col)
        for q, col in ((1909, INK), (1990, INK), (2024, ACC)): d.ellipse([X(q) - 32, Y(r[q]) - 32, X(q) + 32, Y(r[q]) + 32], fill=col)
    big = lambda x, y, n, yr, col, a: (t(x, y, f'{r[n]:.0f}', 150, col, 700, a), t(x, y + (110 if a[1] == 's' else 158), yr, 88, col, 600, a))
    t(X(1990), Y(216) - 148, '216', 150, INK, 700, 'ms'); t(X(1990), Y(216) - 52, 'in 1990', 88, INK, 600, 'ms')
    t(X1 + 60, Y(now) - 22, '139', 150, ACC, 700, 'ls'); t(X1 + 60, Y(now) + 72, 'in 2024', 88, ACC, 600, 'ls')
    if bars: t(X0 - 6, Y(158) - 128, '138', 150, ACC, 700, 'ls'); t(X0 - 6, Y(158) - 34, 'in 1909', 88, ACC, 600, 'ls')
    else: t(X(1909) + 45, Y(now) + 150, '138', 150, INK, 700, 'ls'); t(X(1909) + 45, Y(now) + 246, 'in 1909', 88, INK, 600, 'ls')
    for q in (1900, 1930, 1960, 1990, 2024): b = q in (1990, 2024); t(X(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    d.rectangle([L, 3010, R, 3013], fill=LINE)
    t(L, 3050, 'Down 35% since the peak of 1990.', 84, wt=600)
    t(L, 3163, 'Before 1933 the records covered only part of the U.S.', 72, MUTE)
    b = t(L, 3258, 'Source: National Center for Health Statistics, data.cdc.gov.', 72, MUTE)
    im = im.crop((0, 0, W, int(b[3]) + 95)); assert im.size[1] <= 1.2 * W, im.size; im.save(out, optimize=True); print(out, im.size, 'title size', z); return im

if __name__ == '__main__':
    if '--spare' in sys.argv: card(sys.argv[-1], True)
    else:
        im = card(os.path.join(ROOT, 'CARD.png'))
        for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS).save(os.path.join(ROOT, f'preview{w}.png'))
