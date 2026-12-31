#!/usr/bin/env python3
"""Draws the card from sources/ (needs Pillow).   python3 build/draw.py            writes CARD.png and its previews
                                                   python3 build/draw.py --spare F  writes the other form to F"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import count as C
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def page(kicker, title, sub, H=3600):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    def t(x, y, s, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = d.textbbox((x, y), s, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= H - 60, ('past the margin', s, b); d.text((x, y), s, font=f, fill=col, anchor=a); return b
    x = L
    for ch in kicker: d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += d.textlength(ch, font=font('i', 72, 600)) + 8
    assert x <= R; d.rectangle([L, 218, R, 221], fill=LINE); z = 220
    while max(d.textlength(s, font=font('n', z, 650)) for s in title) > R - L: z -= 2
    for k, s in enumerate(title): t(L, 280 + k * int(z * 1.07), s, z, wt=650, k='n')
    y = 280 + len(title) * int(z * 1.07) + 45; t(L, y, sub, 90, INK2); return im, d, t, y + 110
def foot(im, d, t, y, bold, lines, out):
    d.rectangle([L, y, R, y + 3], fill=LINE); t(L, y + 42, bold, 84, wt=600)
    for k, s in enumerate(lines): b = t(L, y + 155 + k * 92, s, 72, MUTE)
    im = im.crop((0, 0, W, int(b[3]) + 90)); assert im.size[1] <= 1.2 * W, im.size; im.save(out, optimize=True); print(out, im.size); return im
TITLE = ["Stack Overflow's questions fell", '47% before ChatGPT and 99% after']
def card(out):
    q = C.api(); k = sorted(q); im, d, t, y = page('WHERE PROGRAMMERS ASK FOR HELP, 2008 TO 2026', TITLE, 'Questions asked each month and still on the site')
    n = k.index(C.LAUNCH); p, a, z = q[C.PEAK], q[C.LAUNCH], q[C.LAST]; before, after = C.fall(p, a), C.fall(a, z); assert f'{before:.0f}% before' in TITLE[1] and f'{after:.0f}% after' in TITLE[1]
    X0, X1, Y1, Y0 = 400, 2820, y + 330, 2800; X = lambda i: X0 + i * (X1 - X0) / (len(k) - 1); Y = lambda v: Y0 - v * (Y0 - Y1) / 215000
    for v in (0, 50000, 100000, 150000, 200000): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); t(X0 - 30, Y(v), f'{v // 1000}k' if v else '0', 78, MUTE, a='rm')
    for yr in (2010, 2014, 2018, 2022, 2026): t(X(k.index(f'{yr}-01')), Y0 + 42, str(yr), 80, MUTE, a='ma')
    xl = X(n) + (X(n + 1) - X(n)) / 2                                 # the launch was on the last day of November 2022
    q0 = Y1 - 60
    while q0 < Y0: d.rectangle([xl - 3, q0, xl + 3, min(q0 + 34, Y0)], fill=INK2); q0 += 58
    for lo, hi, col in ((n, len(k) - 1, ACC), (0, n, BLUE)):
        pts = [(X(i), Y(q[k[i]])) for i in range(lo, hi + 1)]; d.line(pts, fill=col, width=18, joint='curve')
        for x, v in pts: d.ellipse([x - 8, v - 8, x + 8, v + 8], fill=col)
    ip = k.index(C.PEAK)
    for i, v, col in ((ip, p, BLUE), (n, a, INK), (len(k) - 1, z, ACC)): d.ellipse([X(i) - 27, Y(v) - 27, X(i) + 27, Y(v) + 27], fill=col)
    t(X(ip) - 60, Y(p) - 112, f'{p:,}', 104, BLUE, 700, 'rm'); t(X(ip) - 60, Y(p) - 16, 'March 2014, the peak', 74, BLUE, 600, 'rm')
    t(xl, Y1 - 262, 'ChatGPT comes out', 84, INK, 700, 'ma'); t(xl, Y1 - 164, 'November 30, 2022', 74, INK2, 600, 'ma')
    t(xl - 50, Y(82000) + 0, f'{a:,}', 104, INK, 700, 'rm'); t(xl - 50, Y(82000) + 98, 'November 2022', 74, INK2, 600, 'rm')
    m = (X(ip) + xl) / 2; t(m, Y(42000), f'{before:.0f}% gone', 150, BLUE, 700, 'mm')
    t(xl + 60, Y(170000), f'{after:.0f}%', 150, ACC, 700, 'lm'); t(xl + 60, Y(170000) + 125, 'of the rest', 88, ACC, 700, 'lm'); t(xl + 60, Y(170000) + 225, 'gone', 88, ACC, 700, 'lm')
    t(X1 + 45, Y(28000), f'{z:,}', 104, ACC, 700, 'rm'); t(X1 + 45, Y(28000) - 98, 'Oct. 2026', 74, ACC, 600, 'rm')
    return foot(im, d, t, 2965, f'Of {p - z:,} monthly questions lost, {p - a:,} went before ChatGPT.', ['Deleted questions are not counted. With them the fall from March 2017 to', 'November 2022 was 33%, not 46%. No month is missing.', 'Sources: Stack Exchange API (DataHub, November 28, 2026) and John Pospisil.'], out)
def spare(out):
    q = C.api(); b = C.busiest(q); v = [C.year(q, m) for m in (b, C.LAUNCH, C.LAST)]; f = C.fall(v[0], v[1]), C.fall(v[1], v[2])
    im, d, t, y = page('WHERE PROGRAMMERS ASK FOR HELP', ["Stack Overflow's questions fell", f'{f[0]:.0f}% before ChatGPT and {f[1]:.0f}% after'], 'Questions asked in twelve months and still on the site')
    y += 90; rows = [('The busiest twelve months, to May 2016', v[0], BLUE, ''), ('The twelve months before ChatGPT, to November 2022', v[1], BLUE, f'{f[0]:.0f}% gone'), ('The last twelve months, to October 2026', v[2], ACC, f'{f[1]:.0f}% of the rest gone')]; assert b == '2016-05'
    for s, n, col, g in rows:
        t(L, y, s, 88, INK2, 600); d.rectangle([L, y + 135, R, y + 335], fill=LINE); x = L + max(12, (R - L) * n / v[0]); d.rectangle([L, y + 135, x, y + 335], fill=col)
        if n > 1e6: t(L + 45, y + 235, f'{n:,}', 120, PAPER, 700, 'lm')
        else: t(x + 45, y + 235, f'{n:,}', 120, ACC, 700, 'lm')
        if g: t(R - 45, y + 235, g, 96, col, 700, 'rm')
        y += 500
    return foot(im, d, t, y + 10, 'ChatGPT came out on November 30, 2022.', ['Deleted questions are not counted.', 'Source: Stack Exchange API, counted November 28, 2026 (DataHub).'], out)
if __name__ == '__main__':
    if '--spare' in sys.argv: spare(sys.argv[sys.argv.index('--spare') + 1])
    else:
        im = card(os.path.join(ROOT, 'CARD.png'))
        for w in (390, 430, 1000): im.resize((w, round(w * im.size[1] / W)), Image.LANCZOS).save(os.path.join(ROOT, f'preview{w}.png'), optimize=True)
