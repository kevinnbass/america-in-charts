#!/usr/bin/env python3
"""Draws CARD.png from sources/ (Python 3 and Pillow)."""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N, TRUCK_WOMEN
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#8b98a6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def violin(h, col):
    """One violin, h pixels tall, seen from the front."""
    k = 4; H = h * k; w = int(H * .46); i = Image.new('RGBA', (w, H), (0, 0, 0, 0)); d = ImageDraw.Draw(i); cx = w / 2; top, bot = .40 * H, .985 * H
    half = [(0, .0), (.03, .22), (.10, .345), (.20, .385), (.29, .36), (.36, .275), (.42, .235), (.50, .235), (.56, .285), (.62, .40), (.72, .475), (.82, .475), (.91, .40), (.97, .26), (1, .0)]
    def cr(p0, p1, p2, p3, t): return .5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)
    pts = []
    for j in range(len(half) - 1):
        a, b, c, e = half[max(j - 1, 0)], half[j], half[j + 1], half[min(j + 2, len(half) - 1)]
        pts += [(cr(a[0], b[0], c[0], e[0], s / 12), max(0, cr(a[1], b[1], c[1], e[1], s / 12))) for s in range(12)]
    pts.append(half[-1]); y = lambda t: top + t * (bot - top)
    d.polygon([(cx + x * w, y(t)) for t, x in pts] + [(cx - x * w, y(t)) for t, x in reversed(pts)], fill=col)
    n = .036 * w * 2; d.rectangle([cx - n, .10 * H, cx + n, top + .02 * H], fill=col)
    d.ellipse([cx - .1 * w, .012 * H, cx + .1 * w, .012 * H + .2 * w], fill=col)
    for s, yy in ((-1, .10), (1, .125), (-1, .155), (1, .18)): d.rounded_rectangle(sorted([cx, cx + s * .2 * w])[:1] + [yy * H - .009 * H] + sorted([cx, cx + s * .2 * w])[1:] + [yy * H + .009 * H], .009 * H, fill=col)
    d.polygon([(cx - .035 * w, top - .01 * H), (cx + .035 * w, top - .01 * H), (cx + .05 * w, .68 * H), (cx - .05 * w, .68 * H)], fill=PAPER)
    d.polygon([(cx - .045 * w, .80 * H), (cx + .045 * w, .80 * H), (cx + .07 * w, .925 * H), (cx - .07 * w, .925 * H)], fill=PAPER)
    d.rectangle([cx - .115 * w, .735 * H, cx + .115 * w, .75 * H], fill=PAPER)
    for s in (-1, 1): d.line([(cx + s * (.19 * w + .03 * w * math.sin((t - .5) * 5)), (.67 + .115 * t) * H) for t in [q / 12 for q in range(13)]], fill=PAPER, width=int(.028 * w), joint='curve')
    return i.resize((w // k, h), Image.LANCZOS)
def truck(w, col):
    """One truck, w pixels wide, seen from the side."""
    k = 4; B = w * k; H = int(B * .56); i = Image.new('RGBA', (B, H), (0, 0, 0, 0)); d = ImageDraw.Draw(i)
    d.rounded_rectangle([0, .04 * H, .64 * B, .74 * H], .03 * B, fill=col)
    d.polygon([(.68 * B, .20 * H), (.86 * B, .20 * H), (.94 * B, .46 * H), (B, .50 * H), (B, .74 * H), (.68 * B, .74 * H)], fill=col); d.rectangle([.60 * B, .64 * H, .72 * B, .74 * H], fill=col)
    d.polygon([(.74 * B, .27 * H), (.835 * B, .27 * H), (.89 * B, .46 * H), (.74 * B, .46 * H)], fill=PAPER)
    for x in (.14, .31, .83):
        r = .085 * B; cy = .80 * H; d.ellipse([x * B - r * 1.25, cy - r * 1.25, x * B + r * 1.25, cy + r * 1.25], fill=PAPER); d.ellipse([x * B - r, cy - r, x * B + r, cy + r], fill=col); d.ellipse([x * B - r * .38, cy - r * .38, x * B + r * .38, cy + r * .38], fill=PAPER)
    return i.resize((w, H // k), Image.LANCZOS)
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4600), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 4600, ('runs out', txt, b); return b[2]
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 70
    def grid(s, y, pic, first, colA, colB, x0, x1, gap, cols=10, total=30):
        a, b = pic(colA), pic(colB); step = (x1 - x0 - a.width) / (cols - 1)
        for n in range(total): p = a if n < first else b; s.i.paste(p, (round(x0 + (n % cols) * step), y + (n // cols) * (a.height + gap)), p)
        return y + math.ceil(total / cols) * (a.height + gap) - gap
    def quote(s, y, pre, mark, post, size):
        x = L + 75; f, g = font('n', size, 500), font('n', size, 700)
        while x + s.d.textlength(pre + post, font=f) + s.d.textlength(mark, font=g) > R: size -= 2; f, g = font('n', size, 500), font('n', size, 700)
        s.d.rectangle([L, y + 8, L + 16, y + size * 1.2], fill=ACC)
        s.d.text((x, y), pre, font=f, fill=INK); x += s.d.textlength(pre, font=f); n = s.d.textlength(mark, font=g)
        s.d.rectangle([x - 8, y - size * .02, x + n + 8, y + size * 1.16], fill=MARK); s.d.text((x, y), mark, font=g, fill=INK); s.d.text((x + n, y), post, font=f, fill=INK); return y + int(size * 1.3)
    def foot(s, y, lines):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 28
        for l in lines: s.t(L, y, l, 64, MUTE); y += 82
        return y
    def save(s, y, name):
        i = s.i.crop((0, 0, W, y + 28)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); w, n = N['violinists_women'], N['violinists']
    y = c.title(75, ['Two women among 30 truck drivers', 'was a case for Congress'], 226) - 10
    x = c.t(L, y, f'{TRUCK_WOMEN} women', 120, ACC, 700); x = c.t(x + 60, y, f'{30 - TRUCK_WOMEN} men', 120, GREY, 700); c.t(x + 70, y + 32, 'of every 30 truck drivers, law of 2021', 84, INK2); y += 190
    y = c.grid(y, lambda col: truck(225, col), TRUCK_WOMEN, ACC, GREY, L, R, 42) + 70
    c.t(L, y, 'Congress in Public Law 117-58, November 15, 2021', 78, INK2); y += 120
    y = c.quote(y, '"... women are ', 'underrepresented', ' in the truck-driving workforce"', 104) + 15
    c.t(L, y, 'It ordered a Women of Trucking Advisory Board.', 84, INK, 650); y += 185
    x = c.t(L, y, f'{w} women', 120, ACC, 700); x = c.t(x + 60, y, f'{n - w} men', 120, GREY, 700); c.t(x + 70, y + 32, 'New York Philharmonic violinists, 2022', 84, INK2); y += 190
    y = c.grid(y, lambda col: violin(300, col), w, ACC, GREY, L + 40, R - 40, 30) + 70
    c.save(c.foot(y, ['Congress gives 6.6 percent women among truck drivers: 2 of 30, rounded.', 'Sources: Public Law 117-58, section 23007; The New York Times, November 22, 2022.']), 'CARD.png')
card()
