#!/usr/bin/env python3
"""Counts every number of this page from sources/. Plain run: writes tables/. --check: counts again and fails on one changed digit."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def degrees():
    out = {}
    for r in rd('degrees_by_field_and_year.tsv'):
        t, m, w = int(r['bachelors_total']), int(r['men']), int(r['women'])
        if t != m + w: sys.exit(f'men and women do not add up: {r}')
        y = int(r['school_year'][:4]) + 1; a = out.setdefault(y, [r['school_year'], 0, 0, 0, 0]); a[1] += t; a[2] += m; a[3] += w; a[4] += 1
    assert all(v[4] == (1 if y == 1971 else 3) for y, v in out.items())
    return out
def departments(): return [{k: int(v) for k, v in r.items()} for r in rd('shop_teaching_departments_1970_1990.tsv')]
def tables():
    d = degrees(); first = d[1971][2]; T = {}
    T['1_bachelors_degrees_to_teach_shop_or_a_trade.tsv'] = [('school_year', 'men', 'women', 'all', 'men_as_percent_of_1970_71')] + [(v[0], v[2], v[3], v[1], f'{100 * v[2] / first:.1f}') for y, v in sorted(d.items())]
    rows = []
    for r in departments():
        assert r['shop_teaching_bachelors'] + r['shop_teaching_masters'] + r['shop_teaching_doctorates'] == r['shop_teaching_total']
        a, o = r['shop_teaching_total'], r['other_degrees_total']; rows.append((r['year'], r['universities'], a, o, a + o, f'{100 * a / (a + o):.1f}'))
    T['2_departments_that_trained_shop_teachers.tsv'] = [('year', 'universities', 'degrees_in_teaching_shop', 'degrees_in_other_fields', 'all_degrees', 'teaching_percent')] + rows
    men = []
    for r in rd('men_in_public_schools.tsv'):
        own = f"{100 * int(r['men']) / int(r['all']):.1f}" if r['men'] else ''
        if own and r['percent_printed']: assert abs(float(own) - float(r['percent_printed'])) < .11, r
        men.append((r['what'], r['school_year'], own or r['percent_printed'], r['from']))
    T['3_men_in_public_schools_percent.tsv'] = [('what', 'school_year', 'percent', 'from')] + men
    boys = []
    for r in rd('boys_with_a_shop_credit_steps.tsv'):
        p = 1
        for k in list(r)[1:]: p *= float(r[k]) / 100
        boys.append((r['class_of'], f'{100 * (1 - p):.1f}'))
    T['4_boys_with_a_full_shop_credit_percent.tsv'] = [('class_of', 'percent')] + boys
    m92, m22 = d[1992][2], d[2022][2]
    T['5_sums_in_the_text.tsv'] = [('what', 'value'), ('men 1970-71', first), ('men 1991-92', m92), ('men 2021-22', m22), ('men 2021-22 as percent of 1970-71', f'{100 * m22 / first:.1f}'),
        ('part of the fall done by 1991-92, percent', f'{100 * (first - m92) / (first - m22):.1f}'), ('men 2021-22 for each of 50 States', f'{m22 / 50:.1f}'), ('pages of the budget law of 1997 (111 Stat. 251 to 787)', 787 - 251 + 1)]
    return {n: ''.join('\t'.join(map(str, r)) + '\n' for r in R) for n, R in T.items()}
if __name__ == '__main__':
    T = tables()
    if '--check' in sys.argv:
        bad = [n for n, t in T.items() if not os.path.exists(f'{ROOT}/tables/{n}') or open(f'{ROOT}/tables/{n}', encoding='utf8').read() != t]
        print('CHANGED: ' + ', '.join(bad) if bad else f'ok, {len(T)} tables counted again, no digit differs'); sys.exit(bool(bad))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, t in T.items(): open(f'{ROOT}/tables/{n}', 'w', encoding='utf8').write(t)
    print('wrote', len(T), 'tables')
