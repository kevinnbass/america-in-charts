#!/usr/bin/env python3
"""Who paid the federal individual income tax, 1944 to 2023 (with self-employment tax in 1951 to 1953): the top 1% and the lower half of tax returns, ranked by adjusted gross income.
  python3 build/count.py                   writes tables/*.tsv from sources/*.tsv
  python3 build/count.py --check           makes the tables again and compares them, tests the main numbers a second way, reads the numbers in README.md and ALT.txt
  python3 build/count.py --papers FOLDER   compares sources/*.tsv with the saved official files in FOLDER (checksums; IRS workbooks cell by cell; of the scanned volume pages only what their text layer holds)
Standard library only. --papers needs the folder papers/, which isn't on this page."""
import csv, hashlib, math, os, re, sys, zipfile
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
tsv = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))
F1, F2, F3 = 'returns', 'adjusted_gross_income_thousand_dollars', 'income_tax_thousand_dollars'

def classes():
    d = {}
    for r in tsv('irs_income_classes_1944_1986.tsv'):
        y = d.setdefault(int(r['tax_year']), {'rows': []}); v = [int(r[k]) for k in (F1, F2, F3)]
        if r['group'] in ('all with income', 'positive AGI for counts and income, all returns for tax'): y['all'] = v
        else: y['rows'].append([int(r['group'])] + v)
    return d

def share(y, part, way='log'):
    """share of income and of tax held by the top `part` of returns, between the two printed income classes that enclose it, in percent"""
    n, inc, tax = y['all']; want = n * part
    rs = sorted((r for r in y['rows'] if (r[1] < n * .05) == (part < .05)), key=lambda r: r[1])
    below = [r for r in rs if r[1] <= want]; a = below[-1] if below else rs[0]; b = rs[rs.index(a) + 1] if a is not rs[-1] else a
    if b is a: a = rs[-2]
    if way == 'log': w = math.log(want / a[1]) / math.log(b[1] / a[1]); mix = lambda i: a[i] * (b[i] / a[i]) ** w
    else: w = (want - a[1]) / (b[1] - a[1]); mix = lambda i: a[i] + w * (b[i] - a[i])
    return 100 * mix(2) / inc, 100 * mix(3) / tax

def series(way='log'):
    """year -> dict; our estimates from the income groups to 1985, the IRS percentile tables from 1986"""
    rate = {int(r['tax_year']): float(r['highest_rate_percent']) for r in tsv('top_rate_1944_2023.tsv')}; out = {}
    for y, c in classes().items():
        if y > 1985: continue
        i1, t1 = share(c, .01, way); i50, t50 = share(c, .5, way); n, inc, tax = c['all']; avg = 100 * tax / inc
        out[y] = dict(rate=rate[y], tax1=t1, inc1=i1, rate1=avg * t1 / i1, avg=avg, tax50=100 - t50, inc50=100 - i50, n=n, how='our estimate from IRS income groups')
    for r in tsv('irs_percentile_shares_1986_2023.tsv'):
        y = int(r['tax_year'])
        if r['table'] == 'table 5' and y > 2000: continue
        f = lambda k: float(r[k])
        out[y] = dict(rate=rate[y], tax1=f('top_1_percent_share_of_income_tax'), inc1=f('top_1_percent_share_of_income'), rate1=f('average_rate_top_1_percent'), avg=f('average_rate_all'),
                      tax50=f('lower_half_share_of_income_tax'), inc50=f('lower_half_share_of_income'), n=int(r['returns']), how='IRS ' + r['table'])
    return out

def gains_1963():
    """1963 with gains counted in full, an estimate: all reported net gains are taken as long-term, and those on returns of $25,000 or more are divided in proportion to adjusted gross income"""
    g = {r['income_class_from_dollars']: int(r['net_gain_in_income_thousand_dollars']) for r in tsv('irs_capital_gains_1963.tsv')}
    c = classes()[1963]; row = next(r for r in c['rows'] if r[0] == 25000); add = sum(v for k, v in g.items() if k != 'all')
    s = series()[1963]; part = s['inc1'] / 100 * c['all'][1] / row[2]                         # the top 1% holds this part of the group's income, and is given the same part of its gains
    inc = s['inc1'] / 100 * c['all'][1] + add * part; tax = s['tax1'] / 100 * c['all'][2]
    return 100 * tax / inc, 100 * inc / (c['all'][1] + g['all']), 100 * row[3] / (row[2] + add)

