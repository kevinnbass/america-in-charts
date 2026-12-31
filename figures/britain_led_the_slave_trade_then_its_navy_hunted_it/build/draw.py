"""Draw CARD.png from tables/by_decade_1701_1866.csv. Run: python -I build/draw.py (needs Pillow with raqm/woff2)."""
import csv, os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = list(csv.DictReader(open(H + '/tables/by_decade_1701_1866.csv')))
W, HT, K = 3000, 3330, 2                       # drawn at double size, then halved for smooth lines
X0, X1, Y0, Y1, TOP = 370, 2850, 2760, 1080, 600000
RED, DARK, MID, PALE, INK, SOFT, GRID = '#B8301A', '#45443F', '#A39C8B', '#D0CABA', '#151512', '#6A675E', '#E0DCCF'
im = Image.new('RGB', (W * K, HT * K), '#FBFAF6'); g = ImageDraw.Draw(im)
def font(n, w, serif=False):
    f = ImageFont.truetype(f"{H}/build/fonts/{'newsreader' if serif else 'inter'}.woff2", n * K)
    f.set_variation_by_axes([w, 48] if serif else [24, w]); return f
def text(x, y, s, n, c, w=600, a='l', serif=False):
    f = font(n, w, serif); b = g.textbbox((x * K, y * K), s, font=f, anchor=a + 's')
    assert b[0] >= 100 * K and b[2] <= (W - 90) * K, (s, b[0] / K, b[2] / K)
    g.text((x * K, y * K), s, font=f, fill=c, anchor=a + 's')
X = lambda yr: X0 + (yr - 1701) / 166 * (X1 - X0)
Y = lambda v: Y0 - v / TOP * (Y0 - Y1)
MIDS = [(int(r['from']) + int(r['to']) + 1) / 2 for r in R]
def dot(x, y, r, c): g.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=c)
def series(col, c, w, r=0):
    p = [(X(m), Y(int(q[col]))) for m, q in zip(MIDS, R)]
    g.line([(a * K, b * K) for a, b in p], fill=c, width=w * K, joint='curve')
    for a, b in p: dot(a, b, r or w / 2, c)
v = lambda col, i: int(R[i][col]); n = lambda k: f'{k:,}'
for k in range(0, 600001, 100000):
    g.line([(X0 * K, Y(k) * K), (X1 * K, Y(k) * K)], fill=GRID, width=4 * K); text(X0 - 30, Y(k) + 21, n(k), 58, SOFT, 400, 'r')
for yr, a in ((1701, 'l'), (1750, 'm'), (1800, 'm'), (1850, 'm')): text(X(yr), Y0 + 90, str(yr), 64, SOFT, 500, a)
for yr, top in ((1807.3, 1180), (1850.7, 660)):
    q = top
    while q < Y0: g.line([(X(yr) * K, q * K), (X(yr) * K, min(q + 14, Y0) * K)], fill=INK, width=4 * K); q += 28
for c in ('Netherlands', 'Denmark and Baltic', 'United States'): series(c, PALE, 7)
for c in ('France', 'Spain and Uruguay'): series(c, MID, 10)
series('Portugal and Brazil', DARK, 14, 17); series('Britain', RED, 24, 25)
text(130, 235, 'Britain led the 1700s slave trade,', 160, INK, 700, serif=True)
text(130, 415, 'then quit. Others went on.', 160, INK, 700, serif=True)
text(130, 545, 'Africans put on slave ships for the Americas each decade, by the ship’s flag', 70, SOFT, 400)
B, Q = 'Britain', 'Portugal and Brazil'
text(X(1766), Y(v(B, 6)) - 125, 'Britain', 104, RED, 800, 'm'); text(X(1766), Y(v(B, 6)) - 48, n(v(B, 6)), 70, RED, 700, 'm')
text(X(1794), Y(v(B, 9)) - 48, n(v(B, 9)), 70, RED, 700, 'm')
text(X(1807.3) - 28, 1235, '1807: Parliament bans', 62, INK, 600, 'r'); text(X(1807.3) - 28, 1310, 'the trade to British ships', 62, INK, 600, 'r')
text(X(1850.7) - 28, 715, '1850: British warships enter', 62, INK, 600, 'r'); text(X(1850.7) - 28, 790, 'Brazil’s waters', 62, INK, 600, 'r')
text(X(1842), Y0 - 50, '0', 120, RED, 800, 'm')
text(X(1826), Y(v(Q, 12)) - 122, Q, 74, DARK, 700, 'm'); text(X(1826), Y(v(Q, 12)) - 42, n(v(Q, 12)), 70, DARK, 700, 'm')
text(X(1849.6), Y(v(Q, 14)) - 42, n(v(Q, 14)), 70, DARK, 700, 'r')
text(X(1857.3), Y0 - 52, n(v(Q, 15)), 70, DARK, 700)
text(X(1767), Y(98000), 'France', 58, SOFT, 600, 'm'); text(X(1836), Y(v('Spain and Uruguay', 13)) - 40, 'Spain', 58, SOFT, 600, 'm'); text(X(1826), Y(v('France', 12)) - 34, 'France', 58, SOFT, 600, 'm')
g.line([(130 * K, 2910 * K), (2870 * K, 2910 * K)], fill=GRID, width=4 * K)
C = [sum(int(r[c]) for r in R if int(r['to']) <= 1800) / 1e6 for c in (B, Q)]
text(130, 3005, f'1701 to 1800: British ships {C[0]:.1f} million people, Portuguese and Brazilian {C[1]:.1f} million.', 62, INK, 600)
for i, q in enumerate(('Each point is ten years; the last is 1861 to 1866. Estimates. Pale lines: Dutch, U.S. and Danish ships.',
        'Portuguese and Brazilian ships are one line in the source; Spain includes Uruguay. Sources: Trans-Atlantic',
        'Slave Trade Database, slavevoyages.org, 2010 estimates workbook; for 1850: Arquivo do Senado, Brazil.')):
    text(130, 3095 + 78 * i, q, 54, SOFT, 400)
im.resize((W, HT), Image.LANCZOS).save(H + '/CARD.png')
