#!/usr/bin/env python3
"""Boys in the Scouts: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def boys():
    d = {}
    for r in tsv('boys_by_age.tsv'): d.setdefault(int(r['year']), {})[int(r['age'])] = int(r['boys'])
    return d
B = boys(); LAST = max(B)
def all_boys(y, a=8, b=17): return sum(B[min(y, LAST)][k] for k in range(a, b + 1))
def series():
    """year -> (members counted as boys, percent of all boys 8 to 17, are girls still in the number)"""
    s = {}
    for r in tsv('scouts_by_program.tsv'):
        y = int(r['year']); g = r['girls_among_all_members']; n = int(r['cub_scouts']) + int(r['boy_scouts']) - int(g or 0)
        s[y] = n, 100 * n / all_boys(y), y >= 2018 and not g
    return s
def early():
    return {int(r['year']): (int(r['scouts_and_explorers']) + int(r['cub_scouts']), 100 * (int(r['scouts_and_explorers']) + int(r['cub_scouts'])) / all_boys(int(r['year']))) for r in tsv('all_three_programs_1960_1972.tsv')}
def tables():
    S = series(); t = S[1972][1]
    out = {'1_boys_in_cub_scouts_and_boy_scouts.tsv': [['year', 'members_counted_as_boys', 'boys_8_to_17', 'percent', 'note']] + [[y, n, all_boys(y), f'{p:.1f}', 'girls are still in this number' if g else ''] for y, (n, p, g) in S.items()]}
    out['2_then_and_now.tsv'] = [['what', 'number'], ['1972, one boy in', f'{100 / t:.1f}'], ['2025, one boy in, with every girl counted as a boy', f'{100 / S[2025][1]:.1f}'], ['more boys at the share of 1972, million', f'{(t / 100 * all_boys(2025) - S[2025][0]) / 1e6:.2f}']]
    out['3_with_explorers_1960_1972.tsv'] = [['year', 'cub_scouts_scouts_and_explorers', 'percent_of_boys_8_to_17']] + [[y, n, f'{p:.1f}'] for y, (n, p) in early().items()]
    out['4_census_table_with_girl_scouts.tsv'] = [['year', 'boy_scouts_all_youth_thousands', 'girl_scouts_girls_thousands']] + [list(r.values()) for r in tsv('census_statistical_abstract.tsv')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    S = series(); E = early(); near = lambda y: round(S[y][1], 1)
    ok('1972, Cub Scouts and Boy Scouts', S[1972][0], 4444686); ok('1972, percent of boys 8 to 17', near(1972), 21.1)
    ok('2025, members with the girls', S[2025][0], 834153); ok('2025, percent', near(2025), 3.8); ok('2025, one in', round(100 / S[2025][1]), 26)
    ok('2025, one in, with the boys of 2024 a year older', round(all_boys(2024, 7, 16) / S[2025][0]), 26)
    ok('2023 without the girls: boys, percent, one in', (S[2023][0], near(2023), round(100 / S[2023][1])), (790406, 3.6, 28))
    ok('2017 boys, percent, under 1 in 10', (S[2017][0], near(2017), S[2017][1] < 10), (2080024, 9.5, True)); ok('more than half of the share gone by 2017', S[2017][1] < S[1972][1] / 2, True)
    ok('more boys at the share of 1972, rounded down to 0.1 million', int((S[1972][1] / 100 * all_boys(2025) - S[2025][0]) / 1e5) / 10, 3.7)
    ok('1972 is the highest year on this count', max(S, key=lambda y: S[y][1]), 1972); ok('counted years', len(S), 21); ok('end of 2024 without the girls, percent', near(2024), 3.5); ok('end of 2019 without the girls: boys, percent, more than half of 1972 gone', (S[2019][0], near(2019), S[2019][0] < S[1972][0] / 2), (1846153, 8.4, True))
    for r in tsv('all_three_programs_1960_1972.tsv'): ok(f"{r['year']} the four parts make the printed total", sum(int(r[k]) for k in ('scouts_and_explorers', 'scouters', 'cub_scouts', 'cub_leaders')), int(r['printed_total']))
    ok('1972, Cub Scouts, Scouts and 459,283 Explorers make the printed 4,903,969', S[1972][0] + 459283 == 4903969 == E[1972][0], True)
    ok('with Explorers, lowest and highest share 1960 to 1972', (round(min(p for _, p in E.values()), 1), round(max(p for _, p in E.values()), 1)), (21.8, 23.2))
    C = {int(r['year']): int(r['boy_scouts_youth_thousands']) for r in tsv('census_statistical_abstract.tsv')}
    ok('the Census Bureau prints the same total for 1970', C[1970], round(E[1970][0] / 1000)); ok('all boys 8 to 17 in 1972 and 2024', (all_boys(1972), all_boys(2024)), (21109210, 21831140))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
