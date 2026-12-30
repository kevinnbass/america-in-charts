#!/usr/bin/env python3
"""make.py            reads src/dfa.zip (Federal Reserve, Dec. 18, 2026), writes tables/*.tsv, ../out/CARD.png, SPARE_1.png, SPARE_2.png
make.py --check    builds all again into a temporary folder and compares byte for byte
Needs Python 3 and Pillow. No network."""
import csv, filecmp, io, os, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
G = ['Silent', 'BabyBoom', 'GenX', 'Millennial']                 # born before 1946; 1946-64; 1965-80; 1981 or later (footnote in src/dfa_chart.html)
A = ['ageunder40', 'age40to54', 'age55to69', 'age70plus']
NW, ST = 'Net worth', 'Corporate equities and mutual fund shares'
def load():
    z = zipfile.ZipFile(os.path.join(HERE, 'src', 'dfa.zip')); d = {}
    rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
    for n in ('dfa-generation-levels.csv', 'dfa-age-levels.csv'):
        for r in rd(n):
            for c in (NW, ST, 'Real estate'): d[r['Date'], r['Category'], c] = float(r[c])
    for n in ('dfa-generation-levels-detail.csv', 'dfa-age-levels-detail.csv'):
        for r in rd(n): d[r['Date'], r['Category'], 'hh'] = float(r['Household count'])
    for r in rd('dfa-generation-shares.csv'): d[r['Date'], r['Category'], 'fed_share'] = float(r[NW])
    return d, sorted({k[0] for k in d})
def share(d, q, who, c=NW, U=G): return 100 * sum(d[q, w, c] for w in who) / sum(d[q, w, c] for w in U)
def tables(d, qs, out):
    os.makedirs(out, exist_ok=True)
    def put(n, head, rows):
        with open(os.path.join(out, n), 'w') as f: f.write('\t'.join(head) + '\n'); [f.write('\t'.join(str(c) for c in r) + '\n') for r in rows]
    put('1_generations.tsv', ['quarter'] + [f'{k}_{g}' for k in ('wealth_share', 'household_share', 'stock_share', 'households') for g in G] + ['net_worth_total_million_usd', 'stocks_total_million_usd'],
        [[q] + [round(share(d, q, [g]), 2) for g in G] + [round(share(d, q, [g], 'hh'), 2) for g in G] + [round(share(d, q, [g], ST), 2) for g in G] + [int(d[q, g, 'hh']) for g in G] + [int(sum(d[q, g, c] for g in G)) for c in (NW, ST)] for q in qs])
    put('2_ages.tsv', ['quarter'] + [f'{k}_{a}' for k in ('wealth_share', 'household_share', 'stock_share') for a in A],
        [[q] + [round(share(d, q, [a], c, A), 2) for c in (NW, 'hh', ST) for a in A] for q in qs])
    # every sum of ours against the share that the Fed prints itself
    assert all(abs(share(d, q, [g]) - d[q, g, 'fed_share']) < 0.11 for q in qs for g in G)

C = dict(paper='#faf9f5', ink='#141413', ink2='#4a4843', muted='#77736a', line='#e1dcd0', panel='#eeebe2', acc='#c96442', acct='#9a3e20', g1='#d5d0c3', g2='#b9b4a6')
SS = 2; WID = 3000; MX = 135
class Card:
    def __init__(s, h):
        from PIL import Image, ImageDraw, ImageFont
        s.F = ImageFont; s.h = h; s.im = Image.new('RGB', (WID * SS, h * SS), C['paper']); s.d = ImageDraw.Draw(s.im); s.I = Image; s.c = {}
    def font(s, size, w=400, serif=False):
        k = (size, w, serif)
        if k not in s.c:
            f = s.F.truetype(os.path.join(HERE, 'fonts', 'newsreader.woff2' if serif else 'inter.woff2'), size * SS)
            f.set_variation_by_axes([w, 72] if serif else [32, w]); s.c[k] = f
        return s.c[k]
    def w(s, t, size, w=400, serif=False): return s.d.textlength(t, font=s.font(size, w, serif)) / SS
    def text(s, x, y, t, size, w=400, col='ink', serif=False, a='ls'):
        s.d.text((x * SS, y * SS), t, font=s.font(size, w, serif), fill=C.get(col, col), anchor=a)
        x0 = x - (s.w(t, size, w, serif) * {'l': 0, 'm': .5, 'r': 1}[a[0]]); assert x0 >= 60 and x0 + s.w(t, size, w, serif) <= WID - 60, ('off the card', t)
        assert size >= 70, ('too small', t)
    def rect(s, x0, y0, x1, y1, col): s.d.rectangle([x0 * SS, y0 * SS, x1 * SS - 1, y1 * SS - 1], fill=C.get(col, col))
    def poly(s, pts, col): s.d.polygon([(x * SS, y * SS) for x, y in pts], fill=C.get(col, col))
    def dot(s, x, y, r, col): s.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=C.get(col, col))
    def path(s, pts, width, col):
        s.d.line([(x * SS, y * SS) for x, y in pts], fill=C.get(col, col), width=width * SS, joint='curve')
        for x, y in pts: s.dot(x, y, width / 2, col)
    def head(s, kicker, lines, size=200):
        while max(s.w(l, size, 650, True) for l in lines) > WID - 2 * MX: size -= 2
        x = MX
        for ch in kicker.upper():
            if ch != ' ': s.text(x, 178, ch, 70, 600, 'muted')
            x += s.w(ch, 70, 600) + 9
        assert x < WID - MX, 'kicker too long'
        s.rect(MX, 232, WID - MX, 236, 'line'); y = 270
        for l in lines: y += round(size * 1.06); s.text(MX, y, l, size, 650, serif=True)
        return y
    def foot(s, bold, src):
        y = s.h - 92 - 92 * len(src) - 32; s.rect(MX, y - 110, WID - MX, y - 106, 'line'); s.text(MX, y, bold, 74, 600, 'ink2')
        for l in src: y += 92; s.text(MX, y, l, 70, 400, 'muted')
    def save(s, path): s.im.resize((WID, s.h), s.I.LANCZOS).save(path, optimize=True)
