#!/usr/bin/env python3
"""make.py: makes the tables and the picture from the saved files in src/.   make.py          writes tables/ and CARD.png beside build/
make.py --check  makes them again in a temporary folder and compares byte for byte.   Needs Python 3 and Pillow."""
import csv, filecmp, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, 'src', ''); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
from xlsx_read import sheets

# ---------------------------------------------------------------- the numbers
def omb():
    r = list(sheets(SRC + 'omb_hist03z1.xlsx').values())[0]; yrs = r[1]
    dfn = [x for x in r if x[0] and x[0].lower() == 'national defense']; net = [x for x in r if x[0] == 'Net interest']; vet = [x for x in r if x[0] == 'Veterans Benefits and Services'][0]
    p = {str(x[0]).replace(' estimate', ''): x[2] for x in list(sheets(SRC + 'omb_hist10z1.xlsx').values())[0] if x[0] and str(x[0])[:2] in ('19', '20')}
    o = {}
    for i, y in enumerate(yrs):
        if i == 0 or y == 'TQ': continue                       # TQ: the extra quarter of 1976, when the fiscal year moved
        y0 = y.replace(' estimate', ''); o[int(y0)] = dict(mil=dfn[0][i] / 1e3, int=net[0][i] / 1e3, mil_out=dfn[1][i], int_out=net[1][i], mil_gdp=dfn[2][i], int_gdp=net[2][i], vet=vet[i] / 1e3, price=p[y0], est='estimate' in y)
    return o                                                    # billions of dollars
def treasury():
    o = {}
    for r in json.load(open(SRC + 'mts_table_9_sept.json'))['data']:
        if r['record_date'] == '2026-09-30' and r['record_type_cd'] == 'F' and r['current_fytd_rcpt_outly_amt'] != 'null': o[r['classification_desc']] = (float(r['current_fytd_rcpt_outly_amt']) / 1e9, float(r['prior_fytd_rcpt_outly_amt']) / 1e9)
    return o
def gross_2026():
    # read from the printed statement (PDF, table 5: fiscal year to date 1,359,953 million); second_count.py reads the PDF again and compares
    return 1359953 / 1e3
def census():
    o = {}
    for r in csv.DictReader(open(SRC + 'census_y457_463_read_from_scan.tsv'), delimiter='\t'):
        n = lambda k: 0 if r[k] == 'NA' else int(r[k])
        assert abs(n('total') - n('army_or_war_department') - n('navy_department') - n('interest_on_public_debt') - n('other')) <= 2, r
        o[int(r['year'])] = ((n('army_or_war_department') + n('navy_department')) / 1e3, None if r['interest_on_public_debt'] == 'NA' else n('interest_on_public_debt') / 1e3)
    return o                                                    # millions of dollars
def load():
    O, M = omb(), treasury(); m, i = M['National Defense'][0], M['Net Interest'][0]; now = O[2026]['price']
    H = {y: ('Census', a, b, None if b is None else 100 * b / a) for y, (a, b) in census().items()}
    A = {}
    for y in range(1940, 2027):
        mil, it = (m, i) if y == 2026 else (O[y]['mil'], O[y]['int'])
        H[y] = ('OMB' if y < 2026 else 'Treasury', mil * 1e3, it * 1e3, 100 * it / mil); A[y] = (mil, it, mil * now / O[y]['price'], it * now / O[y]['price'])
    return dict(O=O, M=M, H=H, A=A)

