#!/usr/bin/env python3
"""Adds up the award lists in sources/ and writes tables/. With --check it counts again and fails on one changed digit. Python 3 only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n): return list(csv.DictReader(open(f'{ROOT}/sources/{n}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
CPI = {int(r['year']): float(r['index']) for r in rows('consumer_price_index.tsv')}
YEARS = range(1976, 2026)
def parts(r): return [(int(a), float(b)) for a, b in (p.split('=') for p in r['by_fiscal_year'].split(';'))]
def real(y, v): return v * CPI[2025] / CPI[y]
W = rows('nsf_awards_women_programs.tsv'); M = rows('nsf_awards_male_teachers.tsv'); J = rows('men_in_two_jobs.tsv'); O = rows('other_federal_grants.tsv')
assert len({r['award_id'] for r in W}) == len(W)
BY_YEAR = {y: [0.0, 0.0] for y in YEARS}
for r in W:
    for y, v in parts(r): BY_YEAR[y][0] += v; BY_YEAR[y][1] += real(y, v)
TOTAL = [sum(v[i] for v in BY_YEAR.values()) for i in (0, 1)]
def tables():
    t = {}
    t['1_awards_by_fiscal_year.tsv'] = [['fiscal_year', 'dollars_of_the_year', 'dollars_of_2025']] + [[y, round(a), round(b)] for y, (a, b) in BY_YEAR.items()] + [['all', round(TOTAL[0]), round(TOTAL[1])]]
    names = []; [names.append(r['program']) for r in W if r['program'] not in names]; p = []
    for n in names:
        s = [r for r in W if r['program'] == n]; q = [x for r in s for x in parts(r)]; d = [int(r['award_date'][-4:]) for r in s]
        p.append([n, len(s), min(d), max(d), round(sum(v for _, v in q)), round(sum(real(y, v) for y, v in q)), sum(r['administratively_terminated'] == 'yes' for r in s)])
    assert sum(x[1] for x in p) == len(W)
    t['2_awards_by_program.tsv'] = [['program', 'awards', 'first_award', 'last_award', 'dollars_of_the_year', 'dollars_of_2025', 'awards_terminated']] + sorted(p, key=lambda x: -x[5])
    m = [[r['award_id'], r['award_date'], r['organization'], round(sum(v for _, v in parts(r))), round(sum(real(y, v) for y, v in parts(r))), r['administratively_terminated']] for r in M]
    t['3_foundation_awards_that_name_male_teachers.tsv'] = [['award_id', 'award_date', 'organization', 'dollars_of_the_year', 'dollars_of_2025', 'terminated']] + m + [['all', '', '', sum(x[3] for x in m), sum(x[4] for x in m), '']]
    t['4_men_in_two_jobs.tsv'] = [['group', 'year', 'men', 'all', 'men_percent']] + [[r['group'], r['year'], r['men'], r['all'], f"{100 * float(r['men']) / float(r['all']):.1f}"] for r in J]
    t['5_two_other_offices.tsv'] = [['kind', 'grants', 'dollars', 'fiscal_years']] + [[k, len({r['grant_id'] for r in O if r['kind'] == k}), round(sum(float(r['obligated_dollars']) for r in O if r['kind'] == k)), f] for k, f in (('women in nontraditional jobs', '2024'), ('men in teaching', '2022 and 2024'))]
    return {k: ''.join('\t'.join(map(str, r)) + '\n' for r in v) for k, v in t.items()}
if __name__ == '__main__':
    bad = 0
    for n, s in tables().items():
        f = f'{ROOT}/tables/{n}'
        if '--check' in sys.argv:
            if not os.path.exists(f) or open(f, encoding='utf-8').read() != s: bad += 1; print('DIFFERS', n)
        else: open(f, 'w', encoding='utf-8').write(s)
    print('tables differ' if bad else f'ok: {len(W)} awards, {TOTAL[0]:,.0f} dollars, {TOTAL[1]:,.0f} in dollars of 2025'); sys.exit(bool(bad))
