#!/usr/bin/env python3
"""Baptisms and funerals: makes the tables from the rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.reader(f, delimiter='\t'))[1:]
def num(s):
    s = s.strip()
    return round(float(s[:-1]) * 1e6) if s.endswith('m') else int(float(s)) if s.replace('.', '').isdigit() else None
FOWID = {int(r[0]): [int(x) for x in r[1:]] for r in rows('fowid_catholic_church_germany_1953_2024.tsv')}
BISHOPS_B = {int(r[0]): int(r[1]) for r in rows('bishops_baptisms_1990_2025.tsv')}
BISHOPS_F = {int(r[0]): int(r[1]) for r in rows('bishops_funerals_as_printed.tsv')}
S60 = {r[0]: float(r[1]) for r in rows('bishops_1960_shares.tsv')}
F60 = round(S60['baptisms, weddings and funerals together'] * S60['funerals, percent'] / 100, -3)
CHART = {int(r[0]): int(r[1]) for r in rows('bishops_chart_measured_1960_2005.tsv')}
BAPT = {y: r[0] for y, r in FOWID.items()} | BISHOPS_B
FUN = {y: r[2] for y, r in FOWID.items()} | {1960: int(F60)} | BISHOPS_F
BIRTHS = {y: r[3] for y, r in FOWID.items()}
EKD = {int(r[0]): (int(r[1]) + int(r[2]), int(r[3])) for r in rows('protestant_church_germany_2020_2024.tsv')}
COE = {int(r[0]): (int(r[1]), int(r[2])) for r in rows('church_of_england_2011_2025.tsv')}
AGE = {r[0]: int(r[1]) for r in rows('church_of_england_by_age_2025.tsv')}
OLD = {int(r[0]): [int(x) for x in r[1:]] for r in rows('church_of_england_baptisms_1900_2002_thousands.tsv')}
with open(f'{ROOT}/sources/catholics_in_america_cara.tsv', encoding='utf-8') as f: U = list(csv.reader(f, delimiter='\t'))
USA = {r[0]: dict(zip(map(int, U[0][1:]), map(num, r[1:]))) for r in U[1:]}
def us(what, y): return next(v for k, v in USA.items() if k.startswith(what))[y] or 0
def us_children(y): return us('Baptisms of infants', y) + us('Baptisms of other minors', y)
def us_all(y): return us_children(y) + us('Baptisms of adults', y)
CHURCHES = [('Protestant Church, Germany', 2024, *EKD[2024]), ('Catholic Church, Germany', 2025, BAPT[2025], FUN[2025]),
            ('Church of England', 2025, AGE['all'], COE[2025][1]), ('Catholic Church, United States', 2024, us_all(2025), us('Funerals', 2025))]
def tables():
    T = {'1_catholic_baptisms_and_funerals_germany_1953_2025.tsv': [['year', 'baptisms', 'funerals', 'baptisms_per_100_funerals', 'funerals_per_100_baptisms']] + [[y, BAPT[y], FUN[y], f'{100 * BAPT[y] / FUN[y]:.0f}', f'{100 * FUN[y] / BAPT[y]:.0f}'] for y in sorted(BAPT)],
         '2_four_churches_newest_year.tsv': [['church', 'year', 'baptisms_all_ages', 'funerals', 'funerals_per_100_baptisms']] + [[*c, f'{100 * c[3] / c[2]:.0f}'] for c in CHURCHES],
         '3_catholic_baptisms_per_100_births_germany.tsv': [['year', 'catholic_baptisms', 'births_in_germany_east_and_west', 'baptisms_per_100_births']] + [[y, BAPT[y], BIRTHS[y], f'{100 * BAPT[y] / BIRTHS[y]:.1f}'] for y in sorted(BIRTHS)],
         '4_catholics_in_america.tsv': [['column', 'baptisms_of_children', 'baptisms_all_ages', 'weddings', 'funerals', 'catholics_by_survey']] + [[y, us_children(y), us_all(y), us('Marriages', y), us('Funerals', y), us('Catholic population (self', y)] for y in (1970, 1980, 1990, 2000, 2010, 2020, 2025)],
         '5_church_of_england_2011_2025.tsv': [['year', 'baptisms_and_thanksgivings', 'funerals', 'funerals_per_100']] + [[y, *v, f'{100 * v[1] / v[0]:.0f}'] for y, v in sorted(COE.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 1953 to 2025 is there', sorted(BAPT) == sorted(FUN) == list(range(1953, 2026)))
    ok('1964: baptisms, funerals, baptisms for one funeral', [BAPT[1964], FUN[1964], f'{BAPT[1964] / FUN[1964]:.2f}'], [513500, 259700, '1.98'])
    ok('2025: baptisms, funerals, funerals for one baptism', [BAPT[2025], FUN[2025], f'{FUN[2025] / BAPT[2025]:.2f}'], [109047, 203527, '1.87'])
    ok('1964 has the most baptisms of all years', max(BAPT, key=BAPT.get), 1964); ok('1964 has the most baptisms for a funeral', max(BAPT, key=lambda y: BAPT[y] / FUN[y]), 1964)
    ok('years in which funerals were more than baptisms', [y for y in sorted(BAPT) if FUN[y] > BAPT[y]] == [y for y in range(1973, 2026) if y not in (1988, 1989, 1990, 1991)])
    ok('since 1992 in every year', all(FUN[y] > BAPT[y] for y in range(1992, 2026)))
    ok('down in percent, baptisms and funerals, 1964 to 2025', [round(100 - 100 * d[2025] / d[1964]) for d in (BAPT, FUN)], [79, 22])
    ok('the two lists of baptisms, 1990 to 2024: years that differ', [(y, FOWID[y][0], BISHOPS_B[y]) for y in range(1990, 2025) if FOWID[y][0] != BISHOPS_B[y]], [(2007, 185586, 185585)])
    ok('the two lists of funerals agree where the bishops print one, 1998 to 2023', all(FOWID[y][2] == BISHOPS_F[y] for y in (1998, 2003, 2005, 2023))); ok('2024, fowid and bishops', [FOWID[2024][2], BISHOPS_F[2024]], [212970, 213046])
    ok('1960: fowid, and the bishops\' shares', [FOWID[1960][2], int(F60)], [274282, 262000]); ok('1960: baptisms by the bishops\' share, thousands', round(949264 * .499 / 1000), 474)
    ok('years in which the measured bar is more than 7,000 away from the line', [y for y in sorted(CHART) if abs(CHART[y] - FOWID[y][2]) > 7000], [1960, 1965, 1975]); ok('1964 measured', abs(CHART[1964] - FUN[1964]) < 2000)
    ok('births in Germany, 1964 and 2024', [BIRTHS[1964], BIRTHS[2024], round(100 * BIRTHS[2024] / BIRTHS[1964])], [1357304, 677117, 50]); ok('Catholic baptisms per 100 births, 1964 and 2024', [round(100 * BAPT[y] / BIRTHS[y]) for y in (1964, 2024)], [38, 17])
    ok('Protestants in Germany, 2024', [*EKD[2024], f'{EKD[2024][1] / EKD[2024][0]:.2f}'], [113586, 223465, '1.97'])
    ok('Church of England, 1960, thousands', OLD[1960][1] + OLD[1960][3], 423); ok('Church of England, 2025: baptisms, funerals', [AGE['all'], COE[2025][1]], [58000, 82200]); ok('its ages add up', sum(v for k, v in AGE.items() if k != 'all'), 58000)
    ok('its funerals for 100 baptisms, all ages; for a child under five', [round(100 * 82200 / 58000), f"{82200 / (AGE['under 1'] + AGE['1 to 4']):.2f}"], [142, '2.08'])
    ok('America: children baptized, columns 1970 and 2025', [us_children(1970), us_children(2025), f'{us_children(2025) / us_children(1970):.2f}'], [1089000, 531232, '0.49'])
    ok('America: all baptisms, funerals', [us_all(1970), us('Funerals', 1970), us_all(2025), us('Funerals', 2025)], [1173534, 417779, 565733, 350028]); ok('America: funerals for 100 baptisms', [round(100 * us('Funerals', y) / us_all(y)) for y in (1970, 2025)], [36, 62])
    ok('America: weddings', [us('Marriages', 1970), us('Marriages', 2025), f"{us('Marriages', 2025) / us('Marriages', 1970):.2f}"], [426309, 107271, '0.25']); ok('America: Catholics by survey, more by', us('Catholic population (self', 2025) - us('Catholic population (self', 1970), 19600000)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
