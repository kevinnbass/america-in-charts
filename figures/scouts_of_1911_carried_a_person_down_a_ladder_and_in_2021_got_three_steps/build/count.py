#!/usr/bin/env python3
"""What America trusted boys with: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LIC = {int(r['year']): r for r in tsv('licensed_at_16')}; DEAD = {int(r['year']): r for r in tsv('crash_deaths_13_to_19')}; PAS = tsv('passages')
def boys(y): return int(LIC[y]['boys_16_thousands'])
def girls(y): return int(LIC[y]['girls_16_thousands'])
def words(part): return next(p['exact_words'] for p in PAS if part in p['exact_words'])
def change(a, b): return round(100 * (b - a) / a)
def tables():
    T = {'1_then_and_now.tsv': [['source', 'place', 'exact_words', 'address']] + [[p[k] for k in ('source', 'place', 'exact_words', 'address')] for p in PAS],
         '2_licensed_at_16_by_year.tsv': [['year', 'boys_16', 'girls_16', 'boys_against_1976_percent']] + [[y, boys(y) * 1000, girls(y) * 1000, change(boys(1976), boys(y))] for y in LIC],
         '3_teenagers_killed_in_crashes_by_year.tsv': [['year', 'boys_13_to_19', 'girls_13_to_19']] + [[y, DEAD[y]['boys'], DEAD[y]['girls']] for y in DEAD]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| {y} | {boys(y) * 1000:,} | {girls(y) * 1000:,} | {int(DEAD[y]["boys"]):,} | {int(DEAD[y]["girls"]):,} |' for y in (1976, 1980, 1990, 2000, 2010, 2020, 2024)]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows on the page', [l for l in page.splitlines() if l.startswith(('| 19', '| 20')) and l.count('|') == 6], page_rows())
    ok('years of licenses', [min(LIC), max(LIC), len(LIC)], [1963, 2024, 62])
    ok('boys of 16 with a license, thousands', [boys(1976), boys(2024)], [1059, 604])
    ok('girls of 16 with a license, thousands', [girls(1976), girls(2024)], [846, 585])
    ok('highest year for boys', max(LIC, key=boys), 1976)
    ok('lowest year for boys, thousands', [min(LIC, key=boys), min(map(boys, LIC))], [2014, 509])
    ok('change for boys and girls, percent', [change(boys(1976), boys(2024)), change(girls(1976), girls(2024))], [-43, -31])
    ok('years in which boys and girls miss the printed total by more than rounding', [y for y in LIC if abs(boys(y) + girls(y) - int(LIC[y]['all_16_thousands'])) > 1], [2016])
    ok('boys killed in crashes', [int(DEAD[y]['boys']) for y in (1976, 2024)], [6826, 2106])
    ok('girls killed in crashes', [int(DEAD[y]['girls']) for y in (1976, 2024)], [2530, 785])
    for w in ('Carry a person down a ladder.', 'limited to the first 3 steps only', 'BUSY BOYS ...BETTER BOYS', 'oppressive child labor', 'prohibited for any youth.'): ok('passage and page: ' + w, w in words(w) and w in page)
    ok('there and back, miles, at least', 2 * 7, 14)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
