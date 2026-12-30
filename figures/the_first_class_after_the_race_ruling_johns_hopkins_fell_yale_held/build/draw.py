"""The card. Colours and type in one table at the top."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M = 3000, 135
def font(kind, size, w):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', kind + '.woff2'), size)
    ax = [a['name'].decode() if isinstance(a['name'], bytes) else a['name'] for a in f.get_variation_axes()]
    f.set_variation_by_axes([w if 'eight' in a else min(72, max(14, size / 3)) if 'newsreader' in kind else 14 if size < 60 else 32 for a in ax]); return f
_f = {}
def S(size, w=400): return _f.setdefault(('i', size, w), font('inter', size, w))
def N(size, w=650): return _f.setdefault(('n', size, w), font('newsreader', size, w))
class Card:
    def __init__(s, h, kicker):
        s.im = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.im); s.h = h; x = M
        for ch in kicker.upper():
            s.d.text((x, 118), ch, font=S(72, 600), fill=MUTED); x += S(72, 600).getlength(ch) + 7
        assert x < W - M; s.line(232)
    def line(s, y, a=M, b=W - M, c=LINE, w=4): s.d.line((a, y, b, y), fill=c, width=w)
    def t(s, x, y, txt, f, c=INK, a='la'):
        l = s.d.textbbox((x, y), txt, font=f, anchor=a); assert l[0] >= M - 12 and l[2] <= W - M + 12, (txt, l); s.d.text((x, y), txt, font=f, fill=c, anchor=a); return l[2]
    def head(s, lines, y=290, size=196):
        for l in lines: s.t(M - 6, y, l, N(size)); y += int(size * 1.06)
        return y + 18
    def foot(s, bold, src):
        y = s.h - 130 - 92 * sum(map(len, bold)) - 88 * len(src) - 30 * len(bold); s.line(y - 48)
        for block in bold:
            for l in block: s.t(M, y, l, S(72, 600), INK2); y += 92
            y += 30
        for l in src: s.t(M, y, l, S(70, 400), MUTED); y += 88

def lines(D):
    H = D['H']; L = D['later']; c = Card(3690, 'Black share of freshmen, 1980 to 2024')
    y = c.head(['The first class after the ruling:', 'Johns Hopkins fell. Yale held.'], size=192)
    c.t(M, y, 'Black students as a percent of all freshmen, fall of each year', S(84), INK2)
    X0, X1, Y0, Y1, TOP = M + 190, 2330, 2810, 960, 13.2
    px = lambda yr: X0 + (yr - 1980) / 44 * (X1 - X0); py = lambda v: Y0 - v / TOP * (Y0 - Y1)
    for v in (0, 5, 10): c.line(py(v), X0, X1); c.t(X0 - 30, py(v), f'{v}%', S(76), MUTED, 'rm')
    for yr in (1980, 1990, 2000, 2010): c.t(px(yr), Y0 + 34, str(yr), S(76), MUTED, 'ma')
    c.t(px(2024), Y0 + 34, '2024', S(76, 700), INK, 'ma')
    xr = px(2023.5)
    for a in range(int(Y1) + 20, Y0, 36): c.d.line((xr, a, xr, a + 18), fill=MUTED, width=5)
    for i, l in enumerate(('Supreme Court ends race', 'in admissions, June 2023')): c.t(xr - 30, Y1 + 6 + 96 * i, l, S(76, 600), INK2, 'ra')
    for u, col, nm in ((130794, INK, 'Yale'), (162928, ACC, 'Johns Hopkins')):
        p = [(yr, 100 * H[yr][u]['black'] / H[yr][u]['total']) for yr in sorted(H)]
        q = [(px(a), py(b)) for a, b in p]; c.d.line(q, fill=col, width=17, joint='curve')
        for a, b in q: c.d.ellipse((a - 13, b - 13, a + 13, b + 13), fill=col)
        a, b = q[-1]; c.d.ellipse((a - 34, b - 34, a + 34, b + 34), fill=col)
        tc = ACCT if col == ACC else INK
        c.t(a + 70, b, f'{p[-1][1]:.1f}%', N(190), tc, 'lm')
        c.t(a + 74, b - 165, nm if nm == 'Yale' else 'Hopkins', S(84, 700), tc, 'lm')
        c.t(a + 74, b + 140, f'was {p[-2][1]:.1f}%', S(80), INK2, 'lm')
    hi = D['hopkins_all_unknown_black']
    c.foot([['Yale later, by its own count:', f'{L[2025]["black"]}% in 2025, {L[2026]["black"]}% in 2026 (another {L[2026]["unknown"]}% unknown).'],
            [f'If every extra student of unknown race at Hopkins were black: {hi:.1f}%.']],
           ['Mixed-race students counted apart since 2010. No race counts for some early years.', 'Source: U.S. Department of Education, IPEDS Fall Enrollment. 2024 is provisional.'])
    return c.im
