#!/usr/bin/env python3
"""Coal miners killed in the United States, 1900 to 2025: makes the tables from the rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = {int(q['year']): (int(q['miners']), int(q['fatalities'])) for q in tsv('msha_coal_fatalities_1900_2025.tsv')}
OLD = {int(q['year']): (int(q['employed']), int(q['killed'])) for q in tsv('bureau_of_mines_1916_table_2.tsv')}
SEX = {int(q['year']): (int(q['total']), int(q['male']), int(q['female'])) for q in tsv('census_coal_mine_operatives.tsv')}
RECENT = tsv('msha_coal_deaths_reported_2026.tsv')
YEARS = sorted(ROWS)
KILLED = {y: ROWS[y][1] for y in YEARS}
PER10K = {y: 1e4 * ROWS[y][1] / ROWS[y][0] for y in YEARS}
def span(a, b): return sum(KILLED[y] for y in range(a, b + 1))
PERIODS = [(1900, 1910, 'to the law of 1910'), (1911, 1940, 'full years before the law of 1941'), (1941, 1969, 'to the law of December 30, 1969'), (1970, 2025, 'after the law of 1969')]
def tables():
    run, a = 0, [['year', 'miners', 'killed', 'killed_since_1900', 'killed_per_10000_miners', 'one_miner_in']]
    for y in YEARS: run += KILLED[y]; a.append([y, ROWS[y][0], KILLED[y], run, f'{PER10K[y]:.1f}', f'{ROWS[y][0] / KILLED[y]:.0f}'])
    T = {'1_miners_and_killed_every_year.tsv': a,
         '2_killed_by_decade.tsv': [['years', 'killed', 'killed_a_year']] + [[f'{d} to {min(d + 9, 2025)}', span(d, min(d + 9, 2025)), f'{span(d, min(d + 9, 2025)) / (min(d + 9, 2025) - d + 1):.0f}'] for d in range(1900, 2026, 10)],
         '3_killed_between_the_laws.tsv': [['years', 'what', 'killed', 'percent_of_all']] + [[f'{p} to {q}', w, span(p, q), f'{100 * span(p, q) / span(1900, 2025):.1f}'] for p, q, w in PERIODS],
         '4_coal_mine_workers_by_sex.tsv': [['census', 'workers_14_and_older', 'male', 'female', 'male_in_1000']] + [[y, *SEX[y], f'{1000 * SEX[y][1] / SEX[y][0]:.1f}'] for y in sorted(SEX)],
         '5_two_federal_counts_1900_1914.tsv': [['year', 'killed_bureau_of_mines_1916', 'killed_msha_2027', 'difference']] + [[y, OLD[y][1], KILLED[y], KILLED[y] - OLD[y][1]] for y in sorted(OLD)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1900 to 2025 is there', YEARS == list(range(1900, 2026)))
    ok('killed, 1900 to 2025', span(1900, 2025), 104944)
    ok('seats in Ohio Stadium, 2014', int(tsv('ohio_stadium_2014.tsv')[0]['seats']), 104944)
    ok('most killed', max((v, y) for y, v in KILLED.items()), (3242, 1907)); ok('fewest killed', min((v, y) for y, v in KILLED.items()), (5, 2020))
    ok('highest and lowest per 10,000 miners', [f(PER10K, key=PER10K.get) for f in (max, min)], [1907, 2020])
    ok('one miner in', [round(ROWS[y][0] / KILLED[y]) for y in (1907, 2025)], [210, 7781]); ok('per 10,000', [f'{PER10K[y]:.1f}' for y in (1907, 2025)], ['47.6', '1.3'])
    ok('a day in 1907', f'{KILLED[1907] / 365:.1f}', '8.9'); ok('killed in 2025', KILLED[2025], 8)
    ok('between the laws', [span(p, q) for p, q, _ in PERIODS], [24228, 59460, 17756, 3500]); ok('to the end of 1969', [span(1900, 1969), f'{100 * span(1900, 1969) / span(1900, 2025):.1f}'], [101444, '96.7'])
    ok('years with 2,000 or more', [len([y for y in YEARS if KILLED[y] >= 2000]), *[f(y for y in YEARS if KILLED[y] >= 2000) for f in (min, max)]], [24, 1905, 1930])
    ok('1970, 1980, 1990', [ROWS[y] for y in (1970, 1980, 1990)], [(144480, 260), (253007, 133), (168625, 66)])
    ok('men and boys in 1,000 workers', [f'{1000 * SEX[y][1] / SEX[y][0]:.1f}' for y in (1910, 1920, 1930)], ['999.3', '998.0', '999.8']); ok('male and female add up', all(a == b + c for a, b, c in SEX.values()))
    ok('the count of 1916 and the table of 2027 agree, killed and miners, 1900 to 1914', all(OLD[y][1] == KILLED[y] and (OLD[y][0] == ROWS[y][0]) for y in OLD) and len(OLD) == 15)
    ok('coal deaths of 2026 listed at the year\'s end', len(RECENT), 10)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
