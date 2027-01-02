#!/usr/bin/env python3
"""Takes every number out of the sentences in sources/passages.tsv and writes tables/. --check does it again and fails on one changed digit."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: P = {r['id']: r['words_in_the_source'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def n(i, pat): return [float(x) if '.' in x else int(x) for x in re.search(pat, P[i]).groups()]
JUDGES = n('R1', r'total of (\d+) judges')[0]
ALL = n('R3', r'(\d+)% of the judges allowed the female.*?(\d+)% of judges who allowed the male')
GEN = n('R4', r'^(\d+)% .*?only (\d+)%')
FAM = n('R5', r'^(\d+)% .*?the (\d+)%')
MEN = n('R6', r'context, male judges granted .*? (\d+)% .*? to (\d+)%')
WOMEN = n('R6', r'Female judges .*? (\d+)% .*? to (\d+)%')
FATHER_MORE = {'three': 3}[re.search(r'Only (\w+) percent', P['M1']).group(1)]
DIVORCE = n('M3', r'evaluated (\d+) judges')[0]
LAY = n('M4', r'awarded ([\d.]+) of a day')[0]
assert 'about half a day more' in P['M4'] and 'each week' in P['M5']
HALF = 0.5
ROWS = [('all judges', ALL), ('judges who were not family court specialists', GEN), ('family court judges', FAM), ('male judges', MEN), ('female judges', WOMEN)]
def tables():
    T = {'1_move_away_case_yes_by_parent_who_asked.tsv': [['judges', 'yes_when_the_mother_asked_percent', 'yes_when_the_father_asked_percent', 'difference_points']] + [[a, *b, b[0] - b[1]] for a, b in ROWS],
         '2_divorce_case.tsv': [['measure', 'value'], ['judges who decided the case', DIVORCE], ['gave the father more time than the mother, percent', FATHER_MORE], ['gave the mother more time or split it evenly, percent', 100 - FATHER_MORE], ['extra time for the mother, average, judges, days a week, about', HALF], ['extra time for the mother, average, laypeople, days a week', LAY], ['extra time for the mother, judges, days in 52 weeks, about', f'{HALF * 52:.0f}']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True):
        print('OK ' if got == want else 'BAD', what, got)
        if got != want: bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for a, b in ROWS: ok('row on the page: ' + a, f'| {a[0].upper() + a[1:]} | {b[0]}% | {b[1]}% | {b[0] - b[1]} |' in page)
    ok('numbers', [JUDGES, ALL, GEN, FAM, MEN, WOMEN, FATHER_MORE, DIVORCE, LAY], [355, [56, 42], [70, 48], [30, 26], [61, 43], [51, 43], 3, 372, 0.15])
    mix = [(2 * g + f) / 3 for g, f in zip(GEN, FAM)]  # two thirds generalists, one third family court judges
    ok('the two groups put together give the total within 2 points', all(abs(m - a) < 2 for m, a in zip(mix, ALL)))
    p = sum(ALL) / 200; z = (ALL[0] - ALL[1]) / 100 / (2 * p * (1 - p) / (JUDGES / 2)) ** .5
    print('   standard errors between the two shares, if the halves were equal:', round(z, 1)); ok('more than 1.96', z > 1.96)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
