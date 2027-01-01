#!/usr/bin/env python3
"""The 401(k), the spouse and the children: makes the tables from the passages and rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PASS = {r['key']: r for r in read('passages.tsv')}
def words(key): return PASS[key]['words']
def shares():
    """kinds of financial asset, percent of all financial assets of American families in 2025, largest first"""
    return sorted(((r['kind_of_financial_asset'], float(r['percent_2025'])) for r in read('fed_table_5_year_2025.tsv') if r['kind_of_financial_asset'] != 'Total'), key=lambda r: -r[1])
def holdings():
    """asset: (percent of families that have it, median dollars, mean dollars), 2025"""
    return {r['asset']: (float(r['families_percent_2025']), round(float(r['median_2025_thousands']) * 1000), round(float(r['mean_2025_thousands'].replace(',', '')) * 1000)) for r in read('fed_table_3_rows.tsv')}
CASES = [['case', 'who_was_named', 'length_of_the_last_marriage', 'what_the_other_side_had', 'who_won', 'decided'],
         ['Louisiana, a 401(k)', 'three children', 'approximately six weeks', 'the form', 'the new wife', '2011'],
         ['New York, a company profit-sharing plan', 'a son', 'nine months', 'the form, the will and a prenup', 'the widow', '1992']]
def tables():
    T = {'1_two_cases.tsv': CASES,
         '2_what_the_papers_say.tsv': [['paper', 'place', 'words']] + [[r['paper'], r['place'], r['words']] for r in PASS.values()],
         '3_financial_assets_of_families_2025.tsv': [['kind', 'percent_of_all_financial_assets']] + [[k, f'{v:.1f}'] for k, v in shares()],
         '4_families_that_have_them_2025.tsv': [['asset', 'percent_of_families', 'median_dollars', 'mean_dollars']] + [[k, *v] for k, v in holdings().items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return ['| ' + ' | '.join(r) + ' |' for r in CASES[1:]] + [f'| {k} | {v:.1f}% |' for k, v in shares()] + [f'| {k} | {p}% | ${m:,} | ${a:,} |' for k, (p, m, a) in holdings().items()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in page_rows(): ok('row on the page: ' + r[:50], r in page.splitlines())
    for k in ('la_plan', 'la_six_weeks', 'law_consent', 'law_one_year', 'la_may', 'ny_open'): ok('quotation on the page: ' + k, f'"{words(k)}"' in page)
    ok('three children', 'three children' in words('la_named')); ok('six weeks', 'six weeks' in words('la_six_weeks')); ok('nine months', words('ny_nine').startswith('Nine months'))
    s = dict(shares()); ok('kinds of asset', len(s), 10); ok('the kinds make 100 percent', round(sum(s.values())), 100); ok('retirement accounts are the largest kind', shares()[0], ('Retirement accounts', 39.547))
    h = holdings(); ok('families with retirement accounts, percent', h['Retirement accounts'][0], 54.9); ok('median in them, dollars', h['Retirement accounts'][1], 106000); ok('median in transaction accounts, dollars', h['Transaction accounts'][1], 8200)
    ok('share again from table 3, within one point', abs(h['Retirement accounts'][0] * h['Retirement accounts'][2] / (h['Any financial asset'][0] * h['Any financial asset'][2]) * 100 - s['Retirement accounts']) < 1)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
