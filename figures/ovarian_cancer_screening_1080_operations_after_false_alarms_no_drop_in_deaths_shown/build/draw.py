#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, US, UK, early, whole
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#e9b9a5', '#bdb7aa'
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
def card1():
    c = Card(3750); c.head('U.S. trial of ovarian cancer screening', ['1,080 operations after false alarms,', 'no drop in ovarian cancer deaths'], ['Two groups of about 34,000 women each: one was offered yearly', 'blood tests and ultrasounds, the other got its usual care'])
    base, tall = 2700, 1480; g = (R - L) / 3; b = 600
    for i, (n, col, ink, sz, a, t) in enumerate(((US['deaths_u'], PALE, INK2, 190, 'Ovarian cancer deaths', 'without screening'), (US['deaths_s'], ACC, INK2, 190, 'Ovarian cancer deaths', 'with screening'), (US['operated'], ACCT, ACCT, 290, 'Surgery after', 'a false alarm'))):
        mid = L + g * (i + .5); h = n / 1080 * tall; c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=col); c.t(mid, base - h - (75 if n > 999 else 34), f'{n:,}', sz, ink, 700, 'ms')
        c.t(mid, base + 40, a, 74, INK, 600, 'ma'); c.t(mid, base + 136, t, 74, INK, 600 if i == 2 else 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(2990, [f'Deaths: median of {US["median"]} years; the gap between {US["deaths_u"]} and {US["deaths_s"]} can be chance. Surgery:', "women offered screening, without the cancer. Not about women with symptoms.", "Counted by the trial's researchers. Source: National Cancer Institute, April 9, 2025."]); c.save('CARD.png')
def card2():
    c = Card(3750); c.head('British trial of ovarian cancer screening', ['39% more early cancers found,', 'no proven drop in deaths'], ['Per 10,000 women, over a median of 16 years: no screening,', 'and a yearly blood test with ultrasound when needed'])
    base, tall = 2700, 1420; g = (R - L) / 2; b = 430; A, B = 'no_screening', 'blood_test_first'
    for i, (f, l) in enumerate(((early, 'Cancers found at an early stage'), (lambda q: UK[q]['deaths'], 'Deaths from the cancer'))):
        mid = L + g * (i + .5)
        for q, x, col, ink, w in ((A, mid - b - 14, PALE, INK2, 'No screening'), (B, mid + 14, ACCT, ACCT, 'Blood test')):
            n = 10000 * f(q) / UK[q]['women']; h = n / 65 * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 30, str(round(n)), 210, ink, 700, 'ms'); c.t(x + b / 2, base + 30, w, 74, INK if q == B else MUTE, 700 if q == B else 400, 'ma')
        c.t(mid, base + 165, l, 84, INK, 600, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    c.foot(3010, [f'Early: stage 1 or 2. The difference in deaths can be chance. {UK[B]["women"]:,} women with the', f'blood test, {UK[A]["women"]:,} without. With yearly ultrasound alone: {whole(early("ultrasound"), "ultrasound")} and {whole(UK["ultrasound"]["deaths"], "ultrasound")}.', "Counted by the trial's researchers. Source: The Lancet, May 12, 2021, tables 2 and 3."]); c.save('CARD_2.png')
card1(); card2()
