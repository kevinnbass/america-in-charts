#!/usr/bin/env python3
"""People in the United States who were born in another country: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv, then checks
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xls import rows
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def census():
    """{year: (people, native, foreign-born, printed percent)}"""
    num, pc, now = {}, {}, None
    for r in rows(f'{ROOT}/sources/census_table_1_nativity.xls'):
        h = str(r[0]) if r else ''
        now = num if h.startswith('NUMBER') else pc if h.startswith('PERCENT') else now; m = re.match(r'(1[89]\d0|2000)\D', h)
        if m and now is not None and len(r) > 7: now[int(m[1])] = [float(x) if re.fullmatch(r'[\d.]+', str(x)) else None for x in r[1:8]]
    return {y: (int(v[0]), int(v[1]), int(v[6]), round(pc[y][6], 1)) for y, v in sorted(num.items())}
def survey():
    """{year: (people, foreign-born, naturalized citizens among them, margin of the share in points)} from table B05003"""
    o = {}
    for r in tsv('acs_b05003_united_states.tsv'):
        e = lambda i: int(r[f'E{i:03}']); p = e(1); fb, nat, non = (5, 10, 16, 21), (6, 11, 17, 22), (7, 12, 18, 23)
        assert r['geo_id'] == '0100000US' and p == e(2) + e(13) == sum(e(i) for i in (4, 9, 15, 20) + fb) and all(e(a) == e(b) + e(c) for a, b, c in zip(fb, nat, non)), r['year']
        o[int(r['year'])] = (p, sum(e(i) for i in fb), sum(e(i) for i in nat), 100 * sum(int(r[f'M{i:03}']) ** 2 for i in fb) ** .5 / p)
    return o
CEN, ACS = census(), survey()
SHARE = {y: 100 * v[2] / v[0] for y, v in CEN.items()} | {y: 100 * v[1] / v[0] for y, v in ACS.items()}
POLLS = [(int(r['year']), r['days'], int(r['present_level']), int(r['increased']), int(r['decreased'])) for r in tsv('gallup_immigration_level_1965_2026.tsv')]
def tables():
    T = {'1_born_in_another_country_1850_to_2025.tsv': [['year', 'people', 'born_in_another_country', 'percent', 'margin_in_points', 'naturalized_citizens_among_them', 'census_or_survey']] + [[y, v[0], v[2], f'{SHARE[y]:.2f}', '', '', 'census'] for y, v in CEN.items()] + [[y, v[0], v[1], f'{SHARE[y]:.2f}', f'{v[3]:.2f}', v[2], 'survey'] for y, v in ACS.items()],
         '2_gallup_immigration_increased_decreased_1965_to_2026.tsv': [['year', 'days', 'increased_percent', 'decreased_percent', 'present_level_percent']] + [[y, d, i, x, p] for y, d, p, i, x in POLLS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    c = range(1850, 2001, 10); s1 = lambda y: round(SHARE[y], 1)
    ok('every census from 1850 to 2000', list(CEN), list(c)); ok('every survey from 2006 to 2025 but 2020', list(ACS), [y for y in range(2006, 2026) if y != 2020])
    ok('one in how many, 1970 and 2025', (round(100 / SHARE[1970]), round(100 / SHARE[2025])), (21, 7)); ok('percent, 1970, 1890, 2024, 2025', (s1(1970), s1(1890), s1(2024), s1(2025)), (4.7, 14.8, 14.8, 14.7))
    ok('times as high, 2025 against 1970', round(SHARE[2025] / SHARE[1970], 1), 3.1)
    ok('the lowest of all censuses and surveys', min((v, y) for y, v in SHARE.items())[1], 1970); ok('the highest census', max((SHARE[y], y) for y in c)[1], 1890)
    ok('no year above 14.8 percent', max(s1(y) for y in SHARE), 14.8); ok('2024 and 1890 are closer than the margin of 2024', abs(SHARE[2024] - SHARE[1890]) < ACS[2024][3], True)
    ok('1860 to 1920, every census between 13 and 15 percent', all(13 < SHARE[y] < 15 for y in c if 1860 <= y <= 1920), True)
    ok('1920 to 1970, every census lower than the one before', all(SHARE[y] < SHARE[y - 10] for y in range(1920, 1971, 10)), True); ok('1980 to 2000, every census higher than the one before', all(SHARE[y] > SHARE[y - 10] for y in range(1980, 2001, 10)), True)
    ok('citizens among them in 2025, percent', round(100 * ACS[2025][2] / ACS[2025][1]), 54); ok('2019, percent', s1(2019), 13.7)
    ok('native and foreign-born give the total in every census', all(v[1] + v[2] == v[0] for v in CEN.values()), True); ok('our percent is the printed percent in every census', all(abs(SHARE[y] - v[3]) <= .051 for y, v in CEN.items()), True)
    for r in tsv('second_count_congress_reports.tsv'): y = int(r['year']); ok(f"Congressional Research Service prints for {y}", (round(ACS[y][1] / 1e6, 1), s1(y)), (float(r['million_people']), float(r['percent'])))
    ok('polls; first and last', (len(POLLS), POLLS[0][0], POLLS[-1][0]), (41, 1965, 2026)); ok('most who ever wanted more', max((p[3], p[0]) for p in POLLS), (34, 2020))
    early = [p for p in POLLS if p[0] < 2020]; ok('polls from 1965 to 2019; in how many less beat more', (len(early), sum(p[4] > p[3] for p in early)), (34, 34))
    ok('June 2026, more, less, present level', (POLLS[-1][3], POLLS[-1][4], POLLS[-1][2]), (31, 29, 35))
    g = {int(r['year']): int(r['good_thing']) for r in tsv('gallup_good_thing_2001_2026.tsv')}; ok('a good thing, June 2026; the lowest since 2001', (g[2026], min(g.values())), (73, 52))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
