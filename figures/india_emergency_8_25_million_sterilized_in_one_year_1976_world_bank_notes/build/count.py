#!/usr/bin/env python3
"""Sterilizations in India by year, and in the year of the Emergency's drive: makes tables/ from sources/ and tests the printed numbers.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
N = {r['what']: float(r['number']) for r in tsv('printed_numbers')}
SIDES = {int(r['year_beginning_april']): (float(r['millions_line_from_the_left']), float(r['millions_line_from_the_right'])) for r in tsv('yearly_totals_read_off_sur_2022_figure_a2')}
YEAR = {y: round(sum(v) / 2, 2) for y, v in SIDES.items()}
MEN, WOMEN, ALL = N['vasectomies_1976_77_millions'], N['tubectomies_1976_77_millions'], N['sterilizations_1976_77_millions']
def span(y): return f'{y}-{(y + 1) % 100:02d}'
def tables():
    T = {'1_sterilizations_by_year.tsv': [['april_to_march', 'millions', 'how']] + [[span(y), f'{ALL:.2f}' if y == 1976 else f'{v:.2f}', 'printed in Gwatkin 1979' if y == 1976 else 'read off the line in Sur 2022, figure A.2'] for y, v in sorted(YEAR.items())],
         '2_men_and_women_1976_77.tsv': [['who', 'millions', 'percent']] + [[a, f'{v:.2f}', f'{100 * v / ALL:.0f}'] for a, v in (('men (vasectomy)', MEN), ('women (tubectomy)', WOMEN), ('all', ALL))]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1956 to 1982 is there', sorted(YEAR) == list(range(1956, 1983)))
    ok('men and women make the total', round(MEN + WOMEN, 2), ALL); ok('men, percent', round(100 * MEN / ALL), 75)
    ok('the two readings of each year agree within 0.02 million', all(abs(a - b) < .02 for a, b in SIDES.values()))
    ok('yearly totals', [YEAR[y] for y in range(1970, 1983)], [1.33, 2.19, 3.12, 0.94, 1.35, 2.67, 8.27, 0.95, 1.48, 1.78, 2.05, 2.79, 3.98])
    ok('the chart against the printed 1976-77', f'{YEAR[1976] - ALL:.2f}', '0.02'); ok('the chart against the factsheet, 1975-76', f"{YEAR[1975] - N['sterilizations_1975_76_millions_factsheet']:.2f}", '0.03')
    ok('times the year before', f'{ALL / YEAR[1975]:.1f}', '3.1'); ok('the year after, percent of it', round(100 * YEAR[1977] / ALL), 12); ok('the highest year', max(YEAR, key=YEAR.get), 1976)
    ok('other printed numbers', [N[k] for k in ('men_taken_from_the_village_about', 'sterilizations_in_seven_months_millions_in_mcnamaras_notes', 'sterilizations_1976_77_millions_factsheet', 'reported_deaths_factsheet', 'death_claims_about', 'death_claims_examined_about', 'death_claims_paid_about')], [400, 5, 8.132, 1774, 1800, 900, 700])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
