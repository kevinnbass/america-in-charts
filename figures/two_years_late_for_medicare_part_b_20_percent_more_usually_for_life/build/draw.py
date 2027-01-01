#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, AGES, PREMIUM, bill, payers, tsv
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#ffe36b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"(') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    q = [r['exact_words'] for r in tsv('quotations') if r['key'] == 'medicare']; c = Card()
    y = c.head('Medicare Part B, the part that pays your doctor', ['Two years late for Medicare Part B:', '20% more, usually for life']) + 20
    b = c.t(L - 15, y, '+20%', 560, ACCT, 700); x = b[2] + 110; m = (b[1] + b[3]) // 2
    c.t(x, m - 105, 'every month, in 2027:', 92, INK2, 500, 'ls'); c.t(x, m + 55, f'${bill(2):.2f}', 170, INK, 700, 'ls'); c.t(x, m + 190, f'instead of ${PREMIUM:.2f}', 92, INK2, 500, 'ls')
    y = b[3] + 130; c.t(L, y, "Medicare's own website, on late enrollment penalties:", 92, INK, 650); y += 155; top = y
    y = c.marked(y, '"' + q[0], 'not a one-time late fee.', 132, L + 75) + 40
    y = c.marked(y, q[1] + '"', "for most people, that's a lifetime penalty", 132, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC)
    c.foot(y + 70, ['Two full years late, standard premium. Generally no penalty with coverage from', 'a current job (yours or your spouse\'s), another Special Enrollment Period or', 'a Medicare Savings Program. Source: Medicare.gov, January 1, 2027.'], 'CARD.png')
def card2():
    c = Card(); c.head('United States, Medicare Part B, 2024', ['In 2024, about 16,000 people aged', '95-plus paid the late penalty'], ['People who paid the Part B late enrollment penalty, by age'])
    base, tall = 2850, 1780; g = (R - L) / 4; b = 440; top = 350000
    for i, a in enumerate(AGES):
        n = payers('5', a); mid = L + g * (i + .5); h = n / top * tall; last = i == 3
        c.d.rectangle([mid - b / 2, base - h, mid + b / 2, base], fill=ACCT if last else PALE); c.t(mid, base - h - 30, f'{n:,}', 130, ACCT if last else INK2, 700, 'ms')
        c.t(mid, base + 35, ('65 to 74', '75 to 84', '85 to 94', '95 and over')[i], 92, INK, 700 if last else 500, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=MUTE)
    c.foot(3060, ['CMS counts in person-years: half a year of paying counts as half a person.', 'Another 64,002 were under 65; their penalty ends at 65. Source: Centers for', 'Medicare & Medicaid Services, Medicare Premiums 2024, table 5.'], 'CARD_2.png')
card1(); card2()
