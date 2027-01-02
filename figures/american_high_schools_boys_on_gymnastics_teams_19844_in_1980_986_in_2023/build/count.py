#!/usr/bin/env python3
"""Boys on gymnastics and video game teams at American high schools: makes the tables from sources/ and checks the numbers.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
GYM = {int(r['spring']): r for r in tsv('gymnastics_by_school_year.tsv')}
GAME = {int(r['spring']): r for r in tsv('video_game_teams.tsv')}
STATE = {}
for r in tsv('boys_gymnastics_by_state.tsv'): STATE.setdefault(int(r['spring']), {})[r['state']] = int(r['boys'])
YEARS = sorted(GYM)
def n(y, k='boys', t=GYM): return int(t[y][k])
def left(k): return 100 * n(2023, k) / n(1980, k)
def tables():
    a = [['school_year', 'boys_schools', 'boys_gymnastics', 'girls_schools', 'girls_gymnastics', 'boys_video_game_teams', 'schools_with_boys_on_video_game_teams']]
    for y in YEARS: g = GAME.get(y); a.append([GYM[y]['school_year'], n(y, 'boys_schools'), n(y), n(y, 'girls_schools'), n(y, 'girls'), g['boys'] if g else '', g['boys_schools'] if g else ''])
    b = [['who', '1979-80', '2022-23', 'left_percent', 'gone_percent']] + [[k, n(1980, k), n(2023, k), f'{left(k):.1f}', f'{100 - left(k):.1f}'] for k in ('boys', 'girls')]
    ys = sorted(STATE); c = [['state'] + [f'{y-1}-{str(y)[2:]}' for y in ys]] + [[s] + [STATE[y].get(s, '') for y in ys] for s in sorted({s for y in ys for s in STATE[y]})]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in (('1_teams_by_school_year.tsv', a), ('2_boys_and_girls_1980_2023.tsv', b), ('3_boys_gymnastics_by_state.tsv', c))}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    ok('school years without a survey', [y for y in range(1979, 2027) if y not in GYM], [2020, 2021])
    ok('boys, 1980, 2023, 2024, 2026', [n(y) for y in (1980, 2023, 2024, 2026)], [19844, 986, 104, 237])
    ok('girls, 1980, 2023, 2026', [n(y, 'girls') for y in (1980, 2023, 2026)], [62142, 15523, 14591])
    ok('left in 2023, percent of 1980, boys and girls', [f'{left(k):.1f}' for k in ('boys', 'girls')], ['5.0', '25.0'])
    ok('boys on video game teams', [n(y, 'boys', GAME) for y in sorted(GAME)], [20001, 23041, 25651, 23276])
    ok('boys and girls add to the printed total', all(n(y) + n(y, 'girls') == int(GYM[y]['printed_total']) for y in YEARS if GYM[y]['printed_total']) and all(n(y, 'boys', GAME) + n(y, 'girls', GAME) == int(GAME[y]['printed_total']) for y in GAME))
    ok('the States add to the national count', all(sum(STATE[y].values()) == n(y) for y in STATE))
    ok('number of States', [len(STATE[y]) for y in sorted(STATE)], [36, 8, 7, 9, 5])
    ok('Illinois by year', [STATE[y].get('Illinois') for y in sorted(STATE)], [1500, 800, None, None, None]); ok('Louisiana 2026', STATE[2026]['Louisiana'], 210)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
