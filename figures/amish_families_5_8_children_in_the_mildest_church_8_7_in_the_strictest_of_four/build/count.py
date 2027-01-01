#!/usr/bin/env python3
"""Children by Amish church: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def churches(): return {r['church']: (float(r['live_births_per_wife']), int(r['completed_families']), r['on_the_chart'] == 'yes') for r in tsv('four_churches.tsv')}
def farm(): return {r['old_order_families']: (float(r['live_births_per_wife']), int(r['families'])) for r in tsv('old_order_farm_and_no_farm.tsv')}
def y1988(): return {r['church']: float(r['children_per_family']) for r in tsv('directory_of_1988.tsv')}
def model(): return {r['what']: float(r['value']) for r in tsv('model_5706_homes.tsv')}
def men(): return {r['church']: 100 * int(r['farm']) / int(r['with_an_occupation']) for r in tsv('men_who_farm_directory_of_2025.tsv')}
def mean(*names):
    c = churches(); return sum(c[n][0] * c[n][1] for n in names) / sum(c[n][1] for n in names)
def tables():
    c, f, o, m = churches(), farm(), y1988(), men()
    t = {'1_children_by_church.tsv': [['church', 'children_born_per_wife', 'families', 'on_the_chart', 'directory_of_1988', 'percent_of_men_who_farm_2025']] + [[k, v[0], v[1], 'yes' if v[2] else 'no', o.get(k, ''), f'{m[k]:.1f}' if k in m else ''] for k, v in c.items()]}
    t['2_farm_families.tsv'] = [['families', 'children_born_per_wife', 'number']] + [['Old Order, no farm', *f['no farm']], ['Old Order, farm', *f['farm']], ['Dan church, all', *c['Dan church'][:2]]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    c, f, o, m, d = churches(), farm(), y1988(), men(), model(); four = [v for v in c.values() if v[2]]
    ok('children, mildest to strictest', [v[0] for v in four], [5.76, 6.09, 7.79, 8.68]); ok('as printed in the post', [f'{v[0]:.1f}' for v in four], ['5.8', '6.1', '7.8', '8.7'])
    ok('families', [v[1] for v in four], [263, 2247, 314, 71]); ok('each church above the milder one', four == sorted(four), True)
    ok('Swartzentruber not on the chart', c['Swartzentruber'], (10.42, 164, False))
    ok('Old Order farm, no farm', (f['farm'][0], f['no farm'][0]), (6.89, 5.91)); ok('Dan church above Old Order farm families', c['Dan church'][0] > f['farm'][0], True)
    ok('directory of 1988', list(o.values()), [4.8, 5.2, 6.3])
    ok('5,706 homes, stricter church', (d['households'], d['stricter church, ratio of births']), (5706, 1.302))
    ok('our own ratio from table 1, two stricter over two milder churches', round(mean('Dan church', 'Hostetler') / mean('New Order', 'Old Order'), 2), 1.31)
    ok('men who farm, percent', {k: round(v, 1) for k, v in m.items()}, {'New Order': 27.3, 'Old Order': 10.6, 'Dan church': 9.4})
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
