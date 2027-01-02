#!/usr/bin/env python3
"""Saturday at 9 p.m., people aged 15 to 34: makes the tables from sources/ and checks every number of the page and the cards (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers; exit 1 on any difference
Letters in the source table: S asleep; else place (H at home, O someone else's home, B bar or restaurant, W work, T on the way, E elsewhere, N not recorded)
and company (a alone, f a friend or neighbor was there, o others, n not asked). So 'Ha' is: awake at home, nobody in the room."""
import csv, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/saturday_15_to_34.tsv', encoding='utf-8') as f: ROWS = list(csv.DictReader(f, delimiter='\t'))
for r in ROWS: r['year'] = int(r['year']); r['weight'] = float(r['weight'])
THEN, MID, NOW = (2003, 2007), (2015, 2019), (2021, 2025); ERAS = (THEN, (2008, 2012), MID, NOW, (2023, 2025))
STEPS = ((2003, 2005), (2006, 2008), (2009, 2011), (2012, 2014), (2015, 2017), (2018, 2019), (2021, 2022), (2023, 2025))
def pick(p, sex='men', f=lambda r: True): return [r for r in ROWS if p[0] <= r['year'] <= p[1] and r['year'] != 2020 and r['sex'] == sex and f(r)]
def share(rows, f): return 100 * sum(r['weight'] for r in rows if f(r)) / sum(r['weight'] for r in rows)
def margin(rows, f):
    """95% margin in points, from the weights of the diaries (not the Bureau's replicate weights)"""
    p = share(rows, f) / 100; return 196 * math.sqrt(sum((r['weight'] * (bool(f(r)) - p)) ** 2 for r in rows)) / sum(r['weight'] for r in rows)
def empty(r, h='h21'): return r[h] == 'Ha'
def friend(r, h='h21'): return r[h][-1] == 'f'
def house(r): return r['h21'][0] == 'O'
def stayed(r): return r['only_at_home_6_to_12'] == '1'
def evening(r): return r['friend_6_to_12'] == '1'
WHERE = (('awake at home, nobody in the room', empty), ('awake at home with others', lambda r: r['h21'] in ('Ho', 'Hf')), ('asleep', lambda r: r['h21'] == 'S'), ("in someone else's home", house), ('in a bar or restaurant', lambda r: r['h21'][0] == 'B'),
         ('at work', lambda r: r['h21'][0] == 'W'), ('on the way', lambda r: r['h21'][0] == 'T'), ('elsewhere', lambda r: r['h21'][0] == 'E'), ('washing and dressing, place or company not recorded', lambda r: r['h21'][0] == 'N' or r['h21'] == 'Hn'))