TITLE = ['Boomers own half of America.', 'Everybody born since 1981 owns 11%.']
SRC = ['July to September 2026. The Fed projects quarters after its 2025 survey.', 'Source: Federal Reserve, Distributional Financial Accounts, Dec. 18, 2026.']
T = lambda q: int(q[:4]) + (int(q[-1]) - 1) / 4
def pc(v): return f'{v:.0f}%'

def card(d, qs, path):                                          # the whole of America as layers
    k = Card(3500); b = k.head('Who owns the wealth of American households', TITLE); e = qs[-1]
    k.text(MX, b + 130, 'Share of everything households own, minus what they owe', 80, 400, 'ink2')
    L, R, Y0, Y1 = MX, 2010, 2870, b + 240; X = lambda q: L + (R - L) * (T(q) - T(qs[0])) / (T(e) - T(qs[0])); Y = lambda v: Y0 - (Y0 - Y1) * v / 100
    low = {q: 0 for q in qs}
    lab = {'Silent': ('Older', 'born before 1946', 'g1', 'ink2'), 'BabyBoom': ('Boomers', 'born 1946 to 1964', 'acc', 'acct'), 'GenX': ('Gen X', 'born 1965 to 1980', 'g2', 'ink2'), 'Millennial': ('Born since 1981', '45 and under', 'ink', 'ink')}
    for g in G:
        hi = {q: low[q] + share(d, q, [g]) for q in qs}; n, sub, col, tc = lab[g]
        k.poly([(X(q), Y(hi[q])) for q in qs] + [(X(q), Y(low[q])) for q in reversed(qs)], col)
        mid = Y((hi[e] + low[e]) / 2); v = pc(share(d, e, [g])); x = R + 50
        if g == 'BabyBoom': k.text(x, mid + 10, v, 330, 700, tc); k.text(x, mid + 135, n, 116, 700, tc); k.text(x, mid + 235, sub, 78, 400, 'ink2')
        elif g == 'Millennial': k.text(x, mid + 45, v, 210, 700, tc); k.text(x, mid + 150, n, 100, 700, tc); k.text(x, mid + 242, sub, 78, 400, 'ink2')
        else: k.text(x, mid + 45, v, 120, 700, tc); k.text(x + 270, mid - 5, n, 84, 600, tc); k.text(x + 270, mid + 85, sub.replace('born ', ''), 74, 400, 'ink2')
        low = hi
    k.text(X('2016:Q3'), Y(41), 'Boomers', 170, 700, 'paper', a='ms'); k.text(X('1997:Q3'), Y(30), 'Older', 130, 700, 'ink2', a='ms'); k.text(X('2017:Q1'), Y(84.5), 'Gen X', 100, 700, 'ink', a='ms')
    k.rect(L, Y0, R, Y0 + 5, 'muted')
    for q, a in (('1989:Q3', 'ls'), ('2000:Q3', 'ms'), ('2010:Q3', 'ms'), (e, 'rs')): k.text(X(q), Y0 + 105, q[:4], 78, 500, 'ink2', a=a)
    hh = {g: d[e, g, 'hh'] / 1e6 for g in G}
    k.foot(f"Born since 1981: {hh['Millennial']:.0f} million households. Boomers: {hh['BabyBoom']:.0f} million.", SRC); k.save(path)

