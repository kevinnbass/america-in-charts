#!/usr/bin/env python3
"""Couples who met through family, friends or church: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
C = tsv('stories_by_survey_period_and_age.tsv'); THREE = 'family_friends_or_church'; YOUNG = 'before 30'; OLD, NEW = '1950s', '2015 to 2022'
PER = ['1940s', '1950s', '1960s', '1970s', '1980s', '1990s', '2000s', '2010 to 2014', '2015 to 2022']; WAYS = [THREE, 'family', 'friends', 'church', 'school', 'college', 'coworkers', 'neighbors', 'bar_or_restaurant', 'online']
def pick(per, age=None, surveys=None): return [r for r in C if r['years_they_met'] == per and (age is None or r['person_met_partner'] == age) and (surveys is None or r['survey'] in surveys)]
def share(way, per, **k): r = pick(per, **k); return 100 * sum(float(x[way]) for x in r) / sum(float(x['weighted_people']) for x in r)
def people(per, **k): return sum(int(x['people']) for x in pick(per, **k))
def tables():
    L = lambda **k: [[p, people(p, **k)] + [f'{share(w, p, **k):.1f}' for w in WAYS] for p in PER]; H = ['years_they_met', 'people'] + [w + '_percent' for w in WAYS]; one = []
    for n, s in (('2009', ('2009',)), ('2017, 2020 and 2022', ('2017', '2020', '2022'))): one += [[n, p, people(p, surveys=s)] + [f'{share(w, p, surveys=s):.1f}' for w in (THREE, 'family', 'friends', 'online')] for p in PER if people(p, surveys=s) >= 20]
    T = {'1_how_couples_met_by_years_they_met.tsv': [H] + L(), '2_only_people_who_met_their_partner_before_30.tsv': [H] + L(age=YOUNG), '3_the_two_groups_of_people_asked_side_by_side.tsv': [['surveys', 'years_they_met', 'people', THREE + '_percent', 'family_percent', 'friends_percent', 'online_percent']] + one}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    S = lambda w, *p, **k: [round(share(w, x, **k)) for x in p]; new = ('2017', '2020', '2022')
    ok('family, friends or church, 1950s and 2015 to 2022', S(THREE, OLD, NEW), [52, 27]); ok('the cards: the three, 1950s on', S(THREE, *PER[1:]), [52, 54, 51, 48, 48, 44, 36, 27]); ok('the cards: family, 1950s on', S('family', *PER[1:]), [23, 25, 22, 17, 17, 13, 11, 5])
    ok('family, 1960s and 1980s', S('family', '1960s', '1980s'), [25, 17]); ok('family 2015 to 2022, 1 in', round(100 / share('family', NEW)), 19)
    f = {w: share(w, OLD) - share(w, NEW) for w in ('family', 'friends', 'church')}; r = {w: share(w, NEW) / share(w, OLD) for w in f}; ok('of the three, family fell most, in points and in parts', (max(f, key=f.get), min(r, key=r.get)), ('family', 'family'))
    ok('met before 30: the three, 1950s and 2015 to 2022', S(THREE, OLD, NEW, age=YOUNG), [52, 32]); ok('met before 30: family', S('family', OLD, NEW, age=YOUNG), [23, 4]); ok('online, 2015 to 2022', S('online', NEW), [36])
    ok('only the people first asked in 2017', S(THREE, OLD, NEW, surveys=new), [53, 27]); ok('  family', S('family', OLD, NEW, surveys=new), [19, 5]); ok('  family, 1960s and 1980s', S('family', '1960s', '1980s', surveys=new), [23, 16])
    ok('people behind each bar, fewest', min(people(p) for p in PER[1:]), 223); ok('stories of people who met from 1940 on', sum(people(p) for p in PER), 6396)
    o = {(r['count'], r['years_they_met']): r for r in tsv('other_ways_to_count.tsv')}; ok('man and woman only', [round(float(o['man and woman only', p][THREE + '_percent'])) for p in (OLD, NEW)], [51, 28]); ok('partner of today only', [round(float(o['partner of today only', p][THREE + '_percent'])) for p in (OLD, NEW)], [52, 27])
    m = {(r['person_met_partner'], r['years_they_met'], r['way']): (float(r['from_percent']), float(r['to_percent'])) for r in tsv('margins_95_percent.tsv')}
    for g in ('all', YOUNG):
        for w in ('family, friends or church', 'family'): ok(f'margins do not touch, {g}, {w}', m[g, NEW, w][1] < m[g, OLD, w][0], True)
    t = {(r['table'], r['line']): (float(r['percent_first']), float(r['percent_second'])) for r in tsv('stanford_paper_2019_tables_1_and_2.tsv')}; ok('strangers before, survey of 2017', t['2', 'Previously Strangers'][1], 89.5); ok("Stanford's own table: friends, family and church fell, 1995 to 2017", all(t['1', x][1] < t['1', x][0] for x in ('Through Friends', 'Through Family', 'In church')), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