def tax_units():
    """the same shares for the top 1% of all families and single adults, filers or not: 72,464,471 in 1963 and 172,907,000 in 2018 (Splinter's workbook)"""
    c = classes()[1963]; i, t = share(c, .01 * 72464471 / c['all'][0])
    r = next(r for r in tsv('irs_percentile_shares_1986_2023.tsv') if r['tax_year'] == '2018' and r['table'] == 'table 4.1'); w = math.log(172907000 / int(r['returns'])) / math.log(2)
    f = lambda k: float(r['top_1_percent_' + k]) * (float(r['top_2_percent_' + k]) / float(r['top_1_percent_' + k])) ** w
    return [(1963, t, i), (2018, f('share_of_income_tax'), f('share_of_income'))]

def treasury():
    d = {r['families']: [float(v) for k, v in r.items() if k != 'families'] for r in tsv('treasury_all_federal_taxes_2025.tsv')}
    add = lambda *k: [sum(d[x][i] for x in k) for i in range(4)]; a = d['all']
    top, low = add('99 to 99.9', 'top 0.1'), add('0 to 10', '10 to 20', '20 to 30', '30 to 40', '40 to 50')
    return [(n, *[round(100 * v / w, 1) for v, w in zip(x, a)]) for n, x in (('top 1%', top), ('lower half', low))]

def tables():
    s = series(); lin = series('linear'); t = {}; f = lambda v: f'{v:.2f}'
    t['1_who_paid_the_income_tax_1944_2023.tsv'] = [['tax_year', 'highest_tax_rate_percent', 'top_1_percent_share_of_income_tax', 'top_1_percent_share_of_income', 'average_rate_top_1_percent', 'average_rate_all', 'lower_half_share_of_income_tax', 'lower_half_share_of_income', 'returns_ranked', 'how']] + [
        [y, v['rate'], *[f(v[k]) for k in ('tax1', 'inc1', 'rate1', 'avg', 'tax50', 'inc50')], v['n'], v['how']] for y, v in sorted(s.items())]
    rows = [['question', 'tax_year', 'top_1_percent_share_of_income_tax', 'top_1_percent_share_of_income', 'note']]
    i, x = share(classes()[1986], .01); rows += [['our way tried on a year the IRS published', 1986, f(x), f(i), f"IRS: {f(s[1986]['tax1'])} and {f(s[1986]['inc1'])}"]]
    rows += [['straight line between groups, not a curve', y, f(lin[y]['tax1']), f(lin[y]['inc1']), f"curve: {f(s[y]['tax1'])} and {f(s[y]['inc1'])}"] for y in (1946, 1950, 1963, 1980)]
    rows += [['top 1% of all families and single adults, not of returns', y, f(a), f(b), f"returns: {f(s[y]['tax1'])} and {f(s[y]['inc1'])}"] for y, a, b in tax_units()]
    for r in tsv('irs_percentile_shares_1986_2023.tsv'):
        if r['table'] == 'table 5' and int(r['tax_year']) > 2000: rows.append(["positive AGI including dependents", r['tax_year'], f(float(r['top_1_percent_share_of_income_tax'])), f(float(r['top_1_percent_share_of_income'])), 'IRS table 5; all AGIs excluding dependents: ' + f(s[int(r['tax_year'])]['tax1']) + ' and ' + f(s[int(r['tax_year'])]['inc1'])])
    g = gains_1963(); rows.append(['assuming net gains are long-term and allocating by AGI', 1963, f(s[1963]['tax1']), f(g[1]), f'average rate {g[0]:.1f}, not {s[1963]["rate1"]:.1f}'])
    t['2_counted_another_way.tsv'] = rows
    t['3_the_400_highest_incomes_1992_2014.tsv'] = [['tax_year', 'share_of_income_tax_percent', 'share_of_income_percent', 'average_rate_percent']] + [[r['tax_year'], r['share_of_income_tax_percent'], r['share_of_income_percent'], r['average_rate_percent']] for r in tsv('irs_top_400_1992_2014.tsv')]
    t['4_all_federal_taxes_2025.tsv'] = [['families', 'share_of_cash_income_percent', 'share_of_all_federal_taxes_percent', 'share_of_individual_income_tax_percent', 'share_of_payroll_taxes_percent']] + [list(r) for r in treasury()]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

bad = 0
def ok(what, a, b=True):
    global bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')

