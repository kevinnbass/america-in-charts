#!/usr/bin/env python3
"""Singapore, births per woman: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
WB = tsv('births_per_woman_world_bank.tsv'); SG = 'Singapore'
S = {int(r['year']): float(r[SG]) for r in WB}
GOV = {int(r['year']): float(r['resident_births_per_woman']) for r in tsv('singapore_2024_2025_government.tsv')}
S[2025] = GOV[2025]
YEARS = sorted(S)
OTHERS = [c for c in WB[0] if c not in ('year', SG)]
AT = [1960, 1972, 1975, 1987, 1995, 2024]
def gen(rate, n=100): a = n * rate / 2; return a, a * rate / 2
def tables():
    t = {'1_singapore_births_per_woman_1960_2025.tsv': [['year', 'births_per_woman', 'source']] + [[y, f'{S[y]:.2f}', 'World Bank' if y < 2025 else 'Government of Singapore'] for y in YEARS],
         '2_singapore_and_five_others.tsv': [['country'] + AT] + [[c] + [f"{float(r[c]):.2f}" for y in AT for r in WB if int(r['year']) == y] for c in [SG] + OTHERS],
         '3_hundred_residents_and_their_descendants.tsv': [['births_per_woman', 'residents', 'children', 'grandchildren']] + [[f'{r:.2f}', 100] + [f'{x:.1f}' for x in gen(r)] for r in (2.0, .87)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1960 to 2025 is there', YEARS == list(range(1960, 2026)))
    ok('1960, 1972, 1975, 1986, 1987, 1988, 1995, 2024, 2025', [S[y] for y in (1960, 1972, 1975, 1986, 1987, 1988, 1995, 2024, 2025)], [5.76, 3.04, 2.07, 1.43, 1.62, 1.96, 1.67, .97, .87])
    ok('both sources give the same for 2024', S[2024] == GOV[2024])
    ok('last year at 2 or more', max(y for y in YEARS if S[y] >= 2), 1976)
    ok('highest since the turn of 1987', max((S[y], y) for y in YEARS if y >= 1987), (1.96, 1988))
    ok('lowest year', min(YEARS, key=S.get), 2025)
    ok('years printed in other papers lie within 0.01', all(abs(S[int(r['year'])] - float(r['births_per_woman'])) < .0101 for r in tsv('singapore_years_printed_in_other_papers.tsv')))
    ok('100 residents at 0.87', [int(x + .5) for x in gen(.87)], [44, 19])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
