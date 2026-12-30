#!/usr/bin/env python3
"""python3 build/draw.py          draws CARD.png and the three previews (needs Pillow)
python3 build/draw.py --spare FILE   draws the second form"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
import count as C
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(C.ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size)
    f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, H): s.im = Image.new('RGB', (W, H), PAPER); s.d = ImageDraw.Draw(s.im); s.H = H
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= L - 8 and b[2] <= R + 4 and b[3] <= s.H - 40, ('past the margin', txt, b)
        s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def head(s, kicker, title):
        x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.d.rectangle([L, 218, R, 221], fill=LINE); z = 220
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        return 280 + len(title) * int(z * 1.07)
    def save(s, p, bottom):
        s.im = s.im.crop((0, 0, W, bottom)); assert s.im.size[1] <= 1.2 * W, s.im.size; s.im.save(p, optimize=True); print(os.path.basename(p), s.im.size)

def card():
    c = Card(3900); t, d = c.t, c.d; G = {y: C.gap(v) for y, v in C.life().items()}; w = [r for r in C.offices() if r['for'] == 'women' and r['ordered'] == 'yes']
    y = c.head('UNITED STATES, 1900 TO 2025', ['Men die 5 years younger. The law', "orders no men's health office."])
    X0, X1 = 250, 2130; X = lambda q: X0 + (q - 1900) * (X1 - X0) / 125
    t(L, y + 40, 'Years that women outlive men', 90, INK2, 600)
    A0, A1 = y + 1200, y + 330; Y = lambda v: A0 - v * (A0 - A1) / 8
    for v in (0, 4, 8): d.rectangle([X0, Y(v) - 2, X1, Y(v) + 1], fill=LINE); t(X0 - 35, Y(v), str(v), 78, MUTE, a='rm')
    p = [(X(q), Y(G[q])) for q in sorted(G)]; d.line(p, fill=ACC, width=18, joint='curve')
    for x, v in p: d.ellipse([x - 8, v - 8, x + 8, v + 8], fill=ACC)
    for q in (1900, 1979, 2025): d.ellipse([X(q) - 27, Y(G[q]) - 27, X(q) + 27, Y(G[q]) + 27], fill=ACC)
    t(X(1900) + 45, Y(1.25), '2.0', 86, ACC, 700, 'lm'); t(X(1979), Y(7.8) - 55, '7.8 in 1979', 86, ACC, 700, 'ms')
    t(X1 + 70, Y(5) - 48, '5 years', 122, ACC, 700, 'lm'); t(X1 + 70, Y(5) + 62, 'in 2025', 86, ACC, 600, 'lm')
    y2 = A0 + 95; t(L, y2, 'Health offices that federal law orders', 90, INK2, 600)
    B0, B1 = y2 + 830, y2 + 205; Z = lambda v: B0 - v * (B0 - B1) / 8
    for v in (4, 8): d.rectangle([X0, Z(v) - 2, X1, Z(v) + 1], fill=LINE)
    for v in (0, 4, 8): t(X0 - 35, Z(v), str(v), 78, MUTE, a='rm')
    n = 0; q = [(X(1900), Z(0) - 14)]
    for yr in sorted({int(r['date'][:4]) for r in w}):
        q.append((X(yr), Z(n) - (14 if n == 0 else 0))); n += sum(int(r['date'][:4]) == yr for r in w); q.append((X(yr), Z(n)))
    q.append((X1, Z(n))); d.line(q, fill=BLUE, width=20, joint='curve'); assert n == 8
    d.line([(X0, Z(0) + 8), (X1, Z(0) + 8)], fill=ACC, width=20)
    d.ellipse([X1 - 27, Z(8) - 27, X1 + 27, Z(8) + 27], fill=BLUE); d.ellipse([X1 - 27, Z(0) - 19, X1 + 27, Z(0) + 35], fill=ACC)
    t(X1 + 70, Z(8) + 4, '8 for women', 104, BLUE, 700, 'lm'); t(X1 + 70, Z(0) + 4, '0 for men', 104, ACC, 700, 'lm')
    t(X(1992) - 40, Z(1.5), 'The first, 1992', 80, BLUE, 600, 'rm'); t(X(2010) - 40, Z(5.6), 'Five more, 2010', 80, BLUE, 600, 'rm')
    for yr in (1900, 1950, 1979, 2010, 2025): t(X(yr), B0 + 55, str(yr), 80, INK if yr in (1979, 2025) else MUTE, 700 if yr in (1979, 2025) else 400, 'ma')
    f = B0 + 200; d.rectangle([L, f, R, f + 3], fill=LINE)
    t(L, f + 38, 'One law allows an office for American Indian men. It says "may."', 84, wt=600)
    b = t(L, f + 155, 'Sources: CDC life tables; U.S. Code as of Dec. 17, 2026.', 72, MUTE)
    c.save(C.ROOT + '/CARD.png', int(b[3]) + 80)
    for k in (390, 430, 1000): c.im.resize((k, round(c.im.size[1] * k / W)), Image.LANCZOS).save(f'{C.ROOT}/preview{k}.png', optimize=True)

def spare(p):
    c = Card(3900); t, d = c.t, c.d; O = C.offices(); w = sorted([r for r in O if r['for'] == 'women'], key=lambda r: r['date'])
    y = c.head('HEALTH OFFICES IN THE U.S. CODE, 2026', ['Federal law orders eight health', 'offices for women, none for men']) + 70
    N = {'Indian Health Service': 'American Indian women', 'National Institutes of Health': 'NIH', 'Department of Health and Human Services': 'Health Department', 'Centers for Disease Control and Prevention': 'CDC',
         'Agency for Healthcare Research and Quality': 'Health research agency', 'Health Resources and Services Administration': 'Clinics agency (HRSA)', 'Food and Drug Administration': 'FDA', 'Department of Veterans Affairs': 'Veterans Affairs'}
    M = 1780
    t(L, y, '8', 330, BLUE, 650, k='n'); t(L + 220, y + 185, 'for women', 104, BLUE, 700, 'lm'); t(M, y, '0', 330, ACC, 650, k='n'); t(M + 220, y + 185, 'for men', 104, ACC, 700, 'lm')
    y += 400
    for k, r in enumerate(w):
        d.rectangle([L, y, M - 130, y + 3], fill=LINE); t(L, y + 92, r['date'][:4], 84, BLUE, 700, 'lm'); t(L + 270, y + 92, N[r['agency']], 84, INK, 400, 'lm'); y += 184
        if k == 0: z = y - 184
    d.rectangle([M, z, R, z + 3], fill=LINE)
    for k, q in enumerate(['One law allows', 'an office for', 'American Indian', 'men.', '', 'For their women', 'it says "shall."', '', 'For the men', 'it says "may."']): t(M, z + 60 + k * 118, q, 92, INK if k < 8 else ACC, 700 if k in (6, 8, 9) else 400)
    d.rectangle([L, y + 20, R, y + 23], fill=LINE); t(L, y + 58, 'Men die 5 years younger than women.', 84, wt=600)
    b = t(L, y + 175, 'Sources: U.S. Code as of Dec. 17, 2026; CDC, 2025.', 72, MUTE); c.save(p, int(b[3]) + 80)
if __name__ == '__main__': spare(sys.argv[2]) if '--spare' in sys.argv else card()
