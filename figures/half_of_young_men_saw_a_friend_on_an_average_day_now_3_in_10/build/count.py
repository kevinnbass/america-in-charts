#!/usr/bin/env python3
"""Young men and their friends: makes the tables from sources/ and checks every number of the post (Python 3, nothing else).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = [(int(r['year']), r['sex'], r['age'], r['school'], float(r['weight']), *(int(r[k]) for k in ('friend_min', 'alone_min', 'alone_at_home_min', 'games_min', 'games_with_friend_min'))) for r in tsv('diaries_15_to_24.tsv')]
def pick(a, z, sex=None, school=None, age=None): return [r for r in ROWS if a <= r[0] <= z and (sex is None or r[1] == sex) and (school is None or r[3] == school) and (age is None or r[2] == age)]
def mean(rows, f): return sum(r[4] * f(r) for r in rows) / sum(r[4] for r in rows)
def saw(rows): return 100 * mean(rows, lambda r: r[5] > 0)
friend, alone, home, games, gfriend = ((lambda rows, k=k: mean(rows, lambda r: r[k])) for k in (5, 6, 7, 8, 9))
THEN, MID, NOW = (2003, 2005), (2017, 2019), (2023, 2025)
def people(rows, years): return sum(r[4] for r in rows) / 365 / years      # weights are person-days
def table(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    h = ['diaries', 'saw_a_friend_percent', 'with_friends_min', 'alone_min', 'alone_at_home_min', 'games_min']; f = lambda s: [len(s), f'{saw(s):.1f}', *(f'{g(s):.0f}' for g in (friend, alone, home, games))]
    y = [['year', 'sex'] + h] + [[q, x] + f(pick(q, q, x)) for x in ('men', 'women') for q in range(2003, 2026)]
    t = [['years', 'sex'] + h] + [[f'{q} to {q + 2}', x] + f(pick(q, q + 2, x)) for x in ('men', 'women') for q in range(2003, 2024)]
    g = [['group', 'years'] + h]
    for n, k in (('men', {}), ('women', {'sex': 'women'}), ('men 15 to 19', {'age': '15 to 19'}), ('men 20 to 24', {'age': '20 to 24'}), ('men in high school', {'school': 'high school'}), ('men in college', {'school': 'college'}), ('men not in school', {'school': 'not in school'})):
        for a, z in (THEN, MID, NOW): g.append([n, f'{a} to {z}'] + f(pick(a, z, **{'sex': 'men', **k})))
    return {'1_every_year.tsv': table(y), '2_three_years_together.tsv': table(t), '3_then_and_now.tsv': table(g)}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    a, m, z = (pick(*p, 'men') for p in (THEN, MID, NOW)); wa, wz = (pick(*p, 'women') for p in (THEN, NOW))
    ok('men 15 to 24 who saw a friend, percent', [round(saw(x)) for x in (a, m, z)], [49, 40, 29]); ok('diaries of men', [len(x) for x in (a, m, z)], [2637, 1135, 783])
    ok('women, percent', [round(saw(x)) for x in (wa, wz)], [44, 23])
    ok('men who see no friend, a day, millions', round(people(z, 3) * (1 - saw(z) / 100) / 1e6, 1), 15.6)
    ok('men not in school, percent', [round(saw(pick(*p, 'men', 'not in school'))) for p in (THEN, NOW)], [42, 18])
    ok('alone at home, minutes', [round(home(x)) for x in (a, z)], [161, 269]); ok('alone, minutes', [round(alone(x)) for x in (a, z)], [251, 337])
    ok('games, minutes', [round(games(x)) for x in (a, z)], [36, 84]); ok('games with a friend in the room, minutes', [round(gfriend(x), 1) for x in (a, z)], [10.5, 3.5])
    s = {q: saw(pick(q, q, 'men')) for q in range(2003, 2026)}; ok('every year since 2020 below every year before', max(v for q, v in s.items() if q >= 2020) < min(v for q, v in s.items() if q < 2020), True)
    d = [round(alone(pick(int(r['year']), int(r['year']))) - float(r['alone_min']), 2) for r in tsv('time_alone_both_sexes_published.tsv')]; ok('time alone, both sexes, 23 years: biggest gap to a published count of the Bureau\'s variable, minutes', max(map(abs, d)) if len(d) == 23 else 'years missing', 0.0)
    e = [friend(pick(int(r['year']), int(r['year']))) - float(r['friends_only_min']) for r in tsv('time_alone_both_sexes_published.tsv')]; ok('our count of friend time is above friends alone in every year', min(e) > 0, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
