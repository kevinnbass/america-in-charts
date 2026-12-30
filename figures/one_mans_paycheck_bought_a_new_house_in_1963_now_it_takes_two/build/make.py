#!/usr/bin/env python3
"""make.py            reads build/src, writes ../tables/*.tsv and ../card_1.png, card_2.png, card_3.png
make.py --check    builds everything again into a temporary folder and compares it, byte for byte, with what lies here
Needs Python 3 and Pillow. No network."""
import csv, datetime, collections, filecmp, os, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
from xlsx_read import sheets
SRC = os.path.join(HERE, 'src', '')

# ---------------------------------------------------------------- reading the saved sources
def year(x):
    if isinstance(x, float): return int(x) if 1940 < x < 2030 else None
    m = re.match(r'\s*(\d{4})\b', x or ''); return int(m[1]) if m else None
def census(name, heading=None):
    """{year: row} of a Census historical income table; with a heading only the block under it. The first row of a year wins:
    where the Bureau prints a year twice (old and new method) the newer method stands first."""
    out, on = {}, heading is None
    for r in list(sheets(SRC + name).values())[0]:
        if not r or r[0] is None: continue
        if heading and isinstance(r[0], str) and not year(r[0]) and not any(isinstance(c, float) for c in r[1:]):
            if r[0].strip() == heading: on = True; continue
            if on and out: break
        y = year(r[0])
        if on and y and any(isinstance(c, float) for c in r[1:]): out.setdefault(y, r)
    return out
def first_sheet(name): return list(sheets(SRC + name).values())[0]
def load():
    d = {}
    p = {}
    for r in first_sheet('price_cust.xlsx'):                      # sheet Annual: year, median, average
        if r and r[0] and year(r[0]) and isinstance(r[1], float): p.setdefault(year(r[0]), int(r[1]))
    d['price'] = p
    t = census('p38ar.xlsx'); d['man'] = {y: int(r[2]) for y, r in t.items()}; d['woman'] = {y: int(r[5]) for y, r in t.items()}
    d['young'] = {y: int(r[2]) for y, r in census('p08ar.xlsx', '25 to 34 Years').items()}
    d['hh'] = {y: int(r[2]) for y, r in census('h10ar.xlsx', '15 Years and Over').items()}
    d['hhyoung'] = {y: int(r[2]) for y, r in census('h10ar.xlsx', '25 to 34 Years').items()}
    w = collections.defaultdict(list)
    for r in first_sheet('pmms_weekly.xlsx'):
        if r and isinstance(r[0], float) and r[0] > 20000 and len(r) > 1 and isinstance(r[1], float):
            w[(datetime.date(1899, 12, 30) + datetime.timedelta(r[0])).year].append(r[1])
    d['rate'] = {y: sum(v) / len(v) for y, v in w.items() if y <= 2025}
    d['same'] = {year(r[0]): r[1] for r in sheets(SRC + 'price_sold_cust.xlsx')['Price Index'] if r and year(r[0]) and isinstance(r[1], float)}
    h = collections.defaultdict(list)
    for r in csv.reader(open(SRC + 'hpi_at_us_and_census.csv')):
        if r[0] == 'USA': h[int(r[1])].append(float(r[3]))
    d['fhfa'] = {y: sum(v) / 4 for y, v in h.items() if len(v) == 4}
    d['sqft'] = {int(r['year']): int(r['median_square_feet_us']) for r in csv.DictReader(open(SRC + 'median_square_feet_sold.tsv'), delimiter='\t')}
    return d
def payment(price, rate, down=.2, n=360):
    i = rate / 1200; return price * (1 - down) * i / (1 - (1 + i) ** -n)

