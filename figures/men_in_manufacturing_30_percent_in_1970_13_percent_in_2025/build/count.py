#!/usr/bin/env python3
"""Men who work in manufacturing, 1940 to 2025: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
D = {int(r['year']): {k: (v if k in ('year', 'kind') else int(v) if v else None) for k, v in r.items()} for r in tsv('men_and_women_by_industry.tsv')}
YEARS = sorted(D)
def share(y, sex='men', what='in_manufacturing'): return 100 * D[y][f'{sex}_{what}'] / D[y][f'{sex}_at_work']
OUT, NARROW = [{int(r['year']): float(r[k]) for r in tsv('factory_output_index.tsv') if r['months'] == '12'} for k in ('all_manufacturing_index', 'without_logging_and_printing_index')]
def month_mean():
    r = [x for x in tsv('monthly_survey_2026.tsv') if x['sex'] == 'men']; return 100 * sum(int(x['in_manufacturing_thousands']) for x in r) / sum(int(x['at_work_thousands']) for x in r), len(r)
def tables():
    T = {'1_men_in_manufacturing_1940_2025.tsv': [['year', 'men_percent', 'women_percent', 'men_in_manufacturing', 'men_at_work', 'men_in_construction_percent', 'counted_in']] + [[y, f'{share(y):.1f}', f"{share(y, 'women'):.1f}", D[y]['men_in_manufacturing'], D[y]['men_at_work'], f"{share(y, 'men', 'in_construction'):.1f}" if D[y]['men_in_construction'] else '', D[y]['kind']] for y in YEARS]}
    T['2_factory_output_1980_2025.tsv'] = [['year', 'output_2000_is_100', 'without_logging_and_printing']] + [[y, f'{100 * v / OUT[2000]:.1f}', f'{100 * NARROW[y] / NARROW[2000]:.1f}'] for y, v in OUT.items()]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('men in manufacturing, 1940, 1960, 1970, 1980, 2000, 2025', [round(share(y)) for y in (1940, 1960, 1970, 1980, 2000, 2025)], [24, 30, 30, 27, 18, 13])
    ok('1960 is the highest year of the table, 1970 the highest from age 16', (max(YEARS, key=share), max((y for y in YEARS if y > 1960), key=share)), (1960, 1970)); ok('1960 and 1970, percent', (round(share(1960), 1), round(share(1970), 1)), (30.2, 29.8)); ok('every year after 1970 is under 1970', all(share(y) < share(1970) for y in YEARS if y > 1970), True)
    ok('every yearly survey is under 1940', all(share(y) < share(1940) for y in YEARS if y > 2000), True)
    a, b = D[1970], D[2025]
    ok('more men at work, millions', round((b['men_at_work'] - a['men_at_work']) / 1e6), 39); ok('fewer men in manufacturing, millions', round((a['men_in_manufacturing'] - b['men_in_manufacturing']) / 1e6, 1), 2.9)
    ok('men at work in 1970 and 2025, millions', (round(a['men_at_work'] / 1e6, 1), round(b['men_at_work'] / 1e6, 1)), (47.6, 86.4)); ok('men in manufacturing in 1970 and 2025, millions', (round(a['men_in_manufacturing'] / 1e6, 1), round(b['men_in_manufacturing'] / 1e6, 1)), (14.2, 11.3))
    ok('women, 1970 and 2025', (round(share(1970, 'women')), round(share(2025, 'women'))), (20, 6)); ok('men in construction 1970 and 2025, millions', (round(a['men_in_construction'] / 1e6, 1), round(b['men_in_construction'] / 1e6, 1)), (4.3, 9.9))
    ok('output, 2000 against 1980, both indexes', (round(OUT[2000] / OUT[1980], 1), round(NARROW[2000] / NARROW[1980], 1)), (2.0, 2.1)); ok('output, 2025 against 2000, percent, both indexes', (round(100 * OUT[2025] / OUT[2000] - 100, 1), round(100 * NARROW[2025] / NARROW[2000] - 100, 1)), (0.6, 5.4)); ok('output, best year', max(OUT, key=OUT.get), 2007)
    m, n = month_mean(); ok('second survey, 2026, share of men and months', (round(m, 1), n), MONTHS)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
MONTHS = (12.2, 11)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
