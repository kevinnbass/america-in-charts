#!/usr/bin/env python3
"""American height among 200 countries: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); YEARS = list(range(1896, 1997)); US = 'United States'
# Europe as the United Nations draws it (codes that are in the file)
EUROPE = set('ALB AND AUT BEL BGR BIH BLR CHE CZE DEU DNK ESP EST FIN FRA GBR GRC HRV HUN IRL ISL ITA LTU LUX LVA MDA MKD MLT MNE NLD NOR POL PRT ROU RUS SRB SVK SVN SWE UKR'.split())
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def heights(who):
    R = tsv(f'height_{who}_200_countries_born_1896_to_1996_cm.tsv'); return {q['country']: {y: float(q[str(y)]) for y in YEARS} for q in R}, {q['country']: q['code'] for q in R}
MEN, CODE = heights('men'); WOMEN, _ = heights('women'); KOMLOS = tsv('komlos_2025_table_2_men.tsv')
def taller(D, y, c=US): return [k for k in D if D[k][y] > D[c][y]]
def rank(D, y, c=US): return 1 + len(taller(D, y, c))
def europe(y): return sum(CODE[k] in EUROPE for k in taller(MEN, y))
def feet(cm): t = round(cm / 2.54, 1); return f'{int(t // 12)} ft {t % 12:.1f} in'
def tables():
    T = {'1_american_men_and_women_every_birth_year.tsv': [['born', 'men_cm', 'men_feet_inches', 'men_rank_of_200', 'european_countries_with_taller_men', 'women_cm', 'women_feet_inches', 'women_rank_of_200']] + [[y, f'{MEN[US][y]:.2f}', feet(MEN[US][y]), rank(MEN, y), europe(y), f'{WOMEN[US][y]:.2f}', feet(WOMEN[US][y]), rank(WOMEN, y)] for y in YEARS],
         '2_men_200_countries.tsv': [['rank_born_1996', 'country', 'cm_born_1996', 'feet_inches_born_1996', 'rank_born_1896', 'cm_born_1896', 'feet_inches_born_1896', 'gain_cm_1896_to_1996', 'cm_born_1952', 'cm_born_1978']] + [[rank(MEN, 1996, c), c, f'{MEN[c][1996]:.2f}', feet(MEN[c][1996]), rank(MEN, 1896, c), f'{MEN[c][1896]:.2f}', feet(MEN[c][1896]), f'{MEN[c][1996] - MEN[c][1896]:.1f}', f'{MEN[c][1952]:.2f}', f'{MEN[c][1978]:.2f}'] for c in sorted(MEN, key=lambda c: -MEN[c][1996])],
         '3_men_born_in_america_komlos_2025.tsv': [['group', 'born_from', 'born_until', 'change_cm', 'change_inches', 'standard_error_cm']] + [[q['group'], q['born_from'], q['born_until'], q['change_cm'], f"{float(q['change_cm']) / 2.54:.2f}", q['standard_error']] for q in KOMLOS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('countries, men and women', [len(MEN), len(WOMEN)], [200, 200])
    ok('rank of American men by ten years', [rank(MEN, y) for y in range(1896, 1997, 10)], [3, 4, 4, 5, 5, 6, 11, 21, 30, 33, 37])
    ok('taller in 1896', sorted(taller(MEN, 1896)), ['Norway', 'Sweden'])
    ok('European countries with taller men, 1896, 1952, 1996', [europe(y) for y in (1896, 1952, 1996)], [2, 7, 32])
    ok('taller in 1996, outside Europe', sorted(c for c in taller(MEN, 1996) if CODE[c] not in EUROPE), ['Australia', 'Canada', 'French Polynesia', 'New Zealand'])
    ok('American men, cm', [f'{MEN[US][y]:.2f}' for y in (1896, 1952, 1978, 1996)], ['171.08', '177.14', '177.54', '177.13'])
    ok('American men, feet', [feet(MEN[US][y]) for y in (1896, 1952, 1978, 1996)], ['5 ft 7.4 in', '5 ft 9.7 in', '5 ft 9.9 in', '5 ft 9.7 in'])
    ok('tallest American men born in', max(YEARS, key=MEN[US].get), 1978)
    ok('Dutch men, cm', [f"{MEN['Netherlands'][y]:.2f}" for y in (1896, 1952, 1978, 1996)], ['169.43', '179.65', '182.53', '182.54'])
    ok('Dutch men, feet', [feet(MEN['Netherlands'][y]) for y in (1896, 1996)], ['5 ft 6.7 in', '5 ft 11.9 in'])
    ok('Dutch over American, born 1996, inches', f"{(MEN['Netherlands'][1996] - MEN[US][1996]) / 2.54:.1f}", '2.1')
    ok('American gain, cm and inches', [f'{MEN[US][1996] - MEN[US][1896]:.1f}', f'{(MEN[US][1996] - MEN[US][1896]) / 2.54:.1f}'], ['6.1', '2.4'])
    ok('first birth year with Dutch men taller', next(y for y in YEARS if MEN['Netherlands'][y] > MEN[US][y]), DUTCH_PASS)
    ok('rank of American women', [rank(WOMEN, y) for y in (1896, 1952, 1996)], [4, 19, 42]); ok('American women, cm', [f'{WOMEN[US][y]:.2f}' for y in (1896, 1996)], ['158.51', '163.54'])
    ok('within half a centimeter of American men born in 1996', sum(abs(MEN[c][1996] - MEN[US][1996]) < .5 for c in MEN if c != US), 9)
    ok('the file agrees with the paper: Laos 1896, Dutch 1996, Iranian gain', [f"{MEN['Laos'][1896]:.1f}", f"{MEN['Netherlands'][1996]:.1f}", f"{MEN['Iran'][1996] - MEN['Iran'][1896]:.1f}"], ['152.9', '182.5', '16.5'])
    ok('born in America, change in inches', [f"{float(q['change_cm']) / 2.54:.1f}" for q in KOMLOS], ['-0.6', '-0.4', '-0.8']); ok('white men 178.7 to 177.1 cm in feet', [feet(178.7), feet(177.1)], ['5 ft 10.4 in', '5 ft 9.7 in'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
DUTCH_PASS = 1918
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
