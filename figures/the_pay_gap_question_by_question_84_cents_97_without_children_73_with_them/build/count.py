#!/usr/bin/env python3
"""The pay gap, question by question: every number of this page.
  python3 build/count.py                   writes tables/*.tsv from sources/*.tsv
  python3 build/count.py --check           makes the tables again, compares them and tests the numbers of the page
  python3 build/count.py --papers FOLDER   counts sources/survey_*.tsv again from the Census files cps2022.zip to cps2026.zip in FOLDER
Needs nothing but Python. Child: one's own, under 18, in the home. Full time: 35 hours a week or more, 50 weeks or more.
Middle pay: the median, found inside steps of $2,500 as the Census Bureau does it; pay for an hour inside steps of 50 cents."""
import csv, io, os, re, sys, zipfile
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
GROUPS = ['everybody 15 and older', 'no child, 25 to 44', 'child, 25 to 44', 'no child, 22 to 30', 'child, 22 to 30']
CSV = dict(h='PH_SEQ', line='A_LINENO', p1='PEPAR1', p2='PEPAR2', age='A_AGE', sex='A_SEX', w='MARSUPWT', ft='WEWKRS', pay='PEARNVAL', hrs='HRSWK')
def survey(path):
    """one survey file -> counts by (pay year, group, sex)"""
    z = zipfile.ZipFile(path); y = int(re.search(r'\d{4}', os.path.basename(path))[0]) - 1
    r = csv.reader(io.TextIOWrapper(z.open(next(x for x in z.namelist() if os.path.basename(x).startswith('pppub'))))); head = next(r); ix = [(k, head.index(v)) for k, v in CSV.items()]
    P = [{k: int(float(q[i])) for k, i in ix} for q in r]; par = {(p['h'], x) for p in P if p['age'] < 18 for x in (p['p1'], p['p2'])}
    pay, hour, hrs = defaultdict(int), defaultdict(int), defaultdict(lambda: [0, 0, 0, 0])
    for p in P:
        if p['ft'] != 1 or p['pay'] == 0 or p['age'] < 15: continue
        k = (p['h'], p['line']) in par; a = p['age']; g = [0] + [1 + k] * (25 <= a <= 44) + [3 + k] * (22 <= a <= 30)
        for i in g:
            K = (y, i, p['sex']); pay[(*K, p['pay'] // 2500)] += p['w']; hour[(*K, int(p['pay'] / (26 * p['hrs']) // 1))] += p['w']
            q = hrs[K]; q[0] += p['w']; q[1] += p['w'] * p['hrs']; q[2] += p['w'] * (p['hrs'] >= 50); q[3] += 1
    return dict(pay), dict(hour), dict(hrs)
def recount(folder):
    from multiprocessing import Pool
    A, B, C = {}, {}, {}
    with Pool(5) as pool:
        for a, b, c in pool.imap(survey, [f'{folder}/cps{y}.zip' for y in range(2022, 2027)]): A |= a; B |= b; C |= c
    tx = lambda head, D: '\n'.join(['\t'.join(head)] + ['\t'.join(map(str, [*k, *(D[k] if isinstance(D[k], list) else [D[k]])])) for k in sorted(D)]) + '\n'
    return {'survey_pay.tsv': tx(['year', 'group', 'sex', 'step_of_2500', 'people_x100'], A), 'survey_pay_for_an_hour.tsv': tx(['year', 'group', 'sex', 'step_of_50_cents', 'people_x100'], B),
            'survey_hours.tsv': tx(['year', 'group', 'sex', 'people_x100', 'hours_x100', 'people_50_hours_x100', 'answers'], C)}
read = lambda p: open(p, encoding='utf-8').read()
rows = lambda n: [l.split('\t') for l in read(f'{S}/{n}').split('\n')[1:] if l]
def mid(d, step):
    half, s = sum(d.values()) / 2, 0
    for k in sorted(d):
        if s + d[k] >= half: return step * (k + (half - s) / d[k])
        s += d[k]
def load(n):
    d = defaultdict(dict)
    for r in rows(n): y, g, s, k, w = map(int, r); d[y, g, s][k] = w
    return d
def tables():
    P, H = load('survey_pay.tsv'), load('survey_pay_for_an_hour.tsv'); R = {tuple(map(int, r[:3])): list(map(int, r[3:])) for r in rows('survey_hours.tsv')}; t = {}
    a = [['year', 'who', 'men', 'women', 'women_per_100_of_men', 'men_per_hour', 'women_per_hour', 'women_per_100_of_men_per_hour', 'answers_men', 'answers_women']]; b = [['year', 'who', 'men_hours_a_week', 'women_hours_a_week', 'men_percent_50_hours_or_more', 'women_percent_50_hours_or_more']]
    for y in range(2021, 2026):
        for g, n in enumerate(GROUPS):
            m, w = (mid(P[y, g, s], 2500) for s in (1, 2)); mh, wh = (mid(H[y, g, s], .5) for s in (1, 2)); q = [R[y, g, s] for s in (1, 2)]
            a.append([y, n, f'{m:.0f}', f'{w:.0f}', f'{100 * w / m:.1f}', f'{mh:.2f}', f'{wh:.2f}', f'{100 * wh / mh:.1f}', q[0][3], q[1][3]])
            b.append([y, n, *(f'{x[1] / x[0]:.2f}' for x in q), *(f'{100 * x[2] / x[0]:.1f}' for x in q)])
    t['1_pay_by_children_and_for_an_hour_2021_2025.tsv'] = a; t['2_hours_2021_2025.tsv'] = b
    c = {r[0]: float(r[1]) for r in rows('papers.tsv')}; L = [['what', 'number']]; A = {(r[0], r[1]): r for r in a[1:]}
    L += [['cents missing, full time all year, 2025, table P-40', f"{100 - c['p40_2025']:.1f}"], ['cents missing, Boston bus and train drivers, 2011 to 2017', f"{100 - 100 * c['boston_ratio']:.0f}"],
          ['cents missing, pay for an hour, full time, 2025', f"{100 - float(A[2025, GROUPS[0]][7]):.1f}"], ['cents missing, no child, 25 to 44, 2025', f"{100 - float(A[2025, GROUPS[1]][4]):.1f}"], ['cents missing, mothers and fathers, 25 to 44, 2025', f"{100 - float(A[2025, GROUPS[2]][4]):.1f}"],
          ['cents missing, no child, 22 to 30, 2025', f"{100 - float(A[2025, GROUPS[3]][4]):.1f}"], ['cents missing, same schooling, experience, occupation and industry, 2010', f"{100 - c['blau_kahn_adjusted_2010']:.1f}"],
          ['her pay after the first child less her pay before, dollars of 2011', f"{c['women_after'] - c['women_before']:.0f}"], ['his pay after the first child less his pay before, dollars of 2011', f"{c['men_after'] - c['men_before']:.0f}"],
          ['callbacks of women without children for each callback of mothers', f"{c['callback_childless_women'] / c['callback_mothers']:.1f}"]]
    t['3_every_answer.tsv'] = L
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = 0; new = tables()
    for n, x in new.items(): ok = os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x; bad += not ok; print('OK  ' if ok else 'BAD ', n)
    A = {(l.split('\t')[0], l.split('\t')[1]): l.split('\t') for l in new['1_pay_by_children_and_for_an_hour_2021_2025.tsv'].split('\n')[1:] if l}; B = {(l.split('\t')[0], l.split('\t')[1]): l.split('\t') for l in new['2_hours_2021_2025.tsv'].split('\n')[1:] if l}
    c = {r[0]: float(r[1]) for r in rows('papers.tsv')}; p = {r[0]: float(r[1]) for r in rows('census_table_p40.tsv')}; e, n4, k4, n2, k2 = (('2025', g) for g in GROUPS); g1 = lambda k, i: float(A[k][i]); g2 = lambda k, i: float(B[k][i])
    X = [('84 cents', round(g1(e, 4)), 84), ('our count is table P-40 to half a cent, every year', max(abs(float(A[str(y), GROUPS[0]][4]) - p[str(y)]) for y in range(2021, 2026)) < .5, True), ('86 for an hour', round(g1(e, 7)), 86), ('97', round(g1(n4, 4)), 97), ('73', round(g1(k4, 4)), 73), ('99 for an hour', round(g1(n4, 7)), 99), ('77 for an hour', round(g1(k4, 7)), 77), ('94', round(g1(n2, 4)), 94), ('79', round(g1(k2, 4)), 79),
         ('hours 43.45 and 41.71', (g2(e, 2), g2(e, 3)), (43.45, 41.71)), ('50 hours: 20 and 12', (round(g2(e, 4)), round(g2(e, 5))), (20, 12)), ('fathers 23, mothers 10', (round(g2(k4, 4)), round(g2(k4, 5))), (23, 10)), ('answers', int(A[e][8]) + int(A[e][9]), 48154), ('p40 2025', (p['2025'], c['p40_2025']), (83.9, 83.9)),
         ('boston', (c['boston_ratio'], c['boston_overtime_hours'], c['boston_unpaid_hours']), (.89, 1.5, 1.3)), ('couples', (c['women_before'], c['women_after'], c['men_before'], c['men_after']), (18066.0, 15840.6, 30673.1, 40970.8)), ('31 percent', c['kleven_2010s_earnings'], 31), ('91.6', c['blau_kahn_adjusted_2010'], 91.6), ('tests', (c['hiring_tests'], c['hiring_applications']), (85, 361645)), ('2.1 times', round(c['callback_childless_women'] / c['callback_mothers'], 1), 2.1)]
    for n, a, b in X: bad += a != b; print('OK  ' if a == b else 'BAD ', n, a)
    print('ALL OK' if not bad else f'{bad} WRONG'); return bad > 0
if __name__ == '__main__':
    if '--papers' in sys.argv:
        bad = 0
        for n, x in recount(sys.argv[sys.argv.index('--papers') + 1]).items():
            if '--write' in sys.argv: open(f'{S}/{n}', 'w', encoding='utf-8').write(x)
            same = read(f'{S}/{n}') == x; bad += not same; print('SAME' if same else 'DIFFERENT', n)
        sys.exit(bad > 0)
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print(n)