DOING = (('watching TV or movies', ('Television and movies (not religious)', 'Television (religious)')), ('playing games', ('Playing games',)), ('on the computer for fun, games not counted', ('Computer use for leisure (exc. Games)',)), ('on the phone with a friend or neighbor', ('Telephone calls to/from friends, neighbors, or acquaintances',)))
GROUPS = (('men 15 to 19', lambda r: r['age'] == '15-19'), ('men 20 to 24', lambda r: r['age'] == '20-24'), ('men 25 to 29', lambda r: r['age'] == '25-29'), ('men 30 to 34', lambda r: r['age'] == '30-34'), ('men with a wife or partner at home', lambda r: r['partner_at_home'] == '1'), ('men without', lambda r: r['partner_at_home'] == '0'), ('men who live alone', lambda r: r['lives_alone'] == '1'), ('men who live with others', lambda r: r['lives_alone'] == '0'))
def name(p): return f'{p[0]} to {p[1]}'
def doing(rows, k): return share([r for r in rows if empty(r)], lambda r: r['doing_at_9_pm'] in dict(DOING)[k])
def people(p, f): return sum(r['weight'] for r in pick(p) if f(r)) / (sum(366 if y % 4 == 0 else 365 for y in range(p[0], p[1] + 1)) / 7) / 1e6      # weights are person-days
def table(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    n = lambda x: f'{x:.1f}'; two = lambda s: [n(share(s, friend)), n(margin(s, friend)), n(share(s, empty)), n(margin(s, empty))]; h = ['with_a_friend_percent', 'margin_points', 'home_nobody_in_the_room_percent', 'margin_points']
    return {
        '1_where_they_were_at_9_pm.tsv': table([['at_9_pm_on_a_saturday', 'sex'] + [name(p).replace(' ', '_') for p in ERAS]] + [[w, s] + [n(share(pick(p, s), f)) for p in ERAS] for s in ('men', 'women') for w, f in WHERE + (('with a friend or neighbor, any place', friend), ('did not leave home from 6 to midnight', stayed), ('with a friend at any time from 6 to midnight', evening))] + [['diaries', s] + [len(pick(p, s)) for p in ERAS] for s in ('men', 'women')]),
        '2_step_by_step.tsv': table([['years', 'sex', 'diaries'] + h] + [[name(p), s, len(pick(p, s))] + two(pick(p, s)) for s in ('men', 'women') for p in STEPS]),
        '3_every_year.tsv': table([['year', 'sex', 'diaries'] + h] + [[y, s, len(pick((y, y), s))] + two(pick((y, y), s)) for s in ('men', 'women') for y in range(2003, 2026) if y != 2020]),
        '4_hour_by_hour_men.tsv': table([['hour', 'years', 'with_a_friend_percent', 'home_nobody_in_the_room_percent']] + [[f'{k - 12} p.m.' if k < 24 else 'midnight', name(p), n(share(pick(p), lambda r: friend(r, f'h{k}'))), n(share(pick(p), lambda r: empty(r, f'h{k}')))] for k in range(18, 25) for p in (THEN, MID, NOW)]),
        '5_groups_of_men.tsv': table([['group', 'years', 'diaries'] + h] + [[g, name(p), len(pick(p, 'men', f))] + two(pick(p, 'men', f)) for g, f in GROUPS for p in (THEN, NOW)]),
        '6_what_men_in_an_empty_room_were_doing.tsv': table([['main_thing_at_9_pm', 'years', 'percent', 'men_in_an_empty_room_asked']] + [[k, name(p), n(doing(pick(p), k)), sum(map(empty, pick(p)))] for k, _ in DOING for p in (THEN, NOW)])}
def page_rows():
    a, b, c, d = (pick(THEN), pick(MID), pick(NOW), pick((2023, 2025))); w = [pick(p, 'women') for p in (THEN, MID, NOW, (2023, 2025))]; P = lambda f, s: ' | '.join(f'{share(x, f):.0f}%' for x in s)
    return [f'| Men with a friend | {P(friend, (a, b, c, d))} |', f'| Men awake at home, nobody in the room | {P(empty, (a, b, c, d))} |', f"| Men in someone else's home | {P(house, (a, b, c, d))} |", f'| Men who did not leave home from 6 to midnight | {P(stayed, (a, b, c, d))} |',
            f'| Women with a friend | {P(friend, w)} |', f'| Women awake at home, nobody in the room | {P(empty, w)} |', f"| Men asked | {' | '.join(f'{len(x):,}' for x in (a, b, c, d))} |", f"| Women asked | {' | '.join(f'{len(x):,}' for x in w)} |"]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: ok('the table on the page', [l for l in f.read().splitlines() if l.startswith(('| Men', '| Women'))], page_rows())
    a, m, z = pick(THEN), pick(MID), pick(NOW); wa, wz = pick(THEN, 'women'), pick(NOW, 'women'); R = lambda f, *s: [round(share(x, f)) for x in s]
    ok('men asked', [len(a), len(m), len(z)], [2375, 1333, 885]); ok('women asked', [len(wa), len(wz)], [3062, 979])
    ok('men with a friend at 9, percent', R(friend, a, z), [22, 11]); ok('men awake at home, nobody in the room', R(empty, a, z), [15, 30])
    ok('half and twice, to a tenth', [round(share(z, friend) / share(a, friend), 1), round(share(z, empty) / share(a, empty), 1)], [0.5, 2.0])
    ok('women with a friend; in an empty room', R(friend, wa, wz) + R(empty, wa, wz), [18, 10, 12, 20])
    ok("in someone else's home: one man in", [round(100 / share(x, house)) for x in (a, z)], [7, 16])
    ok('did not leave home from 6 to midnight: under 30 percent, then almost half', [round(share(x, stayed)) for x in (a, z)], [29, 48])
    ok('men in an empty room on an average Saturday, millions', round(people(NOW, empty)), 13)
    ok('what they were doing, percent', [round(doing(z, k)) for k in ('playing games', 'watching TV or movies')], [23, 39])
    ok('men in an empty room in 2018 and 2019, in 2023 to 2025', R(empty, pick((2018, 2019)), pick((2023, 2025))), [24, 32])
    ok('the nine places make 100 percent, and each row stands in one', all(sum(f(r) for _, f in WHERE) == 1 for r in ROWS))
    ok('the change is larger than both margins together', share(z, empty) - share(a, empty) > margin(z, empty) + margin(a, empty) and share(a, friend) - share(z, friend) > margin(z, friend) + margin(a, friend))
    y = {q: (share(pick((q, q)), friend), share(pick((q, q)), empty)) for q in range(2003, 2026) if q != 2020}
    ok('every year to 2015 more men with a friend than in an empty room', all(f > e for q, (f, e) in y.items() if q <= 2015)); ok('every year since 2017 but one the other way round; the exception', [q for q, (f, e) in y.items() if q >= 2017 and f >= e], [2017])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    print('\n'.join(page_rows()))