STATES = ('01 Alabama AL,02 Alaska AK,04 Arizona AZ,05 Arkansas AR,06 California CA,08 Colorado CO,09 Connecticut CT,10 Delaware DE,11 D.C. DC,12 Florida FL,'
          '13 Georgia GA,15 Hawaii HI,16 Idaho ID,17 Illinois IL,18 Indiana IN,19 Iowa IA,20 Kansas KS,21 Kentucky KY,22 Louisiana LA,23 Maine ME,24 Maryland MD,'
          '25 Massachusetts MA,26 Michigan MI,27 Minnesota MN,28 Mississippi MS,29 Missouri MO,30 Montana MT,31 Nebraska NE,32 Nevada NV,33 New Hampshire NH,'
          '34 New Jersey NJ,35 New Mexico NM,36 New York NY,37 North Carolina NC,38 North Dakota ND,39 Ohio OH,40 Oklahoma OK,41 Oregon OR,42 Pennsylvania PA,'
          '44 Rhode Island RI,45 South Carolina SC,46 South Dakota SD,47 Tennessee TN,48 Texas TX,49 Utah UT,50 Vermont VT,51 Virginia VA,53 Washington WA,'
          '54 West Virginia WV,55 Wisconsin WI,56 Wyoming WY').split(',')      # census number, name, letters
FIPS = {s[:2]: (s[3:-3], s[-2:]) for s in STATES}
def states():
    def acs(t):
        o = {}
        for l in open(SRC + f'acsdt1y2025-{t}.dat'):
            p = l.rstrip('\n').split('|')
            if p[0].startswith('0400000US') and p[0][9:] in FIPS: o[FIPS[p[0][9:]][1]] = int(p[1])
            if p[0] == '0100000US': o['US'] = int(p[1])
        return o
    v25, i25 = acs('b25077'), acs('b19113')
    code = dict(FIPS.values()); code.update({'United States': 'US', 'Dist. of Columbia': 'DC', 'D.C': 'DC'})
    v60, i59 = {}, {}
    for l in open(SRC + 'coh_values_unadj.txt'):
        n = re.findall(r'\$([\d,]+)', l); s = re.split(r'\s+\$', l)[0].strip()
        if s in code and len(n) >= 5: v60[code[s]] = int(n[4].replace(',', ''))           # 2000 1990 1980 1970 1960 1950 1940
    for r in csv.reader(open(SRC + 'state2.csv')):
        if r and r[0].strip() in code and len(r) > 8: i59.setdefault(code[r[0].strip()], int(re.sub(r'[$, ]', '', r[8])))  # 1959, current dollars
    name = {b: a for a, b in code.items() if a not in ('D.C', 'Dist. of Columbia')}
    return [(name[c], c, v60[c], i59[c], v60[c] / i59[c], v25[c], i25[c], v25[c] / i25[c]) for c in sorted(v25, key=lambda c: -v25[c] / i25[c])]

# ---------------------------------------------------------------- tables
def tables(d, out):
    P, M, W = d['price'], d['man'], d['woman']; os.makedirs(out, exist_ok=True)
    def put(name, head, rows):
        with open(os.path.join(out, name), 'w') as f:
            f.write('\t'.join(head) + '\n'); [f.write('\t'.join('' if c is None else str(c) for c in r) + '\n') for r in rows]
    q = lambda a, b, n=2: None if not a or not b else round(a / b, n)
    put('1_years_of_pay_1963_2025.tsv', ['year', 'median_price_new_house', 'median_pay_man_full_time', 'median_pay_woman_full_time', 'years_one_man', 'years_man_and_woman'],
        [(y, P[y], M[y], W[y], q(P[y], M[y]), q(P[y], M[y] + W[y])) for y in sorted(P)])
    rows = []
    for y in sorted(d['rate']):
        m = payment(P[y], d['rate'][y])
        rows.append((y, round(d['rate'][y], 2), round(m), round(1200 * m / M[y], 1), round(1200 * m / (M[y] + W[y]), 1), round(1200 * m / d['hh'][y], 1), round(1200 * m / d['hhyoung'][y], 1)))
    put('2_monthly_payment_1971_2025.tsv', ['year', 'mortgage_rate_30_year', 'monthly_payment_20_percent_down', 'percent_of_one_mans_pay', 'percent_of_both_pays', 'percent_of_median_household', 'percent_of_household_25_to_34'], rows)
    put('3_states_1960_2025.tsv', ['state', 'code', 'median_home_value_1960', 'median_family_income_1959', 'years_1960', 'median_home_value_2025', 'median_family_income_2025', 'years_2025'],
        [(s, c, a, b, round(e, 2), f, g, round(h, 2)) for s, c, a, b, e, f, g, h in states()])
    put('4_other_measures.tsv', ['year', 'years_young_man_25_to_34_income', 'years_median_household', 'years_household_25_to_34', 'years_same_quality_house_one_man', 'same_houses_against_mans_pay_1975_is_1', 'median_square_feet_new_house'],
        [(y, q(P[y], d['young'].get(y)), q(P[y], d['hh'].get(y)), q(P[y], d['hhyoung'].get(y)), round(P[1963] * d['same'][y] / d['same'][1963] / M[y], 2),
          round(d['fhfa'][y] / M[y] / (d['fhfa'][1975] / M[1975]), 2) if y in d['fhfa'] else None, d['sqft'].get(y)) for y in sorted(P)])