def spare1(d, qs, path):                                        # two lines, the same age marked
    k = Card(3500); b = k.head('Who owns the wealth of American households', TITLE); e = qs[-1]
    k.text(MX, b + 130, 'Share of everything households own, minus what they owe', 80, 400, 'ink2')
    L, R, Y0, Y1 = 330, 2420, 2850, b + 300; X = lambda q: L + (R - L) * (T(q) - T(qs[0])) / (T(e) - T(qs[0])); Y = lambda v: Y0 - (Y0 - Y1) * v / 60
    for v in range(0, 61, 20): k.rect(L, Y(v) - 2, R, Y(v) + 2, 'line' if v else 'muted'); k.text(L - 40, Y(v) + 28, f'{v}%', 78, 500, 'muted', a='rs')
    m = [q for q in qs if d[q, 'Millennial', NW] > 0]
    k.path([(X(q), Y(share(d, q, ['BabyBoom']))) for q in qs], 26, 'acc'); k.path([(X(q), Y(share(d, q, ['Millennial']))) for q in m], 26, 'ink')
    a, z = share(d, qs[0], ['BabyBoom']), share(d, e, ['Millennial']); k.dot(X(qs[0]), Y(a), 42, 'acc'); k.dot(X(e), Y(z), 42, 'ink'); k.dot(X(e), Y(share(d, e, ['BabyBoom'])), 42, 'acc')
    k.text(X(qs[0]) + 60, Y(a) + 150, pc(a), 170, 700, 'acct'); k.text(X(qs[0]) + 60, Y(a) + 255, 'when the oldest', 84, 500, 'ink2'); k.text(X(qs[0]) + 60, Y(a) + 355, 'was 43', 84, 500, 'ink2')
    k.text(X(e) + 70, Y(share(d, e, ['BabyBoom'])) + 50, pc(share(d, e, ['BabyBoom'])), 180, 700, 'acct'); k.text(X(e) + 70, Y(z) + 50, pc(z), 180, 700, 'ink')
    k.text(X('2004:Q3'), Y(51), 'Boomers', 130, 700, 'acct', a='rs'); k.text(X('2018:Q3'), Y(12.5), 'Born since 1981', 110, 700, 'ink', a='rs'); k.text(X('2018:Q3'), Y(12.5) + 95, 'the oldest was 45 in 2026', 80, 500, 'ink2', a='rs')
    for q, an in (('1989:Q3', 'ls'), ('2000:Q3', 'ms'), ('2010:Q3', 'ms'), (e, 'rs')): k.text(X(q), Y0 + 105, q[:4], 78, 500, 'ink2', a=an)
    k.foot('Boomers were born from 1946 to 1964.', SRC); k.save(path)

def spare2(d, qs, path):                                        # households against wealth, every generation
    k = Card(3350); b = k.head('Households and wealth, by generation', TITLE); e = qs[-1]
    y = b + 170; k.rect(MX, y - 60, MX + 70, y + 10, 'g2'); k.text(MX + 100, y, 'Share of households', 84, 600, 'ink2'); k.rect(MX + 1130, y - 60, MX + 1200, y + 10, 'acc'); k.text(MX + 1230, y, 'Share of wealth', 84, 600, 'ink2')
    top = y + 90; h = (2850 - top) / 4; L = 1010; S = 1600 / 55
    for n, (g, a, s) in enumerate((('Millennial', 'Born since 1981', '45 and under'), ('GenX', 'Gen X', '1965 to 1980'), ('BabyBoom', 'Boomers', '1946 to 1964'), ('Silent', 'Older', 'before 1946'))):
        y0 = top + h * n; k.rect(MX, y0, WID - MX, y0 + 4, 'line'); hh, w = share(d, e, [g], 'hh'), share(d, e, [g]); c = y0 + h / 2
        k.text(MX, c, a, 100, 700, 'ink'); k.text(MX, c + 95, s, 78, 400, 'ink2')
        k.rect(L, c - 135, L + hh * S, c - 15, 'g2'); k.text(L + hh * S + 30, c - 40, pc(hh), 110, 600, 'ink2'); k.rect(L, c + 15, L + w * S, c + 135, 'acc'); k.text(L + w * S + 30, c + 115, pc(w), 130, 700, 'acct')
    k.foot('Wealth is everything households own, minus what they owe.', SRC); k.save(path)

FILES = ['proof/tables/1_generations.tsv', 'proof/tables/2_ages.tsv', 'out/CARD.png', 'out/SPARE_1.png', 'out/SPARE_2.png']
def build(root):
    d, qs = load(); tables(d, qs, os.path.join(root, 'proof', 'tables')); o = os.path.join(root, 'out'); os.makedirs(o, exist_ok=True)
    card(d, qs, os.path.join(o, 'CARD.png')); spare1(d, qs, os.path.join(o, 'SPARE_1.png')); spare2(d, qs, os.path.join(o, 'SPARE_2.png'))
if __name__ == '__main__':
    root = os.path.dirname(HERE)
    if sys.argv[1:] == ['--check']:
        t = tempfile.mkdtemp(); build(t); bad = [f for f in FILES if not filecmp.cmp(os.path.join(t, f), os.path.join(root, f), False)]
        print('SAME' if not bad else 'DIFFERENT: ' + ', '.join(bad), len(FILES), 'files compared'); sys.exit(bool(bad))
    elif sys.argv[1:]: sys.exit(__doc__)
    build(root); print('built', len(FILES), 'files')