# ---------------------------------------------------------------- tables
def tables(d, out):
    os.makedirs(out, exist_ok=True)
    def put(name, head, rows):
        with open(os.path.join(out, name), 'w') as f:
            f.write('\t'.join(head) + '\n'); [f.write('\t'.join('' if c is None else str(c) for c in r) + '\n') for r in rows]
    rd = lambda v, n: None if v is None else round(v, n)
    put('1_interest_and_military_1791_2026.tsv', ['fiscal_year', 'source', 'military_million_dollars', 'interest_million_dollars', 'interest_for_every_100_dollars_of_military', 'interest_higher'],
        [(y, s, rd(a, 3), rd(b, 3), rd(q, 1), '' if q is None else 'yes' if b > a else 'no') for y, (s, a, b, q) in sorted(d['H'].items())])
    put('2_since_1940_after_inflation.tsv', ['fiscal_year', 'military_billion', 'interest_billion', 'military_billion_2026_dollars', 'interest_billion_2026_dollars'], [(y, *(round(v, 1) for v in r)) for y, r in sorted(d['A'].items())])
    put('3_every_line_of_the_budget_2026.tsv', ['budget_function', 'fiscal_2026_billion', 'fiscal_2025_billion'], [(n, round(a, 1), round(b, 1)) for n, (a, b) in sorted(d['M'].items(), key=lambda t: -t[1][0])])
    put('4_shares_and_plan_1940_2031.tsv', ['fiscal_year', 'actual_or_plan', 'military_billion', 'interest_billion', 'veterans_billion', 'military_percent_of_gdp', 'interest_percent_of_gdp', 'military_percent_of_spending', 'interest_percent_of_spending'],
        [(y, 'plan' if r['est'] else 'actual', round(r['mil'], 1), round(r['int'], 1), round(r['vet'], 1), r['mil_gdp'], r['int_gdp'], r['mil_out'], r['int_out']) for y, r in sorted(d['O'].items())])
    debt = {int(r['record_fiscal_year']): float(r['debt_outstanding_amt']) / 1e9 for r in json.load(open(SRC + 'historical_debt.json'))['data']}
    rate = {int(r['record_fiscal_year']): r['avg_interest_rate_amt'] for r in json.load(open(SRC + 'avg_interest_rates.json'))['data'] if r['record_date'][5:7] == '09'}
    put('5_debt_and_rate.tsv', ['fiscal_year', 'debt_end_of_year_billion', 'average_rate_september_percent'], [(y, round(v, 4), rate.get(y)) for y, v in sorted(debt.items())])

    # gross interest: line 901 of table 3.2 (it starts in 1962), the final Treasury statement for 2026
    g = [x for x in list(sheets(SRC + 'omb_hist03z2.xlsx').values())[0] if x[0]]; yr = next(x for x in g if x[0] == 'Function and Subfunction'); ln = next(x for x in g if x[0].startswith('901 '))
    G = {int(y): ('OMB table 3.2, line 901', v / 1e3) for y, v in zip(yr[1:], ln[1:]) if y.isdigit() and int(y) < 2026}
    G[2026] = ('Treasury statement, table 5', gross_2026())
    put('6_gross_interest_1962_2026.tsv', ['fiscal_year', 'source_of_gross', 'military_billion', 'net_interest_billion', 'gross_interest_billion', 'gross_higher_than_military'],
        [(y, s, round(d['A'][y][0], 1), round(d['A'][y][1], 1), round(v, 1), 'yes' if v > d['A'][y][0] else 'no') for y, (s, v) in sorted(G.items())])

# ---------------------------------------------------------------- the look: one table of colours and type
C = dict(paper='#faf9f5', ink='#141413', ink2='#4a4843', muted='#77736a', line='#e1dcd0', panel='#eeebe2', acc='#c96442', acct='#9a3e20')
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
        for ch in kicker.upper(): s.text(x, 178, ch, 78, 600, 'muted') if ch != ' ' else None; x += s.w(ch, 78, 600) + 9
        s.rect(MX, 232, WID - MX, 236, 'line'); y = 270
        for l in lines: y += round(size * 1.06); s.text(MX, y, l, size, 650, serif=True)
        return y
    def foot(s, bold, src):
        y = s.h - 100 - 104 * len(src); s.rect(MX, y - 125, WID - MX, y - 121, 'line'); s.text(MX, y, bold, 80, 600, 'ink')
        for l in src: y += 104; s.text(MX, y, l, 78, 400, 'ink2')
    def save(s, path): s.im.resize((WID, s.h), s.I.LANCZOS).save(path, optimize=True)

