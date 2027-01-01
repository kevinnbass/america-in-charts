#!/usr/bin/env python3
"""People who moved within a year, United States: makes the tables from the official files in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys, zipfile
from decimal import Decimal as D, ROUND_HALF_UP
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = ROOT + '/sources/'
def sheet(name):
    """cells of the first sheet of an .xlsx"""
    with zipfile.ZipFile(SRC + name) as z:
        words = [''.join(t.text or '' for t in s.iterfind('.//{*}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        return {c.get('r'): words[int(v)] if c.get('t') == 's' else v for c in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iterfind('.//{*}c') if (v := c.findtext('{*}v')) is not None}
def tsv(name):
    with open(SRC + name, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def one(x): return D(x).quantize(D('0.1'), ROUND_HALF_UP)
def pct(a, b): return one(D(100) * D(a) / D(b))
A, T = sheet('hst_mig_a_1.xlsx'), sheet('mig_01_2023_1yr.xlsx')
COLS = dict(people='B', movers='D', same_county='F', other_county='H', other_state='I', from_abroad='J')
def history():
    """every line of table A-1, newest first: year, version, thousands, printed percent of everybody"""
    out = []
    for r in range(9, 99):
        if f'A{r}' not in A: continue
        assert A[f'A{r}'] == A[f'A{r + 94}'], r
        y = A[f'A{r}']; v = re.search(r'\(.*\)', y)
        out.append(dict(year=int(y[:4]), version=v[0][1:-1] if v else '', n={k: int(A[f'{c}{r}']) for k, c in COLS.items()}, p={k: one(A[f'{c}{r + 94}']) for k, c in COLS.items()}))
    return out
H = history(); BY = {}
for h in H: BY.setdefault(h['year'], h)   # the first line of a year has the newest population numbers
YEARS = sorted(BY); GAPS = [y for y in range(1948, 2024) if y not in BY]
AGES = [('1 to 17', ('1 to 13 years', '14 to 17 years'), (12, 13, 14, 15)), ('18 and 19', ('18 and 19 years',), (16,)), ('20 to 24', ('20 to 24 years',), (17,)), ('25 to 34', ('25 to 34 years',), (18, 19)),
        ('35 to 44', ('35 to 44 years',), (20, 21)), ('45 to 64', ('45 to 64 years',), (22, 23, 24, 25)), ('65 and older', ('65 years and over',), (26, 27))]
def ages():
    """age, people and movers in 1948, people and movers in 2023 (thousands)"""
    old = {r['age']: r for r in tsv('p20_22_table_2_typed.tsv')}; out = []
    for name, a, b in AGES:
        n = sum(int(old[k]['people_thousands']) for k in a); s = sum(int(old[k]['same_house']) for k in a)
        out.append((name, n, n - s, sum(int(T[f'B{r}']) for r in b), sum(int(T[f'D{r}']) for r in b)))
    return out
def same_ages():
    """share of movers in 2023 if the ages had the weights of 1948"""
    g = ages(); return one(D(100) * sum(D(n) * D(m2) / D(n2) for _, n, _, n2, m2 in g) / sum(g_[1] for g_ in g))
def acs():
    t = {r['line']: r for r in tsv('acs_b07001_united_states_2018_2025.tsv')}; ys = [k for k in t['B07001_001'] if k.isdigit()]
    return [(int(y), int(t['B07001_001'][y]), int(t['B07001_001'][y]) - int(t['B07001_017'][y])) for y in ys]
def tables():
    X = {'1_people_who_moved_1948_2023.tsv': [['year', 'version', 'people_thousands', 'movers_thousands', 'moved_percent', 'same_county_percent', 'other_county_same_state_percent', 'other_state_percent', 'from_abroad_percent']] + [[h['year'], h['version'], h['n']['people'], h['n']['movers']] + [h['p'][k] for k in ('movers', 'same_county', 'other_county', 'other_state', 'from_abroad')] for h in reversed(H)],
         '2_by_age_1948_and_2023.tsv': [['age', 'people_1948_thousands', 'movers_1948_thousands', 'moved_1948_percent', 'people_2023_thousands', 'movers_2023_thousands', 'moved_2023_percent']] + [[a, n, m, pct(m, n), n2, m2, pct(m2, n2)] for a, n, m, n2, m2 in ages()],
         '3_american_community_survey_2018_2025.tsv': [['year', 'people', 'movers', 'moved_percent']] + [[y, n, m, pct(m, n)] for y, n, m in acs()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in X.items()}
def page_rows():
    o = [f"| {y} | {BY[y]['p']['movers']}% | {BY[y]['n']['movers'] * 1000:,} | {BY[y]['n']['people'] * 1000:,} | {BY[y]['p']['same_county']}% | {BY[y]['p']['other_county']}% | {BY[y]['p']['other_state']}% | {BY[y]['p']['from_abroad']}% |" if y in BY else f'| {y} | not asked | | | | | | |' for y in range(1948, 2024)]
    return o + [f'| {a} | {pct(m, n)}% | {pct(m2, n2)}% |' for a, n, m, n2, m2 in ages()] + [f'| {y} | {pct(m, n)}% | {m:,} | {n:,} |' for y, n, m in acs()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got is True else got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(ROOT + '/sources.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['file_here'].endswith(('.xlsx', '.pdf')):
                with open(SRC + r['file_here'], 'rb') as g: ok('official file ' + r['file_here'], hashlib.sha256(g.read()).hexdigest() == r['sha256_of_the_official_file'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(ROOT + '/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    rows = page_rows(); ok('rows of the three tables on the page', [l for l in page if re.match(r'\| (19|20|1 to|18 a|25|35|45|65)', l)] == rows)
    ok('years with a number', len(YEARS), 68); ok('years not asked', GAPS, [1972, 1973, 1974, 1975, 1977, 1978, 1979, 1980])
    ok('1948 and 2023, percent', [str(BY[y]['p']['movers']) for y in (1948, 2023)], ['20.2', '7.8'])
    ok('1948 and 2023, movers and people, thousands', [(BY[y]['n']['movers'], BY[y]['n']['people']) for y in (1948, 2023)], [(28672, 141698), (25624, 327167)])
    ok('every printed percent follows from the thousands', all(abs(pct(h['n'][k], h['n']['people']) - h['p'][k]) <= D('0.1') for h in H for k in COLS if k != 'people'))
    ok('highest and lowest year', [max(YEARS, key=lambda y: BY[y]['p']['movers']), min(YEARS, key=lambda y: BY[y]['p']['movers'])], [1951, 2023])
    t = tsv('p20_22_table_2_typed.tsv'); num = [[int(v) for v in list(r.values())[1:]] for r in t]
    ok('typed table of 1948: every row adds up, within 2 thousand', all(abs(r[0] - sum(r[1:])) <= 2 for r in num)); ok('typed table of 1948: every column adds up, within 2 thousand', all(abs(num[0][i] - sum(r[i] for r in num[1:])) <= 2 for i in range(5)))
    ok('1948 in both papers', [num[0][0], num[0][0] - num[0][1]], [141698, 28672])
    ok('ages of 2023 add up to everybody, within 3 thousand', abs(sum(g[3] for g in ages()) - int(T['B7'])) <= 3 and abs(sum(g[4] for g in ages()) - int(T['D7'])) <= 3)
    ok('by age, 1948 and 2023', [[str(pct(m, n)), str(pct(m2, n2))] for _, n, m, n2, m2 in ages()], [['19.8', '7.4'], ['28.6', '8.9'], ['36.3', '18.1'], ['27.9', '15.0'], ['17.8', '7.5'], ['12.1', '5.0'], ['11.6', '2.8']])
    ok('2023 with the ages of 1948, percent', str(same_ages()), '8.8')
    ok('other survey, percent', [str(pct(m, n)) for _, n, m in acs()], ['14.0', '13.7', '12.8', '12.6', '12.1', '11.8', '11.6'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--rows' in sys.argv: print('\n'.join(page_rows())); sys.exit()
    os.makedirs(ROOT + '/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
