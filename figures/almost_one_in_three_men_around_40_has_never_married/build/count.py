#!/usr/bin/env python3
"""Men who never married: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def census():
    """(year, sex, age) -> (men or women, never married); the printed parts must add up to the printed total"""
    d = {}
    for r in tsv('census_marital_status.tsv'):
        v = {k: int(r[k]) for k in list(r)[3:10]}; assert sum(v.values()) == 2 * v['total'], ('parts do not add up', r)
        a = '35 to 44' if r['age'] in ('35 to 39', '40 to 44') else r['age']; k = int(r['census']), r['sex'], a
        t, n = d.get(k, (0, 0)); d[k] = t + v['total'], n + v['never_married']
    return d
def acs():
    t, n, m = {}, {}, {}
    for r in tsv('acs_marital_status_by_age.tsv'):
        k = int(r['year']), r['sex'], '35 to 44' if r['age'] < '45' else '45 to 54'; t[k] = t.get(k, 0) + int(r['people'])
        if r['status'] == 'never married': n[k] = n.get(k, 0) + int(r['people']); m[k] = m.get(k, 0) + int(r['margin_90_percent']) ** 2
    return {k: (t[k], n[k], 100 * m[k] ** .5 / t[k]) for k in t}
def series(sex='men'):
    """year -> percent never married at 35 to 44"""
    s = {y: 100 * n / t for (y, x, a), (t, n) in census().items() if x == sex and a == '35 to 44'}
    s.update({2000: float(r['percent_never_married_as_printed']) for r in tsv('census_2000_brief.tsv') if r['sex'] == sex})
    s.update({y: 100 * v[1] / v[0] for (y, x, a), v in acs().items() if x == sex and a == '35 to 44'}); return dict(sorted(s.items()))
def alone(): return [(int(r['year_as_printed'][:4]), r['year_as_printed'], float(r['men_living_alone_percent']), float(r['women_living_alone_percent']), int(r['men_thousands'])) for r in tsv('cps_ad3_35_64.tsv')][::-1]
def living(): return {r['living']: int(r['men']) for r in tsv('acs2024_never_married_men_35_44_live_with.tsv')}
def tables():
    c, a = census(), acs(); out = {}
    rows = [['year', 'source', 'men_35_to_44', 'never_married', 'percent']]
    for y, p in series().items():
        v = c.get((y, 'men', '35 to 44')) or a.get((y, 'men', '35 to 44')) or (22797615, '')
        rows.append([y, 'census' if y <= 2000 else 'American Community Survey', v[0], v[1], f'{p:.1f}'])
    out['1_men_35_to_44_never_married_1890_2025.tsv'] = rows
    g = [['group', 'percent_1970', 'percent_2025']]
    for s, b in (('men', '35 to 44'), ('men', '45 to 54'), ('women', '35 to 44')): x, z = c[1970, s, b], a[2025, s, b]; g.append([f'{s} {b}', f'{100 * x[1] / x[0]:.1f}', f'{100 * z[1] / z[0]:.1f}'])
    out['2_then_and_now.tsv'] = g
    l = living(); n = l['all never-married men 35 to 44']
    out['3_who_they_live_with_2024.tsv'] = [['living', 'men', 'percent']] + [[k, v, f'{100 * v / n:.1f}'] for k, v in l.items() if not k.startswith(('all', 'answers'))]
    out['4_living_alone_at_35_to_64_1967_2023.tsv'] = [['year_as_printed', 'men_percent', 'women_percent']] + [[q, m, w] for _, q, m, w, _ in alone()]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    s, a, c, l = series(), acs(), census(), living(); pc = lambda t: 100 * t[1] / t[0]
    ok('men 35 to 44 never married, 1970', round(s[1970], 1), 7.9); ok('one in how many, 1970', round(100 / s[1970]), 13)
    ok('men 35 to 44 never married, 2025', round(s[2025], 1), 31.5); ok('one in how many, 2025', round(100 / s[2025], 1), 3.2); ok('how many men, 2025', a[2025, 'men', '35 to 44'][1], 7158430)
    ok('margin 2025, points', round(a[2025, 'men', '35 to 44'][2], 1), 0.3)
    ok('highest census share 1890 to 1990', max((round(p, 1), y) for y, p in s.items() if y <= 1990), (17.0, 1900))
    y = [k for k in s if k >= 2010]; ok('higher in every yearly count since 2010', all(s[q] > s[p] for p, q in zip(y, y[1:])), True); ok('yearly counts 2010 to 2025', len(y), 15)
    ok('men 45 to 54, 1970 and 2025', (round(pc(c[1970, 'men', '45 to 54'])), round(pc(a[2025, 'men', '45 to 54']))), (6, 18))
    ok('women 35 to 44, 1970 and 2025', (round(pc(c[1970, 'women', '35 to 44'])), round(pc(a[2025, 'women', '35 to 44']))), (6, 26))
    n = l['all never-married men 35 to 44']; ok('the five ways of living add up', sum(v for k, v in l.items() if not k.startswith(('all', 'answers'))), n); ok('no partner in the household, 2024, percent', round(100 * (1 - l['with a partner'] / n), 1), 76.8)
    ok('person file and printed table agree for 2024 within 0.2 points', abs(100 * n / l['all men 35 to 44'] - s[2024]) < .2, True)
    A = {q[0]: q for q in alone()}; ok('men 35 to 64 living alone, 1970 and 2023', (A[1970][2], A[2023][2]), (5.4, 13.0)); ok('women 35 to 64 living alone, 1970 and 2023', (A[1970][3], A[2023][3]), (8.5, 11.5))
    ok('men above women in every year since 1995', all(q[2] > q[3] for q in alone() if q[0] >= 1995), True); ok('women above men in every year to 1991', all(q[3] >= q[2] for q in alone() if q[0] <= 1991), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
