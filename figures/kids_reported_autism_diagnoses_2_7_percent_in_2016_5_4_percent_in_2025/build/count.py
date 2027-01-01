#!/usr/bin/env python3
"""Reported autism diagnoses among children 3 to 17: makes the tables from sources/ and checks the numbers of the page.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers on the page; exit 1 on any difference"""
import csv, hashlib, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); YEARS = range(2016, 2026); Z = 1.959964
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = [(int(q['year']), int(q['age']), q['sex'], q['ever_told_autism'], q['has_it_now'], int(q['children_asked']), float(q['sum_of_weights'])) for q in tsv('survey_answers.tsv')]
STRATA = {}
for q in tsv('survey_strata.tsv'): STRATA.setdefault(int(q['year']), {}).setdefault(q['state_and_stratum'], []).append((q['sex'], q['ever_told_autism'], int(q['children_asked']), float(q['sum_of_weights']), float(q['sum_of_squared_weights'])))
def pick(y, sex=None, ages=range(3, 18)): return [r for r in ROWS if r[0] == y and r[1] in ages and sex in (None, r[2])]
def weight(rows, *answers): return sum(r[6] for r in rows if r[3] in answers)
def share(y, sex=None, ages=range(3, 18)): r = pick(y, sex, ages); return 100 * weight(r, 'yes') / weight(r, 'yes', 'no')
def now(y):
    """told and still has it; the answer no counts as no, told without an answer to the second question is left out"""
    r = [x for x in pick(y) if x[3] == 'no' or x[3] == 'yes' and x[4] != 'none']; return 100 * sum(x[6] for x in r if x[4] == 'yes' and x[3] == 'yes') / sum(x[6] for x in r)
def asked(y, *answers, sex=None): return sum(r[5] for r in pick(y, sex) if r[3] in (answers or ('yes', 'no')))
def error(y, sex=None):
    """standard error of the share in points: the ratio made linear, by state and stratum, every household of the file kept"""
    p = share(y, sex); v = 0
    for g in STRATA[y].values():
        m = sum(x[2] for x in g); a = b = 0
        for s, told, n, w, w2 in g:
            if told in ('yes', 'no') and sex in (None, s): d = (100 if told == 'yes' else 0) - p; a += d * w; b += d * d * w2
        v += m / (m - 1) * (b - a * a / m)
    return math.sqrt(v) / weight(pick(y, sex), 'yes', 'no')
def change(a, b, sex=None): d = share(b, sex) - share(a, sex); e = Z * math.hypot(error(a, sex), error(b, sex)); return d, d - e, d + e
def times(a, b, sex=None): t = share(b, sex) / share(a, sex); e = math.exp(Z * math.hypot(error(a, sex) / share(a, sex), error(b, sex) / share(b, sex))); return t, t / e, t * e
def same_ages():
    """2025 if every single year of age had the weight it had in 2016"""
    w = {a: weight(pick(2016, ages=(a,)), 'yes', 'no') for a in range(3, 18)}; return sum(w[a] * share(2025, ages=(a,)) for a in w) / sum(w.values())
def missing(y, as_yes): r = pick(y); return 100 * weight(r, 'yes', *(['none'] if as_yes else [])) / weight(r, 'yes', 'no', 'none')
def tables():
    T = {'1_children_3_to_17_ever_told_autism_2016_2025.tsv': [['year', 'percent', 'standard_error_points', 'children_with_yes_millions', 'children_asked', 'answers_yes', 'no_answer', 'has_it_now_percent']] + [[y, f'{share(y):.2f}', f'{error(y):.2f}', f'{weight(pick(y), "yes") / 1e6:.2f}', asked(y), asked(y, 'yes'), asked(y, 'none'), f'{now(y):.2f}'] for y in YEARS],
         '2_boys_and_girls.tsv': [['year', 'boys_percent', 'boys_standard_error', 'girls_percent', 'girls_standard_error', 'boys_asked', 'boys_yes', 'girls_asked', 'girls_yes']] + [[y, *(f'{f(y, s):.2f}' for s in ('boy', 'girl') for f in (share, error)), *(asked(y, *a, sex=s) for s in ('boy', 'girl') for a in ((), ('yes',)))] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    for q in tsv('census_printed_totals.tsv'):
        r = pick(int(q['year']), ages=range(18))
        for k in ('yes', 'no'):
            if q['children_0_to_17_' + k]: ok(f"{q['year']}, all ages, answer {k}: same total as the Census Bureau prints", round(weight(r, k)), int(q['children_0_to_17_' + k]))
    f = lambda v: [f'{x:.2f}' for x in v]; g = lambda v: [f'{x:+.2f}' for x in v]
    ok('the two numbers of the title', [f'{share(y):.1f}' for y in (2016, 2025)], ['2.7', '5.4'])
    ok('every year', f(map(share, YEARS)), ['2.72', '3.27', '2.88', '3.09', '2.94', '3.38', '3.80', '4.38', '4.81', '5.40'])
    ok('years below the year before', [y for y in YEARS if y > 2016 and share(y) < share(y - 1)], [2018, 2020])
    ok('times, with the 95 percent range', f(times(2016, 2025)), ['1.98', '1.70', '2.32'])
    ok('points, 2016 to 2025', g(change(2016, 2025)), ['+2.68', '+2.04', '+3.31']); ok('points, 2024 to 2025', g(change(2024, 2025)), ['+0.58', '-0.10', '+1.27'])
    ok('children with a yes, millions', f(weight(pick(y), 'yes') / 1e6 for y in (2016, 2025)), ['1.67', '3.33']); ok('asked and yes', [(asked(y), asked(y, 'yes')) for y in (2016, 2025)], [(43032, 1229), (39395, 2053)])
    ok('girls and boys, 2016 and 2025', [f(share(y, s) for y in (2016, 2025)) for s in ('girl', 'boy')], [['1.17', '3.37'], ['4.22', '7.32']])
    ok('girls, times', f(times(2016, 2025, 'girl')), ['2.88', '2.08', '3.99']); ok('boys, times', f(times(2016, 2025, 'boy')), ['1.74', '1.46', '2.07'])
    ok('has it now', f(now(y) for y in (2016, 2025)), ['2.44', '5.12']); ok('2025 with the ages of 2016', f'{same_ages():.2f}', '5.43')
    ok('every missing answer yes in 2016, no in 2025', f((missing(2016, True), missing(2025, False))), ['3.45', '5.37'])
    with open(f'{ROOT}/README.md', encoding='utf-8') as h: page = h.read()
    for y in YEARS: ok(f'the line of {y} in README.md', f'| {y} | {share(y):.2f}% | {now(y):.2f}% | {weight(pick(y), "yes") / 1e6:.2f} | {asked(y):,} |' in page)
    for s, n in (('girl', 'Girls'), ('boy', 'Boys')): ok(f'the line of the {n.lower()} in README.md', f'| {n} | {share(2016, s):.2f}% | {share(2025, s):.2f}% | {times(2016, 2025, s)[0]:.1f} |' in page)
    ok('girls and boys, points', [f'{change(2016, 2025, s)[0]:.1f}' for s in ('girl', 'boy')], ['2.2', '3.1']); ok('one child in', [round(100 / share(y)) for y in (2016, 2025)], [37, 19])
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as h: seal = [l.rstrip('\n').split('  ', 1) for l in h]
    for a, n in seal:
        with open(f'{ROOT}/{n}', 'rb') as h: ok('file unchanged: ' + n, hashlib.sha256(h.read()).hexdigest() == a)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
