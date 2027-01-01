#!/usr/bin/env python3
"""Jobs at clothing makers for every 100 jobs in clothing stores: makes the tables from the official rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = tsv('census_bds2023_vcn4_rows.tsv')
JOBS, PLACES = ({(int(q['year']), q['vcnaics4']): int(q[k]) for q in ROWS} for k in ('emp', 'estabs'))
YEARS = sorted({y for y, _ in JOBS}); PARTS = ('3151', '3152', '3159')
MAKERS, MAKER_PLACES = ({y: sum(d[y, c] for c in PARTS) for y in YEARS} for d in (JOBS, PLACES))
STORES, STORE_PLACES = ({y: d[y, '4481'] for y in YEARS} for d in (JOBS, PLACES))
PER100 = {y: 100 * MAKERS[y] / STORES[y] for y in YEARS}
WIDE = {y: STORES[y] + JOBS[y, '4482'] + JOBS[y, '4522'] + JOBS[y, '4541'] for y in YEARS}
THREE = {int(q['year']): (int(q['emp']), int(q['estabs'])) for q in tsv('census_bds2023_vcn3_rows.tsv')}
LABOR = {(int(q['year']), q['industry_code'][:3]): int(q['annual_avg_emplvl']) for q in tsv('bls_qcew_annual_rows.tsv')}
def labor(y): return LABOR[y, '315'], LABOR.get((y, '448'), LABOR.get((y, '458')))
def tables():
    T = {'1_jobs_every_year.tsv': [['year', 'apparel_knitting_mills_3151', 'cut_and_sew_3152', 'accessories_and_other_3159', 'clothing_makers_together', 'clothing_stores_4481', 'maker_jobs_per_100_store_jobs']] + [[y, *(JOBS[y, c] for c in PARTS), MAKERS[y], STORES[y], f'{PER100[y]:.1f}'] for y in YEARS],
         '2_workplaces_every_year.tsv': [['year', 'clothing_makers_workplaces', 'clothing_stores', 'stores_per_maker_workplace']] + [[y, MAKER_PLACES[y], STORE_PLACES[y], f'{STORE_PLACES[y] / MAKER_PLACES[y]:.1f}'] for y in YEARS],
         '3_with_shoe_department_and_online_stores.tsv': [['year', 'clothing_makers', 'clothing_stores_4481', 'shoe_stores_4482', 'department_stores_4522', 'online_and_mail_order_4541', 'all_four_kinds_of_stores', 'maker_jobs_per_100_jobs_in_all_four']] + [[y, MAKERS[y], STORES[y], JOBS[y, '4482'], JOBS[y, '4522'], JOBS[y, '4541'], WIDE[y], f'{100 * MAKERS[y] / WIDE[y]:.1f}'] for y in YEARS],
         '4_labor_department_count.tsv': [['year', 'clothing_makers_yearly_average', 'clothing_stores_yearly_average', 'maker_jobs_per_100_store_jobs', 'census_count_per_100']] + [[y, *labor(y), f'{100 * labor(y)[0] / labor(y)[1]:.1f}', f'{PER100[y]:.1f}' if y in PER100 else ''] for y in (2000, 2023, 2024)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def readme_rows(): return [f'| {y} | {MAKERS[y]:,} | {STORES[y]:,} | {PER100[y]:.1f} |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('README: the row of every year', sum(r in page for r in readme_rows()), 46)
    ok('every year from 1978 to 2023', YEARS == list(range(1978, 2024))); ok('the three parts add up to the separate Census total, jobs and workplaces, every year', all((MAKERS[y], MAKER_PLACES[y]) == THREE[y] for y in YEARS))
    ok('jobs, first and last year', [MAKERS[1978], STORES[1978], MAKERS[2023], STORES[2023]], [1239102, 753831, 65604, 1206311])
    ok('per 100', [f'{PER100[y]:.1f}' for y in (1978, 1989, 1990, 2000, 2010, 2019, 2020, 2021, 2022, 2023)], ['164.4', '103.1', '95.7', '48.3', '9.9', '6.1', '5.8', '6.2', '6.2', '5.4'])
    ok('years in which the two sides change places', [y for y in YEARS[1:] if (PER100[y] < 100) != (PER100[y - 1] < 100)], [1990]); ok('years in which it rose', [y for y in YEARS[1:] if PER100[y] > PER100[y - 1]], [1982, 1984, 1992, 1995, 2021])
    d, s = MAKERS[2023] - MAKERS[1978], STORES[2023] - STORES[1978]; ok('change of jobs', [d, s], [-1173498, 452480]); ok('in percent', [f'{100 * d / MAKERS[1978]:.1f}', f'{100 * s / STORES[1978]:.1f}'], ['-94.7', '60.0']); ok('lost by makers for one added by stores', f'{-d / s:.2f}', '2.59')
    ok('2023 with the stores of 1978', f'{100 * MAKERS[2023] / STORES[1978]:.1f}', '8.7')
    ok('workplaces', [MAKER_PLACES[1978], MAKER_PLACES[2023], STORE_PLACES[1978], STORE_PLACES[2023]], [18996, 4232, 90419, 79214]); ok('stores for one workplace of a maker', [f'{STORE_PLACES[y] / MAKER_PLACES[y]:.1f}' for y in (1978, 2023)], ['4.8', '18.7'])
    top = max(YEARS, key=STORES.get); ok('most jobs in clothing stores', [top, STORES[top], f'{100 * STORES[2023] / STORES[top] - 100:.1f}'], [2017, 1391058, '-13.3'])
    ok('2020 to 2021, percent, makers and stores', [f'{100 * q[2021] / q[2020] - 100:.1f}' for q in (MAKERS, STORES)], ['-12.1', '-18.1']); ok('1981 to 1982, makers', MAKERS[1982] - MAKERS[1981], 99939)
    ok('with shoe, department and online stores', [f'{100 * MAKERS[y] / WIDE[y]:.1f}' for y in (1978, 2023)], ['58.4', '2.7'])
    ok('Labor Department', [list(labor(y)) + [f'{100 * labor(y)[0] / labor(y)[1]:.1f}'] for y in (2000, 2023, 2024)], [[503118, 960554, '52.4'], [88313, 856108, '10.3'], [82256, 846409, '9.7']])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
