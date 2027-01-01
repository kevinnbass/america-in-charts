#!/usr/bin/env python3
"""Young men and young women who said they voted: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGES = ['18 to 24 years', '25 to 44 years', '45 to 64 years', '65 years and over']
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
A = {(int(r['year']), r['age'], r['percent_who']): r for r in tsv('table_A-1_by_sex_and_age.tsv')}
def pct(y, sex, age=AGES[0], who='voted'): return float(A[y, age, who][sex])
def gap(y, age=AGES[0]): return round(pct(y, 'women', age) - pct(y, 'men', age), 1)
YEARS = sorted({k[0] for k in A if k[1] == AGES[0] and k[2] == 'voted'}); PRES = [y for y in YEARS if y % 4 == 0]; SINCE = [y for y in PRES if y >= 1972]
D = {(r['sex'], r['age']): r for r in tsv('table_1_november_2024_thousands.tsv')}
def n24(sex, col, ages=(AGES[0],)): return sum(float(D[sex, a][col]) for a in ages)
TO29 = (AGES[0],) + tuple(f'{a} years' for a in range(25, 30))
BASES = {'all people': lambda s, a: n24(s, 'people', a), 'citizens': lambda s, a: n24(s, 'citizens', a), 'citizens who answered the question on voting': lambda s, a: n24(s, 'voted', a) + n24(s, 'did_not_vote', a), 'registered': lambda s, a: n24(s, 'registered', a)}
def share(base, sex, ages=(AGES[0],)): return 100 * n24(sex, 'voted', ages) / BASES[base](sex, ages)
def more(): return n24('men', 'people') * n24('women', 'voted') / n24('women', 'people') - n24('men', 'voted')
def tables():
    T = {'1_age_18_to_24_every_presidential_election.tsv': [['year', 'men_percent', 'women_percent', 'women_minus_men_points', 'age']] + [[y, pct(y, 'men'), pct(y, 'women'), gap(y), '18 to 24' if y >= 1972 else '21 to 24 in most states'] for y in PRES],
         '2_age_18_to_24_every_midterm_election.tsv': [['year', 'men_percent', 'women_percent', 'women_minus_men_points', 'age']] + [[y, pct(y, 'men'), pct(y, 'women'), gap(y), '18 to 24' if y >= 1972 else '21 to 24 in most states'] for y in YEARS if y % 4],
         '3_every_age_1972_and_2024.tsv': [['age', 'men_1972', 'women_1972', 'men_2024', 'women_2024']] + [[a] + [pct(y, s, a) for y in (1972, 2024) for s in ('men', 'women')] for a in AGES],
         '4_november_2024_on_other_bases.tsv': [['voted_as_a_percent_of', 'men_18_to_24', 'women_18_to_24', 'men_18_to_29', 'women_18_to_29']] + [[b] + [f'{share(b, s, g):.1f}' for g in ((AGES[0],), TO29) for s in ('men', 'women')] for b in BASES]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('presidential elections since 1972', SINCE, list(range(1972, 2025, 4))); r = lambda y: (round(pct(y, 'men')), round(pct(y, 'women')))
    ok('1972, men and women 18 to 24', r(1972), (49, 50)); ok('1976', r(1976), (41, 43)); ok('2024', r(2024), (40, 47)); ok('2020, men', r(2020)[0], 46)
    ok('2020 is the young men\'s best since 1972', max((pct(y, 'men'), y) for y in SINCE[1:])[1], 2020); ok('gap 1972, 1976, 2020, 2024', [gap(y) for y in (1972, 1976, 2020, 2024)], [1.6, 2.5, 4.4, 7.0])
    ok('women ahead in every presidential election since 1972', all(gap(y) > 0 for y in SINCE), True); ok('widest gap', max((gap(y), y) for y in PRES)[1], 2024)
    ok('1976 to 2024, change for men and women', (round(pct(2024, 'men') - pct(1976, 'men'), 1), round(pct(2024, 'women') - pct(1976, 'women'), 1)), (-0.5, 4.0))
    ok('gap wider in 2024 than in 2020, and in 2008 than in 2000', (gap(2024) > gap(2020), gap(2008) > gap(2000)), (True, True))
    ok('65 and older in 2024', (round(pct(2024, 'men', AGES[3])), round(pct(2024, 'women', AGES[3]))), (72, 71))
    for b, w in {'all people': (40, 47), 'citizens': (44, 51), 'citizens who answered the question on voting': (56, 63), 'registered': (79, 85)}.items(): ok('2024, percent of ' + b, tuple(round(share(b, s)) for s in ('men', 'women')), w)
    ok('same share in both files, 2024', all(abs(share('all people', s) - pct(2024, s)) < .06 for s in ('men', 'women')), True)
    ok('more young men at the young women\'s rate, million', round(more() / 1000, 1), 1.1)
    m = {x['sex']: float(x['voted_percent_of_people']) for x in tsv('table_1a_margins_90_percent_november_2024.tsv') if x['age'] == AGES[0]}; ok('margins of 2024, 90 percent', m, {'men': 1.5, 'women': 1.7})
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
