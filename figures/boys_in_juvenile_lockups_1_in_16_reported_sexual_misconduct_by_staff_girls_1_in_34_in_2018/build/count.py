#!/usr/bin/env python3
"""Sexual misconduct by staff in juvenile facilities: makes the tables from sources/rows.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the text and cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows():
    with open(f'{ROOT}/sources/rows.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
V = {(r['survey'], r['what'], r['who']): (float(r['percent']), float(r['standard_error'])) for r in rows()}
def pct(s, what, who): return V[s, what, who][0]
def margin(s, what, who):
    """95 percent margin as the Bureau works it out: 1.96 standard errors to each side"""
    p, e = V[s, what, who]; return p - 1.96 * e, p + 1.96 * e
def one_in(p): return 100 / p
WHO = ('boys', 'girls', 'all')
KINDS = ['Any sexual victimization', 'By another youth, with force or coercion', 'Staff sexual misconduct', 'Staff, force or coercion reported', 'Staff, no force or coercion reported']
ROUNDS = ['2008-09', '2012', '2018']
SEX = ['Only female staff', 'Only male staff', 'Both']
END = ['Discharged, terminated or contract not renewed', 'Any legal action', 'Arrested or referred to a law enforcement agency', 'Referred for prosecution or indicted', 'Convicted, pled guilty, sentenced or fined', 'Resigned before the investigation was completed', 'Demoted, given lesser duties or suspended', 'Reprimanded or disciplined']
def tables():
    f = lambda x: f'{x:.1f}'
    def line(s, k, w): a, b = margin(s, k, w); return [f(pct(s, k, w)), f(a), f(b)]
    T = {'1_by_sex_2018.tsv': [['kind'] + [f'{w}_{c}' for w in WHO for c in ('percent', 'from', 'to')]] + [[k] + [x for w in WHO for x in line('2018', k, w)] for k in KINDS],
         '2_staff_sexual_misconduct_every_round.tsv': [['round', 'boys_percent', 'boys_from', 'boys_to', 'boys_one_in', 'girls_percent', 'girls_from', 'girls_to', 'girls_one_in', 'times']] +
         [[s] + line(s, KINDS[2], 'boys') + [f(one_in(pct(s, KINDS[2], 'boys')))] + line(s, KINDS[2], 'girls') + [f(one_in(pct(s, KINDS[2], 'girls'))), f(pct(s, KINDS[2], 'boys') / pct(s, KINDS[2], 'girls'))] for s in ROUNDS],
         '3_who_the_staff_were_2018.tsv': [['staff_in_the_most_serious_incident', 'percent', 'from', 'to']] + [[k] + line('2018 incidents', k, 'all') for k in SEX],
         '4_what_followed_in_confirmed_cases_2019_2022.tsv': [['outcome', 'percent', 'from', 'to']] + [[k] + line('2019-2022 confirmed', k, 'all') for k in END]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    b = lambda s, k, w: '{:.1f}% ({:.1f} to {:.1f})'.format(pct(s, k, w), *margin(s, k, w))
    o = [f'| {k} | {b("2018", k, "boys")} | {b("2018", k, "girls")} |' for k in KINDS]
    o += [f'| {s} | {b(s, KINDS[2], "boys")} | 1 in {int(one_in(pct(s, KINDS[2], "boys")))} | {b(s, KINDS[2], "girls")} | 1 in {int(one_in(pct(s, KINDS[2], "girls")))} |' for s in ROUNDS]
    o += [f'| {k} | {b("2018 incidents", k, "all")} |' for k in SEX]
    return o + [f'| {k} | {b("2019-2022 confirmed", k, "all")} |' for k in END]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = set(f.read().splitlines())
    ok('rows on the page', [r for r in page_rows() if r not in page], [])
    S = KINDS[2]; B, G = pct('2018', S, 'boys'), pct('2018', S, 'girls')
    ok('2018, staff: boys, girls', [B, G], [6.1, 2.9])
    ok('1 in N, cut to the whole number', [int(one_in(B)), int(one_in(G))], [16, 34])
    ok('boys against girls, times', round(B / G, 1), 2.1)
    ok('the two margins do not touch', margin('2018', S, 'boys')[0] > margin('2018', S, 'girls')[1])
    ok('boys above girls in all three rounds', all(pct(s, S, 'boys') > pct(s, S, 'girls') for s in ROUNDS))
    ok('boys, three rounds', [pct(s, S, 'boys') for s in ROUNDS], [10.8, 8.2, 6.1])
    ok('share of the boys without a report of force, percent', round(100 * pct('2018', KINDS[4], 'boys') / B), 67)
    ok('by other youths girls are higher', pct('2018', KINDS[1], 'girls') > pct('2018', KINDS[1], 'boys'))
    m = [pct('2018 first time', k, 'all') for k in ('During first 24 hours', 'During first week, not first 24 hours', 'During first month, not first week')]
    ok('first time within the first month, percent', round(sum(m), 1), 46.8)
    ok('who the staff were: three parts add up', round(sum(pct('2018 incidents', k, 'all') for k in SEX), 1), 100.0)
    ok('only female staff, percent', round(pct('2018 incidents', SEX[0], 'all')), 91)
    ok('confirmed cases: lost the job, police, prosecution, convicted', [pct('2019-2022 confirmed', END[i], 'all') for i in (0, 2, 3, 4)], [60.5, 42.3, 26.8, 6.3])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    if '--rows' in sys.argv: print('\n'.join(page_rows()))
