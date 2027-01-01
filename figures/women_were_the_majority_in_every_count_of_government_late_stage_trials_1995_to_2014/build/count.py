#!/usr/bin/env python3
"""Women and men in the government's late-stage medical trials: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def three(n): return {int(r['year']): tuple(int(r[k]) for k in ('women', 'men', 'not_stated')) for r in read(n)}
LATE, ALL = three('late_stage_1995_2012.tsv'), three('all_research_1995_2012.tsv')
GAO = {(r['kind'], int(r['year'])): tuple(float(r[k]) for k in ('women', 'men', 'not_stated')) for r in read('gao_2011_2014_percent.tsv')}
ONE = {int(r['year']): tuple(int(r[k]) for k in ('people_in_women_only_trials', 'people_in_men_only_trials', 'women_in_the_other_trials', 'men_in_the_other_trials')) for r in read('late_stage_one_sex_trials_2003_2012.tsv')}
INST = read('institutes_late_stage_2022_2024.tsv')
def pct(v): return tuple(100 * x / sum(v) for x in v)
def added(year, without=()):
    """the institutes' late-stage trials of one year, added up: women, men, not stated"""
    return tuple(sum(int(r[k]) for r in INST if int(r['year']) == year and r['short'] not in without) for k in ('women', 'men', 'not_stated'))
def official():
    """percent of the 20 printed yearly counts, 1995 to 2014: women, men, not stated"""
    d = {y: pct(v) for y, v in LATE.items()}; d.update({y: GAO['late_stage', y] for y in (2013, 2014)}); return d
def research():
    d = {y: pct(v) for y, v in ALL.items()}; d.update({y: GAO['all_research', y] for y in (2013, 2014)}); return d
OFF, RES = official(), research()
def f(x): return f'{x:.1f}'
def tables():
    T = {'1_late_stage_trials_1995_2014.tsv': [['year', 'women', 'men', 'not_stated', 'women_percent', 'men_percent', 'not_stated_percent', 'women_percent_all_research']] + [[y, *(LATE.get(y) or ('not printed',) * 3), *map(f, OFF[y]), f(RES[y][0])] for y in sorted(OFF)],
         '2_trials_of_one_sex_and_the_others_2003_2012.tsv': [['year', 'people_in_women_only_trials', 'people_in_men_only_trials', 'women_only_per_men_only', 'women_in_the_other_trials', 'men_in_the_other_trials', 'women_percent_in_the_other_trials']] + [[y, *v[:2], f(v[0] / v[1]), *v[2:], f(100 * v[2] / (v[2] + v[3]))] for y, v in sorted(ONE.items())],
         '3_institutes_added_up_2022_2024.tsv': [['year', 'what', 'women', 'men', 'not_stated', 'women_percent', 'men_percent']] + [[y, n, *added(y, w), f(pct(added(y, w))[0]), f(pct(added(y, w))[1])] for y in (2022, 2023, 2024) for n, w in (('all institutes', ()), ('without the cancer institute', ('NCI',)), ('without the cancer and the child health institute', ('NCI', 'NICHD')), ('without the institute on aging', ('NIA',)))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {y} | {f(OFF[y][0])}% | {f(OFF[y][1])}% | {f(OFF[y][2])}% | {f"{LATE[y][0]:,}" if y in LATE else "not printed"} | {f"{LATE[y][1]:,}" if y in LATE else "not printed"} | {f(RES[y][0])}% |' for y in sorted(OFF)]
    for y in (2022, 2023, 2024):
        a = added(y); o.append(f'| {y} | {a[0]:,} | {a[1]:,} | {a[2]:,} | {f(pct(a)[0])}% | {f(pct(added(y, ("NCI",)))[0])}% | {f(pct(added(y, ("NCI", "NICHD")))[0])}% |')
    o += [f'| {r["institute"]} | {int(r["women"]):,} | {int(r["men"]):,} | {int(r["not_stated"]):,} | {f(pct((int(r["women"]), int(r["men"]), int(r["not_stated"])))[0]) + "%" if int(r["women"]) + int(r["men"]) else "no one"} |' for r in INST if r['year'] == '2024']
    return o + [f'| {y} | {v[0]:,} | {v[1]:,} | {f(v[0] / v[1])} | {v[2]:,} | {v[3]:,} | {f(100 * v[2] / (v[2] + v[3]))}% |' for y, v in sorted(ONE.items())]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as h: ok('table ' + n, h.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as h: page = h.read().splitlines()
    ok('rows of the tables on the page', [l for l in page if l.startswith('| ') and not l.startswith(('| Year', '| Institute'))] == page_rows())
    ok('printed yearly counts', sorted(OFF), list(range(1995, 2015)))
    ok('years in which women were more than half', sum(v[0] > 50 for v in OFF.values()), 20)
    ok('lowest, years', (f(min(v[0] for v in OFF.values())), [y for y in OFF if f(OFF[y][0]) == '53.0']), ('53.0', [2009, 2010]))
    ok('highest, year', (f(max(v[0] for v in OFF.values())), max(OFF, key=lambda y: OFF[y][0])), ('74.8', 1998))
    ok('all research, years with more than half, lowest', (sum(v[0] > 50 for v in RES.values()), f(min(v[0] for v in RES.values()))), (20, '51.7'))
    ok('the auditors print the same percent for 2011 and 2012', all([f(x) for x in pct(D[y])[:2]] == [f(x) for x in GAO[k, y][:2]] for k, D in (('late_stage', LATE), ('all_research', ALL)) for y in (2011, 2012)))
    ok('women: one-sex trials and the others add up to all', all(ONE[y][0] + ONE[y][2] == LATE[y][0] for y in ONE))
    ok('men: one-sex trials and the others add up to all', all(ONE[y][1] + ONE[y][3] == LATE[y][1] for y in ONE))
    ok('2012, people in women-only and men-only trials', ONE[2012][:2], (58916, 10288))
    ok('women-only trials had more people than men-only trials, years of 10', sum(v[0] > v[1] for v in ONE.values()), 10)
    ok('trials with both, ten years added up, percent women and men', [f(100 * sum(v[i] for v in ONE.values()) / sum(v[2] + v[3] for v in ONE.values())) for i in (2, 3)], ['51.1', '48.9'])
    ok('trials with both, years in which women, men were more', (sum(v[2] > v[3] for v in ONE.values()), sum(v[2] < v[3] for v in ONE.values()), sum(v[2] == v[3] for v in ONE.values())), (3, 7, 0))
    ok('2024, women, men, not stated', added(2024), (568134, 254847, 3435))
    ok('2024, percent women; without cancer; without cancer and child health', [round(pct(added(2024, w))[0]) for w in ((), ('NCI',), ('NCI', 'NICHD'))], [69, 61, 58])
    i = [(int(r['women']), int(r['men'])) for r in INST if r['year'] == '2024']
    ok('2024, institutes with more women, more men, the same, no one', (sum(a > b for a, b in i), sum(a < b for a, b in i), sum(a == b > 0 for a, b in i), sum(a == b == 0 for a, b in i)), (12, 7, 0, 1))
    ok('percent women 2022, 2023', [f(pct(added(y))[0]) for y in (2022, 2023)], ['51.1', '66.3'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as h: h.write(x)
    if '--rows' in sys.argv: print('\n'.join(page_rows()))
