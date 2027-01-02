#!/usr/bin/env python3
"""Women in every 100 workers of a job, 1970 and 2025: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
A = {q['occupation']: (int(q['men']), int(q['women']), int(q['both_sexes']), q['printed_page']) for q in tsv('census_1970_table_1.tsv')}
B = {q['occupation']: {k: int(v) for k, v in q.items() if k != 'occupation'} for q in tsv('census_survey_2025_B24114_B24115_B24116.tsv')}
C = {q['occupation']: (int(q['men']), int(q['women']), int(q['person_months_in_the_sample'])) for q in tsv('second_survey_dec2025_nov2026.tsv')}
# name on the page: (lines of 1970, lines of 2025)
JOBS = {'Veterinarians': (['Veterinarians'], ['Veterinarians']), 'Pharmacists': (['Pharmacists'], ['Pharmacists']), 'Lawyers': (['Lawyers'], ['Lawyers']),
 'Doctors': (['Physicians, medical and osteopathic'], ['Emergency medicine physicians', 'Radiologists', 'Other physicians', 'Surgeons']), 'Dentists': (['Dentists'], ['Dentists']),
 'Carpenters': (['Carpenters'], ['Carpenters']), 'Electricians': (['Electricians'], ['Electricians']), 'Plumbers': (['Plumbers and pipe fitters'], ['Plumbers, pipefitters, and steamfitters']),
 'Power linemen': (['Electric power linemen and cablemen'], ['Electrical power-line installers and repairers']), 'Bricklayers': (['Brickmasons and stonemasons'], ['Brickmasons, blockmasons, and stonemasons'])}
OFFICE, TRADES = list(JOBS)[:5], list(JOBS)[5:]
OTHER = {'Optometrists': (['Optometrists'], ['Optometrists']), 'Painters and paperhangers': (['Painters, construction and maintenance', 'Paperhangers'], ['Painters and paperhangers']),
 'Carpet, floor and tile layers': (['Carpet installers', 'Floor layers, except tile setters', 'Tile setters'], ['Carpet, floor, and tile installers and finishers']),
 'Structural metal workers': (['Structural metal craftsmen'], ['Structural iron and steel workers']), 'Cement and concrete finishers': (['Cement and concrete finishers'], ['Cement masons, concrete finishers, and terrazzo workers']),
 'Roofers': (['Roofers and slaters'], ['Roofers']), 'Glaziers': (['Glaziers'], ['Glaziers']), 'Plasterers': (['Plasterers'], ['Plasterers and stucco masons']),
 'Letter carriers': (['Mail carriers, post office'], ['Postal service mail carriers']),
 'Preschool and kindergarten teachers': (['Prekindergarten and kindergarten (teachers)'], ['Preschool and kindergarten teachers'])}
ALL = {**JOBS, **OTHER}
def heads(j, y):
    o, n = ALL[j]
    return (sum(A[k][0] for k in o), sum(A[k][1] for k in o)) if y == 1970 else (sum(B[k]['men'] for k in n), sum(B[k]['women'] for k in n))
def women(j, y): m, w = heads(j, y); return 100 * w / (m + w)
def together(names, y): return tuple(sum(heads(j, y)[i] for j in names) for i in (0, 1))
def margin(j):
    """90 percent margin of the share in 2025, in points, by the Census Bureau's formula for a proportion"""
    q = [B[k] for k in ALL[j][1]]; a, w = sum(x['all'] for x in q), sum(x['women'] for x in q); p = w / a
    ma, mw = sum(x['all_margin_90'] ** 2 for x in q), sum(x['women_margin_90'] ** 2 for x in q); d = mw - p * p * ma
    return 100 * (d if d > 0 else mw + p * p * ma) ** .5 / a
def tables():
    line = lambda j: [j, *heads(j, 1970), f'{women(j, 1970):.1f}', *heads(j, 2025), f'{women(j, 2025):.1f}', f'{margin(j):.1f}']
    h = ['job', 'men_1970', 'women_1970', 'women_in_100_1970', 'men_2025', 'women_2025', 'women_in_100_2025', 'margin_90_points_2025']
    t = {'1_ten_jobs_1970_and_2025.tsv': [h] + [line(j) for j in JOBS], '2_other_jobs_1970_and_2025.tsv': [h] + [line(j) for j in OTHER],
         '3_second_survey_women_in_100.tsv': [['job', 'census_survey_2025', 'second_survey_dec2025_nov2026', 'person_months_in_the_sample']] + [[j, f'{women(j, 2025):.1f}', f'{100 * C[j][1] / (C[j][0] + C[j][1]):.1f}', C[j][2]] for j in C]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('1970: men and women add up to both sexes in every row', all(m + w == b for m, w, b, _ in A.values())); ok('2025: the same', all(q['men'] + q['women'] == q['all'] for q in B.values()))
    ok('women in 100, 1970', [f'{women(j, 1970):.1f}' for j in JOBS], ['5.7', '12.0', '4.8', '9.0', '3.0', '1.3', '1.8', '1.0', '1.2', '1.3'])
    ok('women in 100, 2025', [f'{women(j, 2025):.1f}' for j in JOBS], ['66.3', '60.6', '42.1', '41.2', '39.0', '2.8', '2.6', '2.1', '1.6', '1.4'])
    ok('the whole numbers of the cards', [(round(women(j, 1970)), round(women(j, 2025))) for j in JOBS], [(6, 66), (12, 61), (5, 42), (9, 41), (3, 39), (1, 3), (2, 3), (1, 2), (1, 2), (1, 1)])
    ok('five trades together, men and women, 2025', together(TRADES, 2025), (2926679, 74284)); ok('the same, 1970', together(TRADES, 1970), (2081789, 28802))
    ok('five trades, women in 100', [f'{100 * w / (m + w):.1f}' for m, w in (together(TRADES, 1970), together(TRADES, 2025))], ['1.4', '2.5'])
    ok('men in 100 plumbers, 2025', f'{100 - women("Plumbers", 2025):.1f}', '97.9'); ok('women plumbers', [heads('Plumbers', y)[1] for y in (1970, 2025)], [4142, 13531])
    k = 'Preschool and kindergarten teachers'; ok('men in 100 preschool and kindergarten teachers', [f'{100 - women(k, y):.1f}' for y in (1970, 2025)], ['1.8', '2.6'])
    k = 'Painters and paperhangers'; ok('women in 100 painters and paperhangers', [f'{women(k, y):.1f}' for y in (1970, 2025)], ['4.0', '10.6'])
    ok('women in 100 letter carriers', [f'{women("Letter carriers", y):.1f}' for y in (1970, 2025)], ['7.9', '37.2'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