def card(d, path):
    A = d['A']; ys = sorted(A); k = Card(3740)
    b = k.head('Federal spending, 1940 to 2026', ['Interest on the debt now costs', 'more than the whole military.'])
    k.text(MX, b + 148, 'Net interest and national defense, billions of dollars a year, after inflation', 86, 400, 'ink2')
    L, R, T, B = 375, 2380, b + 260, 2985; X = lambda y: L + (R - L) * (y - 1940) / 86; Y = lambda v: B - (B - T) * v / 1260
    for v in range(0, 1201, 200):
        k.rect(L, Y(v) - 2, R, Y(v) + 2, 'line' if v else 'muted'); k.text(L - 35, Y(v) + 28, f'{v:,}', 82, 500, 'ink2', a='rs')
    for y in (1940, 1960, 1980, 2000, 2026): k.text(X(y), B + 112, str(y), 82, 500, 'ink2', a='ms')
    k.path([(X(y), Y(A[y][2])) for y in ys], 24, 'ink'); k.path([(X(y), Y(A[y][3])) for y in ys], 28, 'acc')
    k.dot(X(2026), Y(A[2026][2]), 34, 'ink'); k.dot(X(2026), Y(A[2026][3]), 38, 'acc')
    for v, dy, col in ((A[2026][3], -75, 'acct'), (A[2026][2], 100, 'ink')):
        k.text(R + 70, Y(v) + dy, f'${v:,.0f}', 130, 700, col); k.text(R + 70, Y(v) + dy + 102, 'billion', 92, 700, col)
    k.text(X(1948.5), Y(1110), 'World War II', 88, 500, 'ink2'); k.text(X(1953), Y(A[1953][2]) - 45, 'Korea', 88, 500, 'ink2', a='ms'); k.text(X(1968), Y(A[1968][2]) - 50, 'Vietnam', 88, 500, 'ink2', a='ms')
    k.text(X(1987), Y(A[1987][2]) - 45, 'Reagan', 88, 500, 'ink2', a='ms'); k.text(X(2009.5), Y(1052) - 98, 'Iraq and', 88, 500, 'ink2', a='ms'); k.text(X(2009.5), Y(1052), 'Afghanistan', 88, 500, 'ink2', a='ms')
    k.text(X(1953.3), Y(275), 'The military', 112, 700, 'ink'); k.text(X(1998), Y(110), 'Net interest', 116, 700, 'acct')
    vet = d['M']['Veterans Benefits and Services'][0]
    k.foot(f'Fiscal 2026: ${A[2026][3] / 1e3:.2f} trillion for net interest, ${A[2026][2]:.0f} billion for the military.', ['In 2026 dollars, by the budget\u2019s price index.', f'Veterans\u2019 benefits, ${vet:.0f} billion, are a separate line.', 'Source: White House budget office, tables 3.1 and 10.1; Treasury for 2026.']); k.save(path)

def build(out):
    d = load(); tables(d, os.path.join(out, 'tables'))
    card(d, os.path.join(out, 'CARD.png'))
FILES = ['tables/1_interest_and_military_1791_2026.tsv', 'tables/2_since_1940_after_inflation.tsv', 'tables/3_every_line_of_the_budget_2026.tsv', 'tables/4_shares_and_plan_1940_2031.tsv', 'tables/5_debt_and_rate.tsv', 'tables/6_gross_interest_1962_2026.tsv', 'CARD.png']
if __name__ == '__main__':
    root = os.path.dirname(HERE)
    if sys.argv[1:] == ['--check']:
        t = tempfile.mkdtemp(); build(t); bad = [f for f in FILES if not filecmp.cmp(os.path.join(t, f), os.path.join(root, f), False)]
        print('SAME' if not bad else 'DIFFERENT: ' + ', '.join(bad), len(FILES), 'files compared'); sys.exit(bool(bad))
    elif sys.argv[1:]: sys.exit(__doc__)
    build(root); print('built', len(FILES), 'files')
