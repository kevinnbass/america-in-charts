#!/usr/bin/env python3
"""Counts California's default orders again and writes the two tables of this page.
  python3 build/count.py           writes tables/
  python3 build/count.py --check   writes nothing; counts again and ends with 1 when one digit or quotation has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
CAL = tsv('sources/california_table_3_12_ffy2025.tsv'); PAS = tsv('sources/passages.tsv'); N, D = 'cases_with_orders_established_line_17', 'by_default_line_48'
GROUPS = ('Very large', 'Large', 'Medium', 'Small', 'Very small')
def one(agency): return next((int(r[N]), int(r[D])) for r in CAL if r['agency'] == agency)
def pct(n, d): return f'{100 * d / n:.1f}'
STATE, LA = one('STATEWIDE'), one('Los Angeles'); REST = (STATE[0] - LA[0], STATE[1] - LA[1])
def words(key, place): return next(p['exact_words'] for p in PAS if p['key'] == key and p['place'] == place)
def t1():
    a = [('agency', 'cases_that_got_a_support_order', 'of_them_by_default', 'percent_by_default'), ('California', *map(str, STATE), pct(*STATE)), ('Los Angeles', *map(str, LA), pct(*LA)), ('All other agencies (our subtraction)', *map(str, REST), pct(*REST))]
    a += [(r['agency'], r[N], r[D], pct(int(r[N]), int(r[D]))) for r in sorted((r for r in CAL if r['group'] in GROUPS and r['agency'] != 'Los Angeles'), key=lambda r: -int(r[N]))]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def t2(): return '\n'.join('\t'.join(r) for r in [('source', 'day', 'place', 'exact_words')] + [(p['source'], p['day'], p['place'], p['exact_words']) for p in PAS]) + '\n'
TABLES = {'1_california_support_orders_by_default_ffy2025.tsv': t1, '2_what_the_laws_and_rulings_say.tsv': t2}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for g in GROUPS:
        s = [r for r in CAL if r['group'] == g]; t = next(r for r in CAL if r['group'] == f'total of group: {g}')
        ok(f'{g}: {len(s)} agencies add up to the printed total', (sum(int(r[N]) for r in s), sum(int(r[D]) for r in s)), (int(t[N]), int(t[D])))
    a = [r for r in CAL if r['group'] in GROUPS]; ok('all agencies add up to the State', (sum(int(r[N]) for r in a), sum(int(r[D]) for r in a)), STATE)
    ok('every printed percent', [r['agency'] for r in CAL if int(r[N]) and abs(float(r['printed_percent']) - 100 * int(r[D]) / int(r[N])) > .0501], [])
    ok('California', (*STATE, pct(*STATE)), (50233, 24532, '48.8')); ok('Los Angeles', (*LA, pct(*LA)), (11843, 7708, '65.1')); ok('all other agencies', (*REST, pct(*REST)), (38390, 16824, '43.8'))
    ok('June 2026 report, nine months', pct(30787, 14166), '46.0'); ok('passages', len(PAS), 17)
    for n, f in TABLES.items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as h: ok(n, h.read() == f(), True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as h: r = h.read()
    for w in ('50,233', '24,532', '48.8%', '11,843', '7,708', '65.1%', '38,390', '16,824', '43.8%', '30,787', '14,166', '46.0%'): ok(f'README has {w}', w in r, True)
    for p in PAS: p['key'] == 'france' or ok(f'README or table quotes {p["key"]} {p["place"]}', p['exact_words'] in r or p['exact_words'] in t2(), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, f in TABLES.items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check())
