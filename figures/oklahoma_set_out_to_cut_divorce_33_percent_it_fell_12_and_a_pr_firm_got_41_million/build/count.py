#!/usr/bin/env python3
"""Writes tables/ from sources/. With --check it counts again and stops on any changed number. Python alone."""
import csv, io, os, sys, hashlib
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(os.path.join(ROOT, 'sources', n), newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
D = {r['year']: r for r in read('divorces_oklahoma_and_america.tsv')}
CPI = {r['year']: float(r['consumer_price_index_1982_84_is_100']) for r in read('price_index.tsv')}
G = [(r['receiver'], r['fiscal_year'], float(r['dollars_awarded'])) for r in read('awards_93086_by_receiver_and_year.tsv')]
LINES = read('awards_public_strategies_every_line.tsv')
TWO = [(r['receiver'], float(r['dollars_awarded'])) for r in read('usaspending_receivers_second_count.tsv')]
P = {r['what']: r['exact_words'] for r in read('passages.tsv')}
FIRM = 'PUBLIC STRATEGIES, INC.'
def fall(a, b): return 100 * (1 - float(b) / float(a))
E1, E2, US = 'oklahoma_per_1000_edition_1995_2010', 'oklahoma_per_1000_edition_1990_2021', 'america_per_1000'
goal = 100 / 3
rate_fall = fall(D['1999'][E1], D['2010'][E1])
number_fall = fall(D['1999']['oklahoma_divorces'], D['2010']['oklahoma_divorces'])
ok_00 = fall(D['2000'][E1], D['2010'][E1]); ok_00_new = fall(D['2000'][E2], D['2010'][E2]); us_00 = fall(D['2000'][US], D['2010'][US])
together = [float(x) for x in P['The table line'].split()[:2]]
nominal, real = defaultdict(float), defaultdict(float)
for n, y, v in G: nominal[n] += v; real[n] += v * CPI['2025'] / CPI[y]
rank = sorted(real, key=lambda n: -real[n]); rank_n = sorted(nominal, key=lambda n: -nominal[n])
total, total2 = sum(nominal.values()), sum(v for _, v in TWO)
assert abs(sum(float(l['dollars']) for l in LINES) - nominal[FIRM]) < .01
assert rank[0] == rank_n[0] == TWO[0][0] == FIRM
T = {}
T['1_oklahoma_goal_and_result.tsv'] = [['what', 'percent_less'],
    ['goal: divorce rate, 1999 to 2010', f'{goal:.1f}'],
    ['result: divorce rate, 1999 to 2010 (6.0 to 5.3 per 1,000 people)', f'{rate_fall:.1f}'],
    ['number of divorces, 1999 to 2010 (20,455 to 19,589)', f'{number_fall:.1f}'],
    ['Oklahoma, rate, 2000 to 2010, edition of 1995 to 2010', f'{ok_00:.1f}'],
    ['Oklahoma, rate, 2000 to 2010, edition of 1990 to 2021', f'{ok_00_new:.1f}'],
    ['America, rate, 2000 to 2010', f'{us_00:.1f}']]
T['2_still_together_after_30_months_percent.tsv'] = [['couples', 'percent'], ['offered the classes', together[0]], ['not offered the classes', together[1]]]
T['3_receivers_of_federal_marriage_and_fatherhood_awards_2008_2026.tsv'] = [['rank_in_dollars_of_2025', 'receiver', 'dollars_of_2025', 'dollars_as_awarded']] + [[i + 1, n, f'{real[n]:.0f}', f'{nominal[n]:.0f}'] for i, n in enumerate(rank)]
yr = {}
for n, y, v in G:
    if n == FIRM: yr[y] = v
T['4_public_strategies_by_fiscal_year.tsv'] = [['fiscal_year', 'dollars_as_awarded', 'dollars_of_2025']] + [[y, f'{yr[y]:.0f}', f"{yr[y] * CPI['2025'] / CPI[y]:.0f}"] for y in sorted(yr)] + [['all', f'{nominal[FIRM]:.0f}', f'{real[FIRM]:.0f}']]
T['5_two_counts.tsv'] = [['count', 'public_strategies', 'all_receivers', 'number_of_receivers'],
    ['yearly award files', f'{nominal[FIRM]:.0f}', f'{total:.0f}', len(nominal)], ['service of USAspending', f'{TWO[0][1]:.0f}', f'{total2:.0f}', len(TWO)]]
def text(rows):
    s = io.StringIO(); csv.writer(s, delimiter='\t', lineterminator='\n').writerows(rows); return s.getvalue()
def main():
    bad = 0
    if '--check' in sys.argv:
        for l in open(os.path.join(ROOT, 'MANIFEST.sha256')):
            h, n = l.split(None, 1); n = n.strip()
            if hashlib.sha256(open(os.path.join(ROOT, n), 'rb').read()).hexdigest() != h: print('CHANGED', n); bad = 1
    for n, rows in T.items():
        p = os.path.join(ROOT, 'tables', n)
        if '--check' in sys.argv:
            if open(p).read() != text(rows): print('DIFFERENT', n); bad = 1
        else: open(p, 'w').write(text(rows))
    say = (f'{goal:.1f}', f'{rate_fall:.1f}', f'{number_fall:.1f}', f'{ok_00:.1f}', f'{us_00:.1f}', together[0], together[1], f'{nominal[FIRM] / 1e6:.1f}', f'{real[FIRM] / 1e6:.1f}', f'{total / 1e9:.2f}', len(nominal), len(TWO))
    print(*say)
    if say != ('33.3', '11.7', '4.2', '10.2', '10.0', 81.5, 81.5, '41.4', '55.6', '1.93', 420, 430): print('THE NUMBERS OF THE PAGE ARE OTHERS'); bad = 1
    print('NOT OK' if bad else 'ALL OK'); sys.exit(bad)
if __name__ == '__main__': main()
