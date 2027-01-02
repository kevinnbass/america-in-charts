#!/usr/bin/env python3
"""Births in Poland before and after the monthly child check: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
BIRTHS = {int(r['year']): int(r['live_births']) for r in tsv('eurostat_live_births_poland_1960_2025.tsv')}
RATE = {int(r['year']): float(r['births_per_woman']) for r in tsv('eurostat_births_per_woman_poland.tsv')}
POOR = {int(r['survey_year']): float(r['percent_of_people_under_18']) for r in tsv('eurostat_children_below_poverty_line_poland.tsv')}
PLAN = {int(r['year']): {k: int(r[k]) for k in ('low', 'medium', 'high', 'very_high')} for r in tsv('statistics_poland_2014_projection_table_35.tsv')}
MONTHS = [(r['month'], float(r['live_births_thousand'])) for r in tsv('statistics_poland_monthly_births_2025_2026.tsv')]
WOMEN = {}
for r in tsv('eurostat_women_january_1_poland.tsv'):
    if r['age'] in ('25-29', '30-34'): WOMEN[int(r['year'])] = WOMEN.get(int(r['year']), 0) + int(r['women'])
def tables():
    T = {'1_births_every_year_2010_2025.tsv': [['year', 'live_births', 'change_from_the_year_before', 'births_per_woman', 'women_25_to_34_on_january_1']] + [[y, BIRTHS[y], BIRTHS[y] - BIRTHS[y - 1], RATE.get(y, ''), WOMEN.get(y, '')] for y in range(2010, 2026)],
         '2_births_against_the_2014_projection.tsv': [['year', 'live_births', 'lowest_variant', 'medium_variant', 'high_variant', 'highest_variant', 'births_minus_lowest', 'births_minus_highest']] + [[y, BIRTHS[y], p['low'], p['medium'], p['high'], p['very_high'], BIRTHS[y] - p['low'], BIRTHS[y] - p['very_high']] for y, p in sorted(PLAN.items()) if y in BIRTHS],
         '3_children_below_the_poverty_line.tsv': [['survey_year', 'percent_of_people_under_18']] + [[y, v] for y, v in sorted(POOR.items())],
         '4_latest_twelve_months.tsv': [['month', 'live_births_thousand']] + [[m, v] for m, v in MONTHS[-12:]] + [['sum', f'{sum(v for m, v in MONTHS[-12:]):.1f}']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1960 to 2025 is there', sorted(BIRTHS) == list(range(1960, 2026)))
    ok('births 2010 to 2025', [BIRTHS[y] for y in range(2010, 2026)], [413300, 388416, 386257, 369576, 375160, 369308, 382257, 401982, 388178, 374954, 355309, 331511, 305132, 272451, 251782, 238264])
    ok('fewer in 2025 than in 2015', BIRTHS[2015] - BIRTHS[2025], 131044); ok('in percent', f'{100 - 100 * BIRTHS[2025] / BIRTHS[2015]:.1f}', '35.5')
    ok('down every year after 2017', all(BIRTHS[y] < BIRTHS[y - 1] for y in range(2018, 2026))); ok('year with the fewest births since 1960', min(BIRTHS, key=BIRTHS.get), 2025)
    ok('2014 projection for 2017 and 2025, lowest and highest variant', [PLAN[y][k] for y in (2017, 2025) for k in ('low', 'very_high')], [331202, 378227, 294790, 357329])
    ok('years above the highest variant', [y for y in range(2014, 2021) if BIRTHS[y] > PLAN[y]['very_high']], [2014, 2016, 2017, 2018]); ok('2025 below the lowest variant by', PLAN[2025]['low'] - BIRTHS[2025], 56526)
    ok('the projection starts from the counted births of 2013', PLAN[2013]['medium'] == BIRTHS[2013])
    ok('births per woman 2015, 2017, 2024', [RATE[y] for y in (2015, 2017, 2024)], [1.32, 1.48, 1.14])
    ok('women 25 to 34, January 2016 and 2025', [WOMEN[2016], WOMEN[2025]], [2914647, 2138978]); ok('fewer in percent', f'{100 - 100 * WOMEN[2025] / WOMEN[2016]:.1f}', '26.6')
    ok('children below the poverty line, percent, 2015 and 2025', [POOR[2015], POOR[2025]], [22.4, 13.7])
    ok('latest twelve months, thousand', [MONTHS[-12][0], MONTHS[-1][0], f'{sum(v for m, v in MONTHS[-12:]):.1f}'], ['2025-11', '2026-10', '231.0'])
    ok('800 zloty in dollars at 3.7605 zloty', round(800 / 3.7605), 213)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
