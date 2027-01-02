#!/usr/bin/env python3
"""Steps a day and the walk to school: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
N = {r['key']: float(r['value']) for r in tsv('numbers_and_passages.tsv')}
KIDS = [(int(r['age']), r['SCHTRN1_usual_transport_to_school'], float(r['WTPERFIN_person_weight'])) for r in tsv('nhts_2022_children_5_to_17.tsv')]
WALK, BIKE = '20', '18'
def asked(lo, hi): return [(c, w) for a, c, w in KIDS if lo <= a <= hi and int(c) > 0]
def share(lo, hi, codes): q = asked(lo, hi); return 100 * sum(w for c, w in q if c in codes) / sum(w for _, w in q)
def rough_error(lo, hi):
    q = asked(lo, hi); n = sum(w for _, w in q) ** 2 / sum(w * w for _, w in q); p = share(lo, hi, (WALK, BIKE)) / 100; return 100 * (p * (1 - p) / n) ** .5
def k8_1969():
    t = {r['grade_level']: (float(r['walk_or_bicycle_percent']), int(r['students_thousands'])) for r in tsv('school_1969_table_1.tsv')}
    mean = lambda g: sum(t[k][0] * t[k][1] for k in g) / sum(t[k][1] for k in g)
    return mean(['Elementary', 'Intermediate']), mean(['Elementary', 'Intermediate', 'Senior']), sum(t[k][1] for k in ('Elementary', 'Intermediate', 'Senior')), t['All grades']
SCHOOL = [(1969, N['school_1969']), (2009, N['school_2009']), (2017, N['school_2017']), (2022, share(5, 14, (WALK, BIKE)))]
def tables():
    g = lambda k: f'{N[k]:g}'
    t = {'1_steps_a_day.tsv': [['who', 'steps_a_day', 'how_measured', 'when'],
            ['Amish men, southern Ontario', g('amish_men_steps'), 'pedometer', 'published 2004'], ['Amish women, southern Ontario', g('amish_women_steps'), 'pedometer', 'published 2004'],
            ['American adults', g('us_adults_steps_pedometer'), 'pedometer', '2003'], ['American adults, low-effort steps left out', g('us_adults_steps_hip_2005_2006_censored'), 'accelerometer', '2005-2006'],
            ['American adults, all steps', g('us_adults_steps_hip_2005_2006_all'), 'accelerometer', '2005-2006'], ['American adults', g('us_adults_steps_wrist_2011_2014'), 'wrist accelerometer', '2011-2014']],
         '2_the_amish_week.tsv': [['hours_a_week_by_their_own_report', 'men', 'women']] + [[k, g('amish_men_' + k), g('amish_women_' + k)] for k in ('vigorous', 'moderate', 'walking')],
         '3_walked_or_biked_to_school_k8.tsv': [['year', 'percent', 'from']] + [[y, f'{p:.0f}' if y < 2022 else f'{p:.1f}', 'printed by the National Center for Safe Routes to School' if y < 2022 else f'counted from the survey file, ages 5 to 14, {len(asked(5, 14))} children'] for y, p in SCHOOL],
         '4_jobs_and_calories.tsv': [['what', 'then', 'later'], ['private jobs with at least moderate effort, percent, 1960 and 2008', g('jobs_moderate_1960'), g('jobs_moderate_2008')], ['calories a day eaten by adults, 1971-1975 and 2009-2010', g('calories_1971_75'), g('calories_2009_10')]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('steps: Amish men, Amish women, American adults', [N[k] for k in ('amish_men_steps', 'amish_women_steps', 'us_adults_steps_pedometer')], [18425, 14196, 5117])
    ok('men against American adults, pedometer and wrist', [f"{N['amish_men_steps'] / N[k]:.1f}" for k in ('us_adults_steps_pedometer', 'us_adults_steps_wrist_2011_2014')], ['3.6', '2.1'])
    ok('moderate effort in an average day, minutes, more than 150', (f"{N['amish_men_moderate'] * 60 / 7:.0f}", N['amish_men_moderate'] * 60 / 7 > N['advice_2008']), ('367', True))
    a, b, n, t = k8_1969(); ok('1969 from the original table: K-8 and all grades', (f'{a:.0f}', f'{b:.0f}', n), ('48', '42', 49883)); ok('1969 total as printed', t, (42.0, 49883))
    ok('2022, ages 5 to 14: children asked', len(asked(5, 14)), 1689); ok('2022 walked, biked, both', [f'{share(5, 14, c):.1f}' for c in ((WALK,), (BIKE,), (WALK, BIKE))], ['8.2', '1.5', '9.7'])
    ok('2022, ages 5 to 17, both', f'{share(5, 17, (WALK, BIKE)):.1f}', '10.7'); ok('rough standard error, 2022', f'{rough_error(5, 14):.1f}', '1.3')
    ok('calories more', N['calories_2009_10'] - N['calories_1971_75'], 240); ok('jobs', [N['jobs_moderate_1960'], N['jobs_moderate_2008']], [48, 20])
    ok('weight of men in pounds', [f"{N[k] * 2.20462:.0f}" for k in ('us_men_weight_1960_62', 'us_men_weight_2003_06')], ['170', '202'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
