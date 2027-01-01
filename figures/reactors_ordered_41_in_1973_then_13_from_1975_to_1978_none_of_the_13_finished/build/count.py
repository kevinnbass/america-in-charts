#!/usr/bin/env python3
"""Reactors ordered in America, 1953 to 1989: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ORDERS, REASONS, LATER, PERMITS = tsv('reactors_1953_1989'), tsv('reasons_for_100_canceled_reactors'), tsv('later_licenses'), tsv('construction_permits_1970_1984')
YEARS = list(range(1953, 1990)); AGENCY = 1975
KINDS = ('demand_grew_less', 'money', 'rules', 'cheaper_alternatives', 'state_said_no', 'other')
# units and megawatts as Table E1 prints them for each year with an order
PRINTED = {1953: (1, 60), 1955: (2, 465), 1956: (1, 175), 1958: (1, 65), 1959: (1, 72), 1962: (2, 632), 1963: (5, 3018), 1965: (7, 4475), 1966: (20, 16514), 1967: (31, 26470), 1968: (16, 15167),
           1969: (7, 7203), 1970: (14, 14272), 1971: (21, 21193), 1972: (38, 41373), 1973: (41, 46975), 1974: (28, 33265), 1975: (4, 4148), 1976: (3, 3804), 1977: (4, 5040), 1978: (2, 2240)}
def year(y):
    """reactors ordered in the year: (ran, never ran)"""
    r = [x['ran'] for x in ORDERS if int(x['year_ordered']) == y]; return r.count('yes'), r.count('no')
def span(a, z): return tuple(sum(year(y)[i] for y in range(a, z + 1)) for i in (0, 1))
def cited(k): return sum(x[k] == 'x' for x in REASONS)
GROUPS = [('1953 to 1973', 1953, 1973), ('1974', 1974, 1974), ('1975 to 1978', 1975, 1978), ('1979 to 1989', 1979, 1989)]
def tables():
    T = {'1_reactors_ordered_by_year.tsv': [['year', 'ordered', 'ran', 'never_ran']] + [[y, sum(year(y)), *year(y)] for y in YEARS],
         '2_reactors_ordered_by_period.tsv': [['ordered_in', 'ordered', 'ran', 'never_ran']] + [[n, sum(span(a, z)), *span(a, z)] for n, a, z in GROUPS],
         '3_reasons_named_for_100_canceled_reactors.tsv': [['reason', 'reactors']] + [[k, cited(k)] for k in KINDS],
         '4_licensed_after_2011.tsv': [list(LATER[0])] + [list(x.values()) for x in LATER]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | {sum(year(y))} | {year(y)[0]} | {year(y)[1]} |' for y in YEARS] + [f'| {n} | {sum(span(a, z))} | {span(a, z)[0]} | {span(a, z)[1]} |' for n, a, z in GROUPS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every counted row stands on the page', [r for r in page_rows() if r not in page], [])
    sums = {y: (len(r), sum(int(x['megawatts']) for x in r)) for y in YEARS if (r := [x for x in ORDERS if int(x['year_ordered']) == y])}
    ok('reactors and megawatts of each year are those the list prints', sums == PRINTED)
    ok('reactors in the list', len(ORDERS), 249); ok('1973: the most of any year', (sum(year(1973)), max(sum(year(y)) for y in YEARS)), (41, 41))
    ok('1953 to 1973, ran and never ran', span(1953, 1973), (124, 84)); ok('1974', year(1974), (0, 28))
    ok('1975 to 1978, ran and never ran', span(AGENCY, 1978), (0, 13)); ok('years without an order after 1978', sum(sum(year(y)) == 0 for y in range(1979, 1990)), 11)
    ok('rejected by New York State among the 13', sum('New York' in x['what_became_of_it'] for x in ORDERS if int(x['year_ordered']) >= AGENCY), 2)
    ok('canceled reactors with reasons', len(REASONS), 100); ok('reasons add up to the printed totals', [cited(k) for k in KINDS], [52, 44, 38, 18, 6, 17])
    ok('rules as the only mark', [x['reactor'] for x in REASONS if [k for k in KINDS if x[k]] == ['rules']], ['Crystal River 4'])
    ok('rules marked, canceled before 1975', sum(x['rules'] == 'x' and int(x['year_canceled']) < AGENCY for x in REASONS), 5)
    ok('licensed after 2011, finished', (len(LATER), sum(x['finished'] == 'yes' for x in LATER)), (14, 2))
    ok('construction permits 1975 to 1979', sum(int(x['permits']) for x in PERMITS if 1975 <= int(x['year']) <= 1979), 48)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