# ---------------------------------------------------------------- the look: one table of colours and type
C = dict(paper='#faf9f5', ink='#141413', ink2='#4a4843', muted='#77736a', line='#e1dcd0', panel='#eeebe2', acc='#c96442', acct='#9a3e20')
TINT = [('under 3', '#eeebe2', '#4a4843'), ('3 to 4', '#ecc9b8', '#141413'), ('4 to 5', '#d98a6b', '#141413'), ('5 and more', '#9a3e20', '#faf9f5')]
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
    def runs(s, x, y, parts, size):
        for t, w, col in parts: s.text(x, y, t, size, w, col); x += s.w(t, size, w)
    def rect(s, x0, y0, x1, y1, col): s.d.rectangle([x0 * SS, y0 * SS, x1 * SS - 1, y1 * SS - 1], fill=C.get(col, col))
    def path(s, pts, width, col):
        p = [(x * SS, y * SS) for x, y in pts]; s.d.line(p, fill=C.get(col, col), width=width * SS, joint='curve')
        for x, y in p: s.dot(x / SS, y / SS, width / 2, col)
    def dot(s, x, y, r, col): s.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=C.get(col, col))
    def dash(s, x0, x1, y, col, on=26, off=20, width=6):
        x = x0
        while x < x1: s.rect(x, y - width / 2, min(x + on, x1), y + width / 2, col); x += on + off
    def head(s, kicker, lines, size=200):
        while max(s.w(l, size, 650, True) for l in lines) > WID - 2 * MX: size -= 2
        x = MX
        for ch in kicker.upper(): s.text(x, 178, ch, 70, 600, 'muted') if ch != ' ' else None; x += s.w(ch, 70, 600) + 9
        s.rect(MX, 232, WID - MX, 236, 'line'); y = 270
        for l in lines: y += round(size * 1.06); s.text(MX, y, l, size, 650, serif=True)
        return y
    def foot(s, bold, src):
        y = s.h - 92 - 92 * len(src) - 92 + 60; s.rect(MX, y - 110, WID - MX, y - 106, 'line'); s.text(MX, y, bold, 74, 600, 'ink2')
        for l in src: y += 92; s.text(MX, y, l, 70, 400, 'muted')
    def save(s, path): s.im.resize((WID, s.h), s.I.LANCZOS).save(path, optimize=True)

