#!/usr/bin/env python3
"""Makes the tables from the rows and passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Z = [(int(r['year']), r['bank'], int(r['disputed_as_scams']), int(r['paid_back'])) for r in rows('zelle_disputes.tsv')]
Z23 = [(r['bank'], int(r['paid_back_percent_of_disputes_2023'])) for r in rows('zelle_2023.tsv')]
FILED = [(r['who_filed'], int(r['reports'])) for r in rows('reports_fiscal_2025.tsv')]
YEARS = [(int(r['fiscal_year']), float(r['reports_millions'])) for r in rows('reports_by_year.tsv')]
WORDS = [(r['paper'], r['place'], r['words']) for r in rows('passages.tsv')]
OLD, NEW = 186, 1090
def words(start): return next((w for _, _, w in WORDS if start in w), '')
def tables():
    t1 = [['year', 'bank', 'disputed_as_scams', 'paid_back_in_full', 'percent']] + [[y, b, d, p, f'{100 * p / d:.2f}'] for y, b, d, p in Z]
    for y in (2019, 2020): d, p = (sum(r[i] for r in Z if r[0] == y) for i in (2, 3)); t1.append([y, 'The two together', d, p, f'{100 * p / d:.2f}'])
    t2 = [['bank', 'percent_paid_back_2023']] + [list(r) for r in Z23]
    s = sum(n for _, n in FILED); t3 = [['who_filed', 'reports_fiscal_2025', 'percent_of_the_sum']] + [[w, n, round(100 * n / s)] for w, n in FILED] + [['Sum of the rounded parts', s, 100]]
    t4 = [['fiscal_year', 'reports_millions']] + [list(r) for r in YEARS]
    t5 = [['account', 'interest_on_10000_dollars', 'times_the_old_account']] + [['360 Savings (old)', OLD, '1.0'], ['360 Performance Savings (new)', NEW, f'{NEW / OLD:.1f}']]
    T = {'1_zelle_disputes_2019_2020.tsv': t1, '2_zelle_paid_back_2023.tsv': t2, '3_secret_reports_by_filer_2025.tsv': t3, '4_secret_reports_by_year.tsv': t4, '5_capital_one_interest.tsv': t5}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    T = tables(); o = []
    for r in T['1_zelle_disputes_2019_2020.tsv'].splitlines()[1:]: y, b, d, p, c = r.split('\t'); o.append(f'| {y} | {b} | {int(d):,} | {int(p):,} | {c}% |')
    o += [f'| {b} | {p}% |' for b, p in Z23]
    o += [f'| {w} | {n:,} |' for w, n in FILED]
    return o + [f'| {y} | {m} million |' for y, m in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    lines = page.splitlines()
    for r in page_rows(): ok('row on the page: ' + r, r in lines)
    for b, d, p in ((b, d, p) for y, b, d, p in Z if y == 2020):
        w = words(f'{d:,}'); ok(f'{b} 2020 against the sentence of the report', (f'{d:,}' in w) and (('three transactions' in w) if p == 3 else ('did not reimburse any' in w and p == 0)))
    ok('$186 and $1,090 against the complaint', f'${OLD} in interest' in words('$10,000 on September') and f'${NEW:,} in interest' in words('1,090'))
    ok('the parts of 2025 make about 4.8 million', round(sum(n for _, n in FILED) / 1e6, 1), YEARS[-1][1])
    ok('the numbers in the finding', all(x in page for x in ('2.8 million', '25,061', '41,390', '$186', '$1,090', '464', '211')))
    ok('464 agencies, 211 people, $5,000', '464 federal' in words('464') and '211 individuals' in words('211') and '$5,000' in words('$5,000'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
