#!/usr/bin/env python3
"""Counts every number again from sources/ and writes tables/. --check compares and stops on one changed digit. Python alone."""
import csv, gzip, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(name):
    p = os.path.join(ROOT, 'sources', name); f = gzip.open(p, 'rt') if name.endswith('.gz') else open(p, encoding='utf-8')
    with f: return list(csv.DictReader(f, delimiter='\t'))
PASS = {(r['paper'], r['what']): r['words_or_number'] for r in rows('passages.tsv')}
def printed(key): return float(PASS[key].rstrip('%'))
T3, F1 = 'how_children_got_to_school_table_3', 'how_children_got_to_school_figure_1'
WB = {2009: ('22', '23'), 2017: ('01', '02'), 2022: ('18', '20'), 2025: ('04', '05')}
DATA = {y: rows(f'survey_{y}_ages_5_to_14.tsv.gz') for y in WB}
def share(y, keep=lambda r: True, w=None):
    w = w or ('WTPERFIN' if y == 2025 else 'weight'); d = [r for r in DATA[y] if keep(r)]
    return 100 * sum(float(r[w]) for r in d if r['mode'] in WB[y]) / sum(float(r[w]) for r in d), len(d)
TRIPS, TW = rows('short_trips_to_school_2022_2025.tsv'), {2022: ('18', '20'), 2025: ('18', '19', '20')}   # bicycle, walked; walk, own bike, bike share
def trips(y):
    d = [r for r in TRIPS if int(r['year']) == y]; return 100 * sum(float(r['weight']) for r in d if r['mode'] in TW[y]) / sum(float(r['weight']) for r in d), len(d)
def near17(r): return 0 <= float(r['miles']) < 1
def near09(r): return r['distance'] in ('01', '02', '03')
def error25():
    x = share(2025)[0]; return (0.8 * sum((share(2025, w=f'WTPERFIN{i}')[0] - x) ** 2 for i in range(1, 91))) ** .5
ROAD = [{k: int(v) for k, v in r.items()} for r in rows('children_killed_in_traffic.tsv')]
def tables():
    a = [['distance', 'year', 'percent_walk_or_bicycle', 'children_in_the_sample', 'who_counted']]
    for d in ('less than 1 mile', '1 to 1.99 miles', '2 or more miles'):
        for y in (1969, 2009): a.append([d, y, f"{printed((T3, f'{y} | {d} | walk or bicycle')):.1f}", '', 'published report'])
    for y, k in ((2009, near09), (2017, near17)): p, n = share(y, k); a.append(['less than 1 mile', y, f'{p:.1f}', n, 'counted here'])
    b = [['year', 'percent_walk_or_bicycle', 'children_in_the_sample', 'who_counted']]
    for y in (1969, 2009): b.append([y, f"{printed((F1, f'{y} | all distances | walk or bicycle')):.0f}", '', 'published report'])
    for y in WB: p, n = share(y); b.append([y, f'{p:.1f}', n, 'counted here'])
    c = [['year', 'on_foot', 'on_bicycles', 'in_cars_vans_pickups', 'all_children_under_13']] + [[r['year'], r['on_foot'], r['on_bicycles'], r['in_cars_vans_pickups'], r['all_children_under_13']] for r in ROAD]
    f, l = ROAD[0], ROAD[-1]
    d = [['what', 'number'], ['fall in children killed on foot, 1975 to 2024, percent', f"{100 * (1 - l['on_foot'] / f['on_foot']):.1f}"], ['children killed riding in cars, vans and pickups in 2011', next(r for r in ROAD if r['year'] == 2011)['in_cars_vans_pickups']], ['standard error of the share for 2025, points', f'{error25():.1f}']] + [[f'trips from home to school of less than a mile, {y}, walked or biked, percent ({trips(y)[1]} trips)', f'{trips(y)[0]:.1f}'] for y in (2022, 2025)]
    return {'1_walked_or_biked_by_distance.tsv': a, '2_walked_or_biked_every_distance.tsv': b, '3_children_killed_in_traffic_1975_2024.tsv': c, '4_other_numbers.tsv': d}
if __name__ == '__main__':
    bad = 0
    for n, t in tables().items():
        s = ''.join('\t'.join(map(str, r)) + '\n' for r in t); p = os.path.join(ROOT, 'tables', n)
        if '--check' in sys.argv[1:]:
            same = open(p, encoding='utf-8').read() == s; bad += not same; print('same' if same else 'CHANGED', n)
        else: open(p, 'w', encoding='utf-8').write(s); print('wrote', n)
    sys.exit(bool(bad))
