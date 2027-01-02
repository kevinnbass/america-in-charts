#!/usr/bin/env python3
"""Median earnings by sex, marriage and schooling, from the small files in sources/ (Python 3 alone, a few seconds).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import csv, gzip, hashlib, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources'; ADJ = 1.01525
SCHOOL = {1: 'No high school diploma', 2: 'High school diploma', 3: 'Some college or two-year degree', 4: "Bachelor's degree", 5: "Master's or higher"}
AGES = ('25-34', '35-44', '45-54', '55-64'); H, N, D = 'married', 'never married', 'divorced'
def rows(name):
    with gzip.open(f'{SRC}/{name}', 'rt', encoding='utf-8') as f: yield from csv.DictReader(f, delimiter='\t')
def load(name, adj):
    d = defaultdict(list)
    for r in rows(name): d[r['age'], r['sex'], r['status'], int(r['school'])].append((int(r['earnings_as_printed']) * adj, int(r['people_asked']), float(r['weight']), r['full_time_all_year'] == '1'))
    return d
ACS, CPS = load('acs_2024_earnings_by_group.tsv.gz', ADJ), load('cps_2026_earnings_by_group.tsv.gz', 1)
def median(v):
    v = sorted(v); t, c = sum(x[2] for x in v), 0
    for x in v:
        c += x[2]
        if 2 * c >= t: return round(x[0])
def cell(d, age, sex, status, school, only=lambda x: True): v = [x for s in (school if isinstance(school, tuple) else (school,)) for x in d[age, sex, status, s] if only(x)]; return median(v), sum(x[1] for x in v)
FULL, PAID = (lambda x: x[3]), (lambda x: x[0] > 0)
def share(age, sex, status, school, f): v = ACS[age, sex, status, school]; return 100 * sum(x[2] for x in v if f(x)) / sum(x[2] for x in v)
REP = {(r['sex'], r['status'], int(r['school']), int(r['only_full_time_all_year'])): [int(r[f'r{i}']) * ADJ for i in range(1, 81)] for r in rows('acs_2024_replicate_medians_45_54.tsv.gz')}
def margin(a, b, only=0):
    """90 percent margin of the gap between two groups of 45 to 54, the bureau's replicate-weight formula"""
    f = FULL if only else (lambda x: True); g = cell(ACS, '45-54', *a, f)[0] - cell(ACS, '45-54', *b, f)[0]; return round(1.645 * (4 / 80 * sum((x - y - g) ** 2 for x, y in zip(REP[*a, only], REP[*b, only]))) ** .5)
def ladder(sex): return [(SCHOOL[s], *cell(ACS, '45-54', sex, H, s), *cell(ACS, '45-54', sex, N, s)) for s in SCHOOL]
def steps(d, age, sex, f=lambda x: True): return [(s, cell(d, age, sex, H, s, f)[0], cell(d, age, sex, N, s + 1, f)[0]) for s in (1, 2, 3, 4)]
def tables():
    T = {}
    h = ['schooling', 'married_median', 'married_asked', 'never_married_median', 'never_married_asked']
    for i, sex in ((1, 'men'), (2, 'women')): T[f'{i}_{sex}_45_to_54_by_schooling_2024.tsv'] = [h] + ladder(sex)
    T['3_one_step_apart_45_to_54.tsv'] = [['sex', 'married_with', 'never_married_with', 'married_median', 'never_married_median', 'gap', 'gap_margin_90', 'married_full_time', 'never_married_full_time', 'gap_full_time', 'gap_full_time_margin_90', 'married_2025_second_survey', 'never_married_2025_second_survey']] + [
        [x, SCHOOL[s], SCHOOL[s + 1], a, b, a - b, margin((x, H, s), (x, N, s + 1)), c, e, c - e, margin((x, H, s), (x, N, s + 1), 1), p, q]
        for x in ('men', 'women') for (s, a, b), (_, c, e), (_, p, q) in zip(steps(ACS, '45-54', x), steps(ACS, '45-54', x, FULL), steps(CPS, '45-54', x))]
    T['4_work_45_to_54_2024.tsv'] = [['sex', 'status', 'schooling', 'full_time_all_year_percent', 'no_earnings_percent', 'median_full_time_all_year', 'median_with_earnings']] + [
        [x, m, SCHOOL[s], f"{share('45-54', x, m, s, FULL):.1f}", f"{share('45-54', x, m, s, lambda v: v[0] <= 0):.1f}", cell(ACS, '45-54', x, m, s, FULL)[0], cell(ACS, '45-54', x, m, s, PAID)[0]] for x in ('men', 'women') for m in (H, N, D) for s in SCHOOL]
    T['5_other_ages_2024.tsv'] = [['age', 'sex', 'schooling', 'married_median', 'never_married_median', 'divorced_median']] + [[a, x, SCHOOL[s]] + [cell(ACS, a, x, m, s)[0] for m in (H, N, D)] for a in AGES for x in ('men', 'women') for s in SCHOOL]
    T['6_second_survey_45_to_54_2025.tsv'] = [['sex'] + h] + [[x, SCHOOL[s], *cell(CPS, '45-54', x, H, s), *cell(CPS, '45-54', x, N, s)] for x in ('men', 'women') for s in SCHOOL]
    T['7_without_and_with_a_bachelors_men_45_to_54_2024.tsv'] = [['schooling', 'married_median', 'never_married_median']] + [[l, cell(ACS, '45-54', 'men', H, s)[0], cell(ACS, '45-54', 'men', N, s)[0]] for l, s in (("No bachelor's degree, all together", (1, 2, 3)), ("Bachelor's degree or higher", (4, 5)))]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
