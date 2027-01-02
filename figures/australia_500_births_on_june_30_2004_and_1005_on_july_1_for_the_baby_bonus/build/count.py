#!/usr/bin/env python3
"""Births around Australia's baby bonus: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, datetime, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = tsv('daily_births_2004.tsv')
READ = {r['day']: int(r['read_off_the_chart']) for r in ROWS}
PRINTED = {r['day']: int(r['printed_in_the_study']) for r in ROWS if r['printed_in_the_study']}
DAYS = {d: PRINTED.get(d, v) for d, v in READ.items()}
MOVED = {(r['change'][:4], int(r['days_before_and_after'])): (int(r['births_moved']), int(r['share_of_births_percent'])) for r in tsv('births_moved.tsv')}
WOMAN = {int(r['year']): float(r['births_per_woman']) for r in tsv('births_per_woman.tsv')}
def weekday(d): return datetime.date.fromisoformat(d).strftime('%A')
def span(a, b, s=None): return sum(v for d, v in (s or DAYS).items() if a <= d <= b)
def tables():
    T = {'1_births_a_day_2004.tsv': [['day', 'weekday', 'births', 'how_known']] + [[d, weekday(d), v, 'printed in the study' if d in PRINTED else "read off the study's chart"] for d, v in DAYS.items()],
         '2_births_moved.tsv': [['year', 'days_before_and_after_july_1', 'births_moved_estimate', 'share_of_births_percent']] + [[y, n, *v] for (y, n), v in MOVED.items()],
         '3_births_per_woman.tsv': [['year', 'births_per_woman', 'change_from_the_year_before']] + [[y, f'{v:.3f}', f'{v - WOMAN[y - 1]:+.3f}' if y - 1 in WOMAN else ''] for y, v in WOMAN.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    first = datetime.date(2004, 6, 3); ok('all 56 days from June 3 to July 28', list(DAYS) == [str(first + datetime.timedelta(i)) for i in range(56)])
    ok('weekdays', all(r['weekday'] == weekday(r['day']) for r in ROWS)); ok('June 30 and July 1 were', [weekday('2004-06-30'), weekday('2004-07-01')], ['Wednesday', 'Thursday'])
    ok('printed days', PRINTED, {'2004-06-30': 500, '2004-07-01': 1005, '2004-07-02': 928}); ok('times as many', f'{1005 / 500:.2f}', '2.01')
    ok('chart reading, off by at most 4 on the printed days', max(abs(READ[d] - v) for d, v in PRINTED.items()) <= 4)
    ok('chart reading, last week of June (printed 3,978) and first week of July (printed 5,367), off by at most 10', [abs(span(a, b, READ) - p) <= 10 for a, b, p in (('2004-06-24', '2004-06-30', 3978), ('2004-07-01', '2004-07-07', 5367))], [True, True])
    ok('highest day', max(DAYS, key=DAYS.get), '2004-07-01'); ok('a third more in the first week of July, percent', round(100 * 5367 / 3978 - 100), 35)
    ok('births moved, 28 days', [MOVED['2004', 28], MOVED['2006', 28]], [(1170, 6), (687, 4)])
    ok('the same from the coefficients, days x coefficient / 2', [round(28 * c / 2) for c in (83.602, 49.055)], [1170, 687])
    ok('births per woman, 2003, 2004, 2008, 2013, 2024, 2025', [WOMAN[y] for y in (2003, 2004, 2008, 2013, 2024, 2025)], [1.748, 1.768, 1.984, 1.855, 1.481, 1.497])
    ok('every year from 1995 to 2025', sorted(WOMAN) == list(range(1995, 2026))); ok('highest year', max(WOMAN, key=WOMAN.get), 2008); ok('lowest year', min(WOMAN, key=WOMAN.get), 2024)
    ok('up in each year from 2004 to 2008', all(WOMAN[y] > WOMAN[y - 1] for y in range(2004, 2009))); ok('down in each year from 2009 to 2013', all(WOMAN[y] < WOMAN[y - 1] for y in range(2009, 2014)))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
