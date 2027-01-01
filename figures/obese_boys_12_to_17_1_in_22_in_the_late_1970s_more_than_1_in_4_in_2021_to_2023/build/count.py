#!/usr/bin/env python3
"""Boys aged 12 to 17 who are obese: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SURVEYS = ['1976-1980', '1988-1994', '1999-2002', '2003-2006', '2007-2010', '2011-2014', '2017-March 2020', 'Aug 2021-Aug 2023']
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def share(sex='boys', age='12-17', col='percent_obese'): return {r['survey']: float(r[col]) for r in tsv('americas_children_2025_table_health5.tsv') if (r['sex'], r['age']) == (sex, age)}
def goals(): return [(r['set_in'], float(r['goal_percent']), int(r['for_year'])) for r in tsv('federal_goals_for_childhood_obesity.tsv')]
def tables():
    b, g, e, f = share(), share('girls'), share(col='standard_error'), share('girls', col='standard_error'); c, d = share(age='6-11'), share('girls', '6-11')
    T = {'1_boys_and_girls_12_to_17_who_are_obese.tsv': [['survey', 'boys_percent', 'boys_margin_95_percent', 'girls_percent', 'girls_margin_95_percent']] + [[s, b[s], f'{1.96 * e[s]:.1f}', g[s], f'{1.96 * f[s]:.1f}'] for s in SURVEYS],
         '2_boys_and_girls_6_to_11_who_are_obese.tsv': [['survey', 'boys_percent', 'girls_percent']] + [[s, c[s], d[s]] for s in SURVEYS]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    b, g = share(), share('girls'); first, last = SURVEYS[0], SURVEYS[-1]
    ok('all eight surveys are there, boys and girls', (list(b), list(g)), (SURVEYS, SURVEYS))
    ok('boys, late 1970s and 2021 to 2023', (b[first], b[last]), (4.5, 26.8)); ok('late 1970s is 1 in', round(100 / b[first]), 22); ok('2021 to 2023 is more than 1 in 4', b[last] > 25, True)
    ok('boys 2007 to 2010, and 2011 to 2014', (b['2007-2010'], b['2011-2014']), (20.1, 20.1)); ok('then', (round(b['2017-March 2020']), round(b[last])), (23, 27))
    ok('girls, late 1970s and 2021 to 2023', (round(g[first]), round(g[last])), (5, 19)); ok('2011 to 2014, boys and girls within 3 points', abs(b['2011-2014'] - g['2011-2014']) < 3, True)
    e, f = share(col='standard_error'), share('girls', col='standard_error'); z = (b[last] - g[last]) / (e[last] ** 2 + f[last] ** 2) ** .5; ok('boys against girls in 2021 to 2023 is more than chance (z over 1.96)', z > 1.96, True)
    ok('no survey of boys is lower than the one before it', all(b[x] <= b[y] for x, y in zip(SURVEYS, SURVEYS[1:])), True)
    G = goals(); ok('goals', G, [('2000', 5.0, 2010), ('2010', 5.0, 2030), ('not stated on the page', 15.5, 2030)]); ok('15.5 against 5, times', round(G[2][1] / G[0][1]), 3)
    r = {(x['survey'], x['ages']): float(x['percent_obese']) for x in tsv('earlier_surveys_boys.tsv')}; ok('1966 to 1970, boys 12 to 17, same share as the late 1970s', r[('1966-1970', '12-17')], b[first]); ok('ages 12 to 19 in the newest survey, other table, within 1 point', abs(r[(last, '12-19')] - b[last]) < 1, True)
    ok('a boy of 12 in 2000 is, in January 2027, at most', 2027 - (2000 - 12), 39)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