d = lambda v: f'${v:,}'; sg = lambda v: ('+' if v > 0 else '-' if v < 0 else '') + f'${abs(v):,}'
def page_rows():
    o = [f'| {l} | {d(a)} | {d(b)} | {n:,} | {m:,} |' for l, a, n, b, m in ladder('men')]
    T = [r.split('\t') for r in tables()['3_one_step_apart_45_to_54.tsv'].splitlines()[1:]]
    o += [f'| {r[1]} | {r[2]} | {sg(int(r[5]))} | {int(r[6]):,} | {sg(int(r[9]))} | {int(r[10]):,} | {sg(int(r[11]) - int(r[12]))} |' for r in T if r[0] == 'men']
    o += [f'| {l} | {d(a)} | {d(b)} | {n:,} | {m:,} |' for l, a, n, b, m in ladder('women')]
    return o + [f'| {a} | {SCHOOL[s]} | {SCHOOL[s + 1]} | {d(h)} | {d(n)} |' for a in AGES for s, h, n in steps(ACS, a, 'men')]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f:
        for s in csv.DictReader(f, delimiter='\t'):
            if s['sha256_of_the_file_here']:
                with open(f"{SRC}/{s['file_here']}", 'rb') as g: ok('file ' + s['file_here'], hashlib.sha256(g.read()).hexdigest(), s['sha256_of_the_file_here'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); ok('rows on the page, in order', [l for l in page if l in set(want)], want); ok('number of rows with dollars on the page', sum(l.startswith('| ') and '$' in l for l in page), len(want))
    M, W = ladder('men'), ladder('women'); ok("finding: husband with some college, never-married man with a bachelor's", (M[2][1], M[3][3]), (71068, 60915))
    ok('men: husband one step down ahead on all four steps, both surveys', all(a > b for S in (ACS, CPS) for _, a, b in steps(S, '45-54', 'men'))); ok('women: never married one step up ahead on all four steps, both surveys', all(a < b for S in (ACS, CPS) for _, a, b in steps(S, '45-54', 'women')))
    ok("full time all year: 80 and 70 in 100", (round(share('45-54', 'men', H, 3, FULL)), round(share('45-54', 'men', N, 4, FULL))), (80, 70)); ok("full time all year: the bachelor's degree ahead by", cell(ACS, '45-54', 'men', N, 4, FULL)[0] - cell(ACS, '45-54', 'men', H, 3, FULL)[0], 2030)
    sys.exit(bool(bad) and f'{len(bad)} differences')
if __name__ == '__main__':
    if '--check' in sys.argv: check()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
