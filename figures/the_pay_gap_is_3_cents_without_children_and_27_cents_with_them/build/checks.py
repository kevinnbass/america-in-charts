"""called by count.py --check: every table again, the main numbers, and each number of README.md and ALT.txt"""
import csv, os, re
def run(tables, cut, R, read, ROOT):
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    new = tables()
    for n, x in new.items(): ok('table made again, same text: ' + n, os.path.exists(f'{ROOT}/tables/{n}') and read(f'{ROOT}/tables/{n}') == x)
    t = {n[0]: list(csv.DictReader(x.splitlines(), delimiter='\t')) for n, x in new.items()}; y = {int(r['year']): r for r in t['1']}; W, M = 'women_per_100_of_men_no_children', 'mothers_per_100_of_fathers'
    PAIR = {W: ('women_no_children', 'men_no_children'), M: ('mothers', 'fathers')}
    f = lambda r, k: 100 * float(r[PAIR[k][0]]) / float(r[PAIR[k][1]]) if k in PAIR else float(r[k])          # from the dollars, so nothing is rounded twice
    ok('2025, four groups', [y[2025][k] for k in ('men_no_children', 'women_no_children', 'fathers', 'mothers')], ['63089', '61205', '83741', '61151'])
    ok('1997, four groups', [y[1997][k] for k in ('men_no_children', 'women_no_children', 'fathers', 'mothers')], ['30217', '27161', '36602', '23931'])
    ok('cents 1997 and 2025', [round(f(y[q], k)) for q in (1997, 2025) for k in (W, M)], [90, 65, 97, 73])
    d = [f(r, W) - f(r, M) for r in t['1']]; ok('distance, smallest and largest year', [round(min(d)), round(max(d))], [18, 31]); ok('years', len(d), 29)
    ok('average 2021 to 2025', [round(sum(f(y[q], k) for q in range(2021, 2026)) / 5) for k in (W, M)], [97, 74])
    ok('within half a cent of table P-40 in every year', max(abs(f(r, 'everybody_our_count') - f(r, 'everybody_census_table_p40')) for r in t['1']) <= .5 + 1e-9)
    o = {r['who']: r for r in t['2'] if r['year'] == '2025'}; ok('other cuts 2025', [round(f(r, k)) for r in o.values() for k in (W, M)], [97, 73, 94, 71, 88, 70, 89, 69, 99, 74, 90, 72, 85, 75])
    s = o['25 to 44, same mix of ages in each group']; ok('same ages: mothers against women, fathers against men', [round(100 * f(s, 'mothers') / f(s, 'women_no_children') - 100), round(100 * f(s, 'fathers') / f(s, 'men_no_children') - 100)], [-8, 21])
    w = t['3'][-1]; ok('full time all year 2025', [round(f(w, k + '_percent')) for k in ('mothers', 'women_no_children', 'fathers', 'men_no_children')], [51, 64, 84, 70])
    q = [r for r in t['4'] if r['state'] != 'United States']; ok('states', len(q), 51); ok('smallest distance in a state, cents', round(min(f(r, W) - f(r, M) for r in q), 1), 8.0)
    ok('states with 100 or more', [(r['state'], round(f(r, W))) for r in q if f(r, W) >= 100], [('New York', 102), ('California', 100)]); ok('last three', sorted((round(f(r, W)), r['state']) for r in q)[:3], [(85, 'Wyoming'), (87, 'Louisiana'), (87, 'North Dakota')])
    ok('larger survey 2024', [t['5'][0][W], t['5'][0][M]], ['93.6', '74.7']); g = t['6'][-1]; ok('degrees 2025', [round(f(g, 'bachelor_percent_' + k)) for k in ('women_no_children', 'men_no_children')], [59, 44])
    ok('ages 2025', [g['mean_age_' + k] for k in ('men_no_children', 'women_no_children', 'fathers', 'mothers')], ['33.0', '32.7', '36.8', '36.6'])
    x = read(f'{ROOT}/README.md') + read(f'{ROOT}/ALT.txt')
    ok('numbers missing from the page', [n for n in ('$63,089', '$61,205', '$83,741', '$61,151', '$30,217', '$27,161', '$36,602', '$23,931', '97 cents', '73 cents', '90 cents', '65 cents', '94 cents', '51%', '64%', '84%', '70%', '8% less', '21% more', '59%', '44%') if n not in x], [])
    v = cut({**R()}[2025], 2025); g2 = [r if r[1] == 1 else [r[0], 1, *r[2:]] for r in R()[2025]]                                   # control: with all marked as men the test must fail
    try: failed = cut(g2, 2025)[0] != v[0]
    except Exception: failed = True
    ok('control: a wrong file is noticed', failed)
    print('CHECK OK' if not bad else f'{bad} BAD'); return 1 if bad else 0