def card1(d, path):
    P, M, W = d['price'], d['man'], d['woman']; ys = sorted(P); one = {y: P[y] / M[y] for y in ys}; two = {y: P[y] / (M[y] + W[y]) for y in ys}
    k = Card(3450); b = k.head('Price of a new house, 1963 to 2025', ["One man\u2019s paycheck bought a house", 'in 1963. Now it takes two.'])
    k.text(MX, b + 135, 'Years of full-time pay, before tax, that the median new house costs', 80, 400, 'ink2')
    L, R, T, B = 270, 2560, b + 290, 2840; X = lambda y: L + (R - L) * (y - ys[0]) / (ys[-1] - ys[0]); Y = lambda v: B - (B - T) * v / 7.3
    for v in range(0, 8):
        if v != 3 and v > 0: k.rect(L, Y(v) - 2, R, Y(v) + 2, 'line')
        k.text(L - 45, Y(v) + 28, str(v), 78, 500, 'muted', a='rs')
    k.rect(L, Y(0) - 3, R, Y(0) + 3, 'muted')
    for y in (1963, 1980, 2000, 2025): k.text(X(y), B + 105, str(y), 78, 500, 'ink2', a='ms')
    k.dash(X(1963), X(2025), Y(one[1963]), 'ink2')
    k.path([(X(y), Y(two[y])) for y in ys], 24, 'ink'); k.path([(X(y), Y(one[y])) for y in ys], 24, 'acc')
    for v, y, col in ((one[1963], 1963, 'acc'), (one[2025], 2025, 'acc'), (two[2025], 2025, 'ink')): k.dot(X(y), Y(v), 34, col)
    k.text(X(1963) + 5, Y(3.58), f'{one[1963]:.1f} years', 118, 700, 'acct')
    k.text(X(2025) + 62, Y(one[2025]) + 45, f'{one[2025]:.1f}', 150, 700, 'acct'); k.text(X(2025) + 62, Y(two[2025]) + 45, f'{two[2025]:.1f}', 150, 700, 'ink')
    k.text(X(1981), Y(5.3), 'One man\u2019s pay', 100, 700, 'acct'); k.text(X(1984), Y(1.56), 'A man\u2019s and a woman\u2019s', 100, 700, 'ink'); k.text(X(1984), Y(1.56) + 112, 'pay together', 100, 700, 'ink')
    k.foot('2025: house $417,400. Man\u2019s pay $72,380, woman\u2019s pay $60,760.', ['New houses are bigger now. For one of the same kind it\u2019s 4.2 years of a man\u2019s pay.', 'Medians, full-time pay. Source: Census Bureau, New Residential Sales and Table P-38.']); k.save(path)

def card2(d, path):
    P, M, W, r = d['price'], d['man'], d['woman'], d['rate']; ys = sorted(r); s = {y: 1200 * payment(P[y], r[y]) / M[y] for y in ys}
    k = Card(3350); b = k.head('Monthly payment on a new house, 1971 to 2025', ['House payments took 18% of a', 'man\u2019s pay in 1971. Now 35%.'])
    k.text(MX, b + 135, 'Share of one man\u2019s full-time pay, before tax. 20 percent down,', 80, 400, 'ink2'); k.text(MX, b + 240, '30-year loan at that year\u2019s mortgage rate', 80, 400, 'ink2')
    L, R, T, B = MX, WID - MX, b + 540, 2840; st = (R - L) / len(ys); Y = lambda v: B - (B - T) * v / 46
    X = lambda y: L + st * (y - ys[0])
    for y in ys: k.rect(X(y) + 5, Y(s[y]), X(y) + st - 5, B, 'acc' if y in (1971, 1981, 2025) else '#b9b4a6')
    k.rect(L, B, R, B + 5, 'muted')
    for y in (1971, 1981, 2000, 2012, 2025):
        a = {1971: 'ls', 2025: 'rs'}.get(y, 'ms'); k.text({1971: L, 2025: R}.get(y, X(y) + st / 2), B + 105, str(y), 78, 500, 'ink2', a=a)
    [k.rect(X(y) + st / 2 - 4, Y(v), X(y) + st / 2 + 4, Y(s[y]), 'acc') for y, v in ((1971, 26.2), (2025, 41.0))]; k.text(L, Y(26.6), f'{s[1971]:.0f}%', 150, 700, 'acct'); k.text(R, Y(41.4), f'{s[2025]:.0f}%', 150, 700, 'acct', a='rs')
    k.text(X(1981) + st / 2, Y(s[1981]) - 125, f'{s[1981]:.0f}%', 150, 700, 'acct', a='ms'); k.text(X(1981) + st / 2, Y(s[1981]) - 35, f'at {r[1981]:.1f}% interest', 74, 500, 'ink2', a='ms')
    k.text(X(1989), Y(41.5) - 20, f'Interest was {r[1971]:.1f}% in 1971.', 88, 700, 'ink'); k.text(X(1989), Y(41.5) + 90, f'In 2025 it was {r[2025]:.1f}%.', 88, 700, 'ink')
    k.foot('Median new house. Median earnings of men who work full time, all year.', ['Source: U.S. Census Bureau; Freddie Mac mortgage survey (first year 1971).']); k.save(path)

