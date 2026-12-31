#!/usr/bin/env python3
"""python3 build/draw.py : draws CARD.png and, with --spare FILE, the same finding as one falling line. Reads tables/ and sources/laws.tsv. Needs Pillow."""
import os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, LAST, laws, has, final
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442'
GREY = '#8d897f'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H): s.H = H; s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im)
    def t(s, x, y, w, size, col=INK, wt=400, a='la', k='i', clear=False):
        f = font(k, size, wt); b = s.d.textbbox((x, y), w, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= s.H - 50, ('past the margin', w, b)
        if clear: s.d.rectangle([b[0] - 14, b[1] - 8, b[2] + 14, b[3] + 8], fill=PAPER)
        s.d.text((x, y), w, font=f, fill=col, anchor=a); return b
    def head(s, kicker, title, sub):
        x = L; f = font('i', 72, 600)
        for ch in kicker: s.d.text((x, 105), ch, font=f, fill=MUTE); x += s.d.textlength(ch, font=f) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 224
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, y, sub, 90, INK2); return y + 110
    def foot(s, y, bold, small):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); s.t(L, y + 42, bold, 84, wt=600)
        for k, q in enumerate(small): b = s.t(L, y + 155 + k * 88, q, 72, MUTE)
        return int(b[3]) + 90
    def save(s, h, path): assert h <= s.H and h <= 1.2 * W, h; s.im.crop((0, 0, W, h)).save(path, optimize=True); print(os.path.basename(path), W, h)
TITLE = ['Twelve rich countries taxed wealth', 'in 1990. Nine have dropped the tax.']
SMALL = ['Counted: the 12 OECD members with this tax on people in 1990.', 'Colombia, a member today, has one, too. Iceland had it again 2010-2014.', 'The Dutch put a tax on assumed returns in its place.', 'Sources: OECD, 2018; Tax Foundation, August 2026; PwC, July 2026.']

def card(path):
    c = Card(3600); d = c.d; top = c.head("YEARLY TAX ON A PERSON'S NET WEALTH, 1990 TO 2026", TITLE, 'Each line is a country, as long as it had the tax')
    S = laws(); keep = ['Switzerland', 'Norway', 'Spain']; gone = sorted((x for x in S if x not in keep), key=lambda x: (-final(S[x]), x)); rows = keep + gone
    X0, X1 = 160, 2240; X = lambda y: X0 + (y - 1990) * (X1 - X0) / (LAST + .999 - 1990); y0, step = top + 265, 154; Y = lambda i: y0 + i * step
    base = Y(11) + 95
    for q in (1990, 2000, 2010, 2026):
        x = X(q) if q < LAST else X1; b = q in (1990, 2026); d.rectangle([x - 2, y0 - 85, x + 1, base], fill=LINE); c.t(x if q > 1990 else L, base + 28, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma' if q > 1990 else 'la')
    c.t(L, y0 - 200, '1990: 12 countries', 92, wt=700); c.t(R, y0 - 200, '2026: 3 left', 92, ACC, 700, 'ra')
    for i, n in enumerate(rows):
        k = n in keep; col = ACC if k else INK2; w = 17 if k else 11
        for a, b in S[n]:
            if a > 1990 and not k: continue                               # Iceland's short return is drawn below its label
            x, z = X(a), X1 if b is None else X(b); d.rectangle([x, Y(i) - w, z, Y(i) + w], fill=col)
        e = X1 if k else X(final(S[n])); r = 32 if k else 27; d.ellipse([e - r, Y(i) - r, e + r, Y(i) + r], fill=col)
        c.t(e + 58, Y(i), n if k else f'{n} {final(S[n])}', 90 if k else 86, col if k else INK, 700 if k else 600, 'lm', clear=not k)
    y = Y(rows.index('Iceland')) + 72; a, b = S['Iceland'][1]; d.rectangle([X(2010) - 4, y - 31, X(2010) + 4, y + 50], fill=PAPER); d.rectangle([X(a), y - 6, X(b), y + 6], fill=GREY)      # 2010 to 2014, touches nothing
    h = c.foot(base + 165, 'Spain cut its tax to zero in 2008 and brought it back in 2011.', SMALL); c.save(h, path)

def spare(path):
    c = Card(3600); d = c.d; top = c.head("YEARLY TAX ON A PERSON'S NET WEALTH, 1990 TO 2026", TITLE, 'How many of the twelve had the tax in each year')
    S = laws(); n = {y: sum(has(s, y) for s in S.values()) for y in range(1990, LAST + 1)}
    X0, X1, Y1, Y0 = 330, 2380, top + 230, 2790; X = lambda q: X0 + (q - 1990) * (X1 - X0) / 36; Y = lambda v: Y0 - v * (Y0 - Y1) / 12
    for v in (0, 4, 8, 12): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); c.t(X0 - 40, Y(v), str(v), 80, MUTE, a='rm')
    for q in (1990, 2000, 2010, 2026): b = q in (1990, 2026); c.t(X(q), Y0 + 44, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    p = [(X(1990), Y(12))]
    for y in range(1991, LAST + 1): p += [(X(y), Y(n[y - 1])), (X(y), Y(n[y]))]
    d.line(p, fill=ACC, width=20, joint='curve')
    for y in (1990, 2026): d.ellipse([X(y) - 32, Y(n[y]) - 32, X(y) + 32, Y(n[y]) + 32], fill=ACC)
    c.t(X(1990) + 20, Y(12) - 60, '12 countries', 100, ACC, 700, 'ls'); c.t(X1 + 60, Y(3), '3 left', 100, ACC, 700, 'lm')
    for y, v, s in ((1994, 11.5, 'Austria out, 1994'), (1997, 10, 'Denmark, Germany, 1997'), (2001, 8.5, 'Netherlands, 2001'), (2006, 6.5, 'Finland, Iceland, Luxembourg, 2006')): c.t(X(y) + 40, Y(v), s, 78, INK2, 600, 'lm')
    c.t(X(2006) - 34, Y(4.5), 'Sweden, 2007', 78, INK2, 600, 'rm')
    c.t(X(2018) + 20, Y(4) - 40, 'France, 2018', 78, INK2, 600, 'ls')
    h = c.foot(3000, 'Spain cut its tax to zero in 2008 and brought it back in 2011.', SMALL); c.save(h, path)

if __name__ == '__main__':
    card(f'{ROOT}/CARD.png')
    if '--spare' in sys.argv: spare(sys.argv[sys.argv.index('--spare') + 1])
