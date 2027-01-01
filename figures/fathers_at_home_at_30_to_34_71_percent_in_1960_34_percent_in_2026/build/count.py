#!/usr/bin/env python3
"""Fathers at home at 30 to 34: makes the tables from sources/ and checks the numbers of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, gzip, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AGES = ('30 to 34', '35 to 39', '40 to 44'); SURVEY = (2000, *range(2007, 2027)); YEARS = (1960, 1970, 1980, 1990, *SURVEY)
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
KEEP = {}
def rows(k):
    if k not in KEEP:
        with gzip.open(f'{ROOT}/sources/survey_rows/asec{k}.tsv.gz', 'rt') as f: next(f); KEEP[k] = [tuple(map(int, l.split('\t'))) for l in f]
    return KEEP[k]
def survey(y, age):
    """men, fathers, men with a wife at home, fathers with a wife at home, men asked; the two halves of 2014 are joined, 5/8 and 3/8 of the sample"""
    lo = int(age[:2]); t = [0.0] * 5
    for k, part in ((str(y), 1),) if y != 2014 else (('2014a', 5 / 8), ('2014b', 3 / 8)):
        for a, sp, w, n in rows(k):
            if lo <= a <= lo + 4:
                w *= part / 100; t[0] += w; t[1] += w * (n > 0); t[2] += w * (sp == 2); t[3] += w * (sp == 2 and n > 0); t[4] += 1
    return t
FAM = lambda y, age, kind: [int(v) for q in tsv('census_families_1960_1970.tsv') if (q['year'], q['age_of_head'], q['family']) == (str(y), age, kind) for v in list(q.values())[3:]]
def count(y, age='30 to 34'):
    """men and fathers, in heads"""
    if y in (1960, 1970):
        lo = int(age[:2]); m = sum(int(q['men']) for q in tsv('men_by_age_1960_1970.tsv') if q['year'] == str(y) and lo <= int(q['age']) <= lo + 4)
        return m, sum(f[0] - f[1] for f in (FAM(y, age, 'husband-wife'), FAM(y, age, 'other male head')))
    if y in (1980, 1990):
        q = next(q for q in tsv('census_reports_1980_1990_thousands.tsv') if (q['year'], q['age']) == (str(y), age)); a, b, m = (int(v) * 1000 for v in list(q.values())[2:]); return m, a - b
    return tuple(survey(y, age)[:2])
def share(y, age='30 to 34'): m, f = count(y, age); return 100 * f / m
def married(y):
    if y == 1960 or y == 1970: f = FAM(y, '30 to 34', 'husband-wife'); return 100 * (f[0] - f[1]) / f[0]
    t = survey(y, '30 to 34'); return 100 * t[3] / t[2]
def tables():
    T = {'1_fathers_at_home_30_to_34_1960_2026.tsv': [['year', 'men_30_to_34_thousands', 'with_a_child_of_their_own_at_home_thousands', 'percent', 'men_asked', 'source']] + [
            [y, f'{count(y)[0] / 1e3:.0f}', f'{count(y)[1] / 1e3:.0f}', f'{share(y):.1f}', f'{survey(y, "30 to 34")[4]:.0f}' if y in SURVEY else '', 'census, 5 percent sample' if y < 1980 else 'March survey, printed report' if y < 2000 else 'March survey, our count of the file'] for y in YEARS],
         '2_three_age_groups_percent.tsv': [['year', *(a.replace(' ', '_') for a in AGES)]] + [[y, *(f'{share(y, a):.1f}' for a in AGES)] for y in YEARS],
         '3_men_30_to_34_with_a_wife_at_home.tsv': [['year', 'percent_of_them_with_a_child_of_their_own_at_home']] + [[y, f'{married(y):.1f}'] for y in YEARS if y not in (1980, 1990)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    for q in tsv('census_families_1960_1970.tsv'): v = [int(x) for x in list(q.values())[3:]]; ok(f"printed columns add up, {q['year']} {q['family']} {q['age_of_head']}", sum(v[1:]), v[0])
    s = {y: share(y) for y in YEARS}; r = lambda y, a='30 to 34': round(share(y, a))
    ok('men 30 to 34 with a child of their own at home, percent, 1960 and 2026', (r(1960), r(2026)), (71, 34)); ok('1970, 1980, 1990, 2000, 2007, 2025', [r(y) for y in (1970, 1980, 1990, 2000, 2007, 2025)], [72, 61, 49, 48, 49, 33])
    ok('men 30 to 34, millions, 1960 and 2026', [f'{count(y)[0] / 1e6:.1f}' for y in (1960, 2026)], ['5.9', '11.3']); ok('times', f'{count(2026)[0] / count(1960)[0]:.1f}', '1.9')
    ok('fathers at home, millions, 1960 and 2026', [f'{count(y)[1] / 1e6:.1f}' for y in (1960, 2026)], ['4.2', '3.9']); ok('men 35 to 39, 1960 and 2026', (r(1960, AGES[1]), r(2026, AGES[1])), (74, 49)); ok('men 40 to 44, 1960 and 2026', (r(1960, AGES[2]), r(2026, AGES[2])), (70, 56))
    ok('with a wife at home, 1960 and 2026', (round(married(1960)), round(married(2026))), (89, 64)); ok('men 30 to 34 who have a wife at home, 1960 (family heads) and 2026', (round(100 * FAM(1960, '30 to 34', 'husband-wife')[0] / count(1960)[0]), round(100 * survey(2026, '30 to 34')[2] / count(2026)[0])), (79, 44)); ok('points lost since 2007', round(s[2007] - s[2026]), 15)
    ok('lower at the end than at the start under Obama, Trump, Biden (2009 to 2017, 2017 to 2021, 2021 to 2025)', s[2009] > s[2017] > s[2021] > s[2025]); ok('no child of their own at home in 2026: about two in three', round(100 - s[2026]), 66); ok('men asked in 2026', round(survey(2026, '30 to 34')[4]), 4194)
    for q in tsv('bureau_table_a3_2023.tsv'): b = int(q['fathers_with_a_child_under_18_at_home_thousands']); c = count(2023, q['age'])[1] / 1e3; ok(f"2023, the bureau's own table, {q['age']}: {b} thousand, ours within 5", abs(c - b) < 5)
    for q in tsv('sampling_error_2026.tsv'): ok('same share as with the replicate weights, 2026, ' + q['age'], f"{share(2026, q['age']):.1f}", f"{float(q['percent']):.1f}")
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
