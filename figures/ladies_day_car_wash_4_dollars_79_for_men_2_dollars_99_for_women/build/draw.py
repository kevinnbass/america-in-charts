#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, SAID, PRICES, DOOR
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 70
    def pair(s, y, label, her, him):
        s.t(L, y, label, 96, INK, 650); y += 165; mid = 1500
        for x, who, price, c, cl in ((L, 'Women', her, INK, INK2), (mid + 90, 'Men', him, ACCT, ACCT)):
            s.t(x, y, who, 120, cl, 600); s.t(x - 12, y + 125, price, 470, c, 750)
        s.d.rectangle([mid, y + 15, mid + 4, y + 610], fill=LINE); return y + 700
    def said(s, y, text, mark, size):
        x0 = L + 75; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p + (w[0] in '"\'') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 65
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card():
    c = Card(); lo, p = PRICES; y = c.head('"Ladies\' Day" at car washes, Orange County, 1979', ['No skirt, no discount:', 'California car washes', 'charged men more'])
    y = c.pair(y, 'The widest price gap in the ruling', '$' + p['women_paid'], '$' + p['men_paid'])
    c.t(L, y, 'What a cashier told a man who asked for the ladies\' price', 96, INK, 650)
    y = c.said(y + 150, '"' + SAID['skirt'] + '"', "I don't see you wearing a skirt.", 190)
    c.foot(y, [f"The smallest gap was ${lo['women_paid']} against ${lo['men_paid']}. The cashier's words are the man's testimony;", "the ruling doesn't say what that car wash charged. In 1985 the court held that such", "discounts break California's civil rights law. Source: 40 Cal.3d 24, footnotes 2 and 15."], 'CARD.png')
def card_2():
    c = Card(); p = DOOR[0]; assert p['women_paid'] == '0'; y = c.head('"Ladies\' Night" at a California nightclub', ["Ladies' Night was for the", "nightclub, California's", 'highest court said'])
    y = c.pair(y, 'The price at the door', 'Free', '$' + p['men_paid'])
    c.t(L, y, 'The court on Ladies\' Night at the club, October 17, 1985', 96, INK, 650)
    y = c.said(y + 150, '"... ' + SAID['nightclub'] + '"', 'for the benefit of the nightclub.', 170)
    c.foot(y, ["The club's own people testified that it was the night with the greatest revenue.", 'The club had argued that women tend to have lower incomes than men.', 'Source: Supreme Court of California, 40 Cal.3d 24 (1985), p. 27, footnotes 18 and 19.'], 'CARD_2.png')
card(); card_2()
