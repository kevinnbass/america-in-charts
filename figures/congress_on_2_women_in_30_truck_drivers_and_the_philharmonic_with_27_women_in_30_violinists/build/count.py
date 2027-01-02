#!/usr/bin/env python3
"""Makes the three tables from sources/ and tests the numbers on the card.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
NUM = {r['key']: float(r['value']) for r in tsv('sources/numbers')}; SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/quotations')
N = {k: int(v) for k, v in NUM.items() if v == int(v)}
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
ACS = {(r['year'], r['who']): int(r['workers']) for r in tsv('sources/acs_truck_drivers')}
TRUCK_WOMEN = round(NUM['law_truck_women'] * 30 / 100)
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    a = [['group', 'all', 'women', 'men', 'women_percent', 'men_percent']]
    for g, w, m in (('New York Philharmonic, 2022', N['women'], N['men']), ('its violinists, 2022', N['violinists_women'], N['violinists'] - N['violinists_women'])):
        a.append([g, w + m, w, m, f'{100 * w / (w + m):.1f}', f'{100 * m / (w + m):.1f}'])
    b = [['who_counted', 'year', 'all', 'men', 'women', 'women_percent', 'women_in_30'], ['Congress, Public Law 117-58', 2021, '-', '-', '-', NUM['law_truck_women'], f"{NUM['law_truck_women'] * .3:.1f}"]]
    for y in ('2022', '2025'):
        t, m, w = (ACS[y, x] for x in ('all', 'men', 'women')); b.append(['Census Bureau, driver/sales workers and truck drivers', y, t, m, w, f'{100 * w / t:.1f}', f'{30 * w / t:.1f}'])
    c = [['date', 'who', 'what_it_is_about', 'exact_words', 'address']] + [[q['date'], q['who'], q['what_it_is_about'], q['exact_words'], SRC[q['source_key']]['address']] for q in QUO]
    return {'1_orchestra_2022': text(a), '2_truck_drivers': text(b), '3_quotations': text(c)}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('women and men in the orchestra', (N['women'], N['men'], N['women'] + N['men']), (45, 44, 89))
    ok('violinists, women, men', (N['violinists'], N['violinists_women'], N['violinists'] - N['violinists_women']), (30, 27, 3))
    ok('women among 30 truck drivers, from 6.6 percent', (NUM['law_truck_women'], TRUCK_WOMEN), (6.6, 2))
    for y, w in (('2022', 301575), ('2025', 337948)):
        ok(f'men and women add up, {y}', ACS[y, 'men'] + ACS[y, 'women'], ACS[y, 'all']); ok(f'women, {y}', ACS[y, 'women'], w)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