def check():
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    s = series(); r0 = lambda y, k: round(s[y][k]); high = [y for y in s if s[y]['rate'] >= 69]
    ok('every year from 1944 to 2023', sorted(s) == list(range(1944, 2024)))
    ok('years with a top rate of 69% or more', [min(high), max(high), len(high)], [1944, 1981, 38])
    ok('highest share in those years', max((round(s[y]['tax1'], 1), y) for y in high), (36.0, 1946)); ok('2023 is above all of them', s[2023]['tax1'] > max(s[y]['tax1'] for y in high))
    ok('every year at 37% is above all of them', min(s[y]['tax1'] for y in range(2018, 2024)) > max(s[y]['tax1'] for y in high))
    ok('1951 to 1963: share of tax from, to', [min(r0(y, 'tax1') for y in range(1951, 1964)), max(r0(y, 'tax1') for y in range(1951, 1964))], [20, 29])
    ok('1963 and 2023: tax share', [r0(1963, 'tax1'), r0(2023, 'tax1')], [20, 38]); ok('income share', [r0(1963, 'inc1'), r0(2023, 'inc1')], [8, 21])
    ok('average rate', [r0(1963, 'rate1'), r0(2023, 'rate1')], [30, 26]); ok('lower half, tax', [r0(1963, 'tax50'), r0(2023, 'tax50')], [11, 3])
    ok('income share grew faster than tax share', [round(s[2023]['inc1'] / s[1963]['inc1'], 1), round(s[2023]['tax1'] / s[1963]['tax1'], 1)], [2.4, 2.0])
    l = series('linear'); ok('straight line, 1944 to 1981: still under 2023, highest year 1946', max((l[y]['tax1'], y) for y in high)[1] == 1946 and max(l[y]['tax1'] for y in high) < s[2023]['tax1'])
    i, t = share(classes()[1986], .01); ok('our way on 1986 within 0.1 points of the IRS', abs(t - s[1986]['tax1']) < .1 and abs(i - s[1986]['inc1']) < .1)
    ok('class averages lie inside their class', all(a[0] < (a[2] - b[2]) * 1000 / (a[1] - b[1]) < b[0] for c in classes().values() for g in (0, 1) for z in [sorted(r for r in c['rows'] if (r[1] < c['all'][0] * .05) == bool(g))] for a, b in zip(z, z[1:])))
    ok('gains in full 1963, our estimate: average rate, income share', [round(gains_1963()[0], 1), round(gains_1963()[1], 1)], [27.3, 9.1]); ok('Treasury 2025', treasury(), [('top 1%', 19.7, 30.7, 44.4, 6.4), ('lower half', 14.3, 4.1, -5.6, 16.9)])
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'); head = R.split('![')[0]
    p = lambda y, k: f'{r0(y, k)}%'
    for what, words in (('tax share', f"paid an estimated {p(1963, 'tax1')} of America's federal individual income tax in 1963"), ('tax share 2023', f"In 2023 it paid {p(2023, 'tax1')} of the tax"), ('income', f"from {p(1963, 'inc1')} to {p(2023, 'inc1')}"), ('average rate', f"from {p(1963, 'rate1')} to {p(2023, 'rate1')}"), ('highest year', f"{p(1946, 'tax1')} in 1946")):
        ok(f'README, first lines, {what}', words in head)
    ok('README, first lines, no other percentages', sorted(set(re.findall(r'[\d.]+%', head))), sorted({p(y, k) for y, k in ((1963, 'tax1'), (2023, 'tax1'), (1963, 'inc1'), (2023, 'inc1'), (1963, 'rate1'), (2023, 'rate1'), (1946, 'tax1'))} | {'1%', '69%', '91%', '37%'}))
    for y in (1944, 1946, 1950, 1951, 1963, 1980, 1986, 2001, 2018, 2021, 2023):
        v = s[y]; want = f"| {y} | {v['rate']:g}% | {v['tax1']:.1f}% | {v['inc1']:.1f}% | {v['rate1']:.1f}% | {v['tax50']:.1f}% | {v['inc50']:.1f}% |"; ok(f'README row {y}', want in R)
    ok('ALT, five numbers', [x for x in (f"at {p(1946, 'tax1')} in 1946", f"to {p(1963, 'tax1')} in 1963", f"and {p(2023, 'tax1')} in 2023", f": {p(1963, 'inc1')} in 1963", f", {p(2023, 'inc1')} in 2023") if x not in A], [])

def sheet(path):
    """first sheet of an .xlsx as {row: {column number: text}}"""
    z = zipfile.ZipFile(path); X = lambda n: z.read(n).decode('utf-8'); un = lambda x: x.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
    ss = [un(''.join(re.findall(r'<t[^>]*>(.*?)</t>', i, re.S))) for i in re.findall(r'<si>(.*?)</si>', X('xl/sharedStrings.xml'), re.S)]; out = {}
    for ref, at, body in re.findall(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)', X('xl/worksheets/sheet1.xml'), re.S):
        v = re.search(r'<v>(.*?)</v>', body or '', re.S)
        if not v: continue
        c, r = re.match(r'([A-Z]+)(\d+)', ref).groups(); k = 0
        for ch in c: k = k * 26 + ord(ch) - 64
        out.setdefault(int(r), {})[k] = ss[int(v[1])] if 't="s"' in at else v[1]
    return out

def papers(folder):
    for r in tsv('../sources.tsv'):
        p = os.path.join(folder, r['file_in_papers']); ok('checksum ' + r['file_in_papers'], os.path.exists(p) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == r['sha256_of_that_file'])
    def block(sh, start):
        o, on = {}, False
        for r in sorted(sh):
            a = str(sh[r].get(1, ''))
            if re.match(r'(19|20)\d\d', a):
                if on: o[int(a[:4])] = sh[r]
            else: on = a.startswith(start)
        return o
    want = tsv('irs_percentile_shares_1986_2023.tsv'); A, B, C = (sheet(f'{folder}/{n}') for n in ('irs_table_4_1.xlsx', 'irs_table_4_2.xlsx', 'irs_table_5.xlsx')); miss = []
    for r in want:
        y, new = int(r['tax_year']), r['table'] == 'table 4.1'; M = A if new else C; c = 6 if new else 4
        g = lambda m, name, col: float(block(m, name)[y][col])
        have = [g(M, 'Total income tax share', c), g(M, 'Adjusted gross income share', c), g(M, 'Average tax rate', c), g(B, 'Total income tax share', 3) if new else 100 - g(M, 'Total income tax share', 8), g(B, 'Adjusted gross income share', 3) if new else 100 - g(M, 'Adjusted gross income share', 8)]
        miss += [(y, a, b) for a, b in zip(have, (r['top_1_percent_share_of_income_tax'], r['top_1_percent_share_of_income'], r['average_rate_top_1_percent'], r['lower_half_share_of_income_tax'], r['lower_half_share_of_income'])) if abs(a - float(b)) > 1e-4]
    ok(f'IRS percentile tables, {len(want)} rows cell by cell', miss, [])
    t = block(A, 'Total income tax (millions'); i = block(A, 'Adjusted gross income (millions'); s = series()
    ok('2001 to 2023: the shares again from the dollar amounts', all(abs(100 * float(t[y][6]) / float(t[y][2]) - s[y]['tax1']) < .01 and abs(100 * float(i[y][6]) / float(i[y][2]) - s[y]['inc1']) < .01 for y in range(2001, 2024)))
    h = {int(v[1][:4]): v for v in sheet(f'{folder}/irs_historical_table_23.xlsx').values() if re.match(r'\d{4}(\.0)?$', str(v.get(1, ''))) and 7 in v}
    ok('top rates 1944 to 2018', [y for y in range(1944, 2019) if abs(float(re.sub(r'^\[[\d, ]+\]\s*', '', h[y][7])) - s[y]['rate']) > 1e-9], [])
    found = n = 0; low = []
    for y, c in classes().items():
        txt = re.sub(r'\D', '', read(f'{folder}/volume_{y}_pages.txt')); hit = sum(str(v) in txt for r in [[0] + c['all']] + c['rows'] for v in r[1:]); m = 3 + 3 * len(c['rows']); found += hit; n += m
        if hit < m / 2: low.append(y)
    print(f'NOTE volume pages: {found} of {n} numbers stand in the text layer digit for digit; under half in {low} (1951, 1986: some rows are sums of printed groups, and 1962 and 1970 have totals by subtraction). The rest was read from the page images.')

if __name__ == '__main__':
    if '--papers' in sys.argv: papers(sys.argv[sys.argv.index('--papers') + 1]); print('PAPERS OK: checksums, workbooks, top rates; for the scanned pages see NOTE' if not bad else f'{bad} BAD'); sys.exit(bool(bad))
    if '--check' in sys.argv: check(); print('CHECK OK' if not bad else f'{bad} BAD'); sys.exit(bool(bad))
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