POS = {}
for r, row in enumerate(['AK|||||||||||ME', '|||||||||VT|NH', 'WA|ID|MT|ND|MN|IL|WI|MI|NY|RI|MA', 'OR|NV|WY|SD|IA|IN|OH|PA|NJ|CT', 'CA|UT|CO|NE|MO|KY|WV|VA|MD|DE', '|AZ|NM|KS|AR|TN|NC|SC|DC', '|||OK|LA|MS|AL|GA', 'HI|||TX|||||FL']):
    for c, s in enumerate(row.split('|')):
        if s: POS[s] = (r, min(c, 10))
def card3(d, path):
    S = {c: (a, b) for _, c, _, _, a, _, _, b in states()}; assert set(POS) == set(S) - {'US'} and len(set(POS.values())) == 51
    k = Card(3750); b = k.head('Home prices against family income, by state', ['In 1960 a house cost 2 years of', 'family income. Now 3.5.'])
    k.text(MX, b + 125, 'Median home value in years of the median family\u2019s income', 80, 400, 'ink2')
    y = b + 180; x = MX
    for t, f, _ in TINT:
        k.rect(x, y, x + 76, y + 76, f); lab = t + (' years' if t.startswith('5') else ''); k.text(x + 96, y + 64, lab, 74, 500, 'ink2'); x += 96 + k.w(lab, 74, 500) + 90
    tw, th, gap = 240, 134, 9; top0 = y + 130
    for n, (lab, i) in enumerate((('1960', 0), ('2025', 1))):
        top = top0 + n * (8 * (th + gap) + 52)
        for s, (r, c) in POS.items():
            v = S[s][i]; _, f, col = TINT[(v >= 3) + (v >= 4) + (v >= 5)]; x0 = MX + c * (tw + gap); y0 = top + r * (th + gap)
            k.rect(x0, y0, x0 + tw, y0 + th, f); k.text(x0 + tw / 2, y0 + 95, s, 80, 600, col, a='ms')
        k.text(MX + 2 * (tw + gap), top + 150, lab, 190, 650, 'ink', serif=True); k.text(MX + 2 * (tw + gap) + k.w(lab, 190, 650, True) + 60, top + 150, f"U.S.: {S['US'][i]:.1f} years", 104, 700, 'acct' if i else 'ink2')
    k.foot('Up in 49 of 50 states. Only Mississippi fell. 1960 uses the income of 1959.', ['Source: U.S. Census Bureau, Census of 1960 and American Community Survey 2025.']); k.save(path)

def build(out):
    d = load(); tables(d, os.path.join(out, 'tables')); card1(d, os.path.join(out, 'card_1.png')); card2(d, os.path.join(out, 'card_2.png')); card3(d, os.path.join(out, 'card_3.png'))
FILES = ['tables/1_years_of_pay_1963_2025.tsv', 'tables/2_monthly_payment_1971_2025.tsv', 'tables/3_states_1960_2025.tsv', 'tables/4_other_measures.tsv', 'card_1.png', 'card_2.png', 'card_3.png']
if __name__ == '__main__':
    root = os.path.dirname(HERE)
    if sys.argv[1:] == ['--check']:
        t = tempfile.mkdtemp(); build(t); bad = [f for f in FILES if not filecmp.cmp(os.path.join(t, f), os.path.join(root, f), False)]
        print('SAME' if not bad else 'DIFFERENT: ' + ', '.join(bad), len(FILES), 'files compared'); sys.exit(bool(bad))
    elif sys.argv[1:]: sys.exit(__doc__)
    build(root); print('built', len(FILES), 'files')
