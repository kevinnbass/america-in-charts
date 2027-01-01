#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, DAYS, TWO, LETTERS, MISSING
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#d3cdc0'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 50
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def said(s, y, who, text, mark, size):
        for l in who: s.t(L, y, l, 88, INK, 650); y += 118
        y += 12; top = y; y = s.marked(y, text, mark, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 60
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: b = s.t(L, y, l, 70, MUTE); assert b[2] <= R, ('foot too wide', l, b); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('When the IRS refuses a refund claim', ['Win your IRS appeal too late,', 'and your refund is gone'])
    fav = words('favorable'); lose = fav[fav.index('you will lose'):]
    y = c.said(y, ['The IRS, on its Form 907'], '"' + words('form_appeal') + '"', 'does not extend', 140)
    y = c.said(y, ['The IRS, on missing the two years without', 'a lawsuit or a signed extension'], '"' + lose + '"', 'even if Appeals has already made a favorable decision', 140)
    b = c.t(L - 10, y + 250, str(DAYS), 340, ACCT, 700, 'ls'); x = b[2] + 60
    c.t(x, y + 105, 'days: the average IRS appeal,', 92, INK, 650, 'ls'); c.t(x, y + 235, 'almost half of your two years', 92, INK, 650, 'ls')
    y += 320; c.d.rectangle([L, y, R, y + 90], fill=GREY); c.d.rectangle([L, y, L + (R - L) * DAYS / TWO, y + 90], fill=ACCT)
    c.t(L, y + 115, 'average appeal', 76, INK2, 600); c.t(R, y + 115, f'two years: {TWO} days', 76, INK2, 600, 'ra'); y += 260
    c.foot(y, ['Average from IRS data, October 2024 to August 2025: all kinds of cases outside', 'court, not just refunds. The second passage is from the IRS page on one pandemic', 'business credit; the two-year law is the same for other refund claims.', 'Sources: IRS Form 907; IRS Letter 105-C page; Taxpayer Advocate, June 2026.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Random sample, October 2024 to July 2025', [f'{MISSING} of {LETTERS} refund denial letters', 'were missing a way out'])
    for l in ('Each square is one letter. In the dark ones, the right to', 'appeal, the right to sue or the form for more time was', 'missing, or several of them.'): c.t(L, y, l, 84, INK2); y += 108
    y += 60; n = 20; g = 22; z = (R - L - (n - 1) * g) / n
    for i in range(LETTERS):
        x, q = L + (i % n) * (z + g), y + (i // n) * (z + g); c.d.rectangle([x, q, x + z, q + z], fill=ACCT if i < MISSING else GREY)
    y += int(5 * (z + g)) + 70
    b = c.t(L - 8, y + 250, str(MISSING), 340, ACCT, 700, 'ls'); c.t(b[2] + 60, y + 105, 'letters with at least one', 92, INK, 650, 'ls'); c.t(b[2] + 60, y + 235, 'of the three missing', 92, INK, 650, 'ls'); y += 360
    c.foot(y, ['Counted by the Taxpayer Advocate, a watchdog inside the IRS, in an informal', 'review. The IRS says its letters already cover the two years, the appeal and the form.', 'Source: National Taxpayer Advocate, 2025 Annual Report to Congress, p. 13.'], 'CARD_2.png')
card1(); card2()
