#!/usr/bin/env python3
"""Women and men named federal judges: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
SEATS = tsv('federal_judges_every_seat.tsv')
LIFE = [s for s in SEATS if s['confirmed'] or not s['recess_date']]  # leaves out recess appointments that the Senate never confirmed
def once(rows, col='commissioned'): return list({(s['judge_id'], s[col]): s for s in reversed(rows) if s[col]}.values())[::-1]  # one commission of one judge, whatever number of courts it names
DONE = once(LIFE)
F, M = 'Female', 'Male'
def n(rows, sex): return sum(r['sex'] == sex for r in rows)
def wm(rows): return n(rows, F), n(rows, M)
def year(y, col='commissioned', trade=True): return [s for s in once(LIFE, col) if s[col][:4] == str(y) and (trade or s['court_type'] != 'Other')]
FIRST = {}
for s in sorted(DONE, key=lambda s: s['commissioned']): FIRST.setdefault(s['judge_id'], s)
BY = {y: wm(year(y)) for y in range(1789, 2027)}
PRES = ['Calvin Coolidge', 'Herbert Hoover', 'Franklin D. Roosevelt', 'Harry S Truman', 'Dwight D. Eisenhower', 'John F. Kennedy', 'Lyndon B. Johnson', 'Richard M. Nixon', 'Gerald Ford']
def people(rows, sex): return len({r['judge_id'] for r in rows if r['sex'] == sex})
def named(p): r = [s for s in DONE if s['named_by'] == p]; return people(r, F), people(r, M), r[0]['party']
def sitting(day):
    on = {}
    for s in SEATS:
        a = min([x for x in (s['recess_date'], s['commissioned']) if x], default='9999'); z = min([x for x in (s['senior_status'], s['ended']) if x], default='9999')
        if a <= day < z: on[s['judge_id']] = s['sex']
    return sum(v == F for v in on.values()), sum(v == M for v in on.values())
def tables():
    T = {'1_seats_filled_every_year_1789_2026.tsv': [['year', 'women', 'men', 'sex_not_given', 'percent_women', 'women_without_trade_court', 'men_without_trade_court', 'women_first_seat_only', 'men_first_seat_only']]}
    for y in BY:
        r = year(y); w, m = wm(r)
        if r: T['1_seats_filled_every_year_1789_2026.tsv'].append([y, w, m, len(r) - w - m, f'{100 * w / (w + m):.0f}', *wm(year(y, trade=False)), *wm([s for s in FIRST.values() if s['commissioned'][:4] == str(y)])])
    T['2_the_ten_women_named_before_1977.tsv'] = [['commissioned', 'court', 'named_by', 'party']] + [[s['commissioned'], s['court'], s['named_by'], s['party']] for s in FIRST.values() if s['sex'] == F and s['commissioned'] < '1977']
    T['3_women_and_men_named_by_president_1923_1977.tsv'] = [['president', 'party', 'women', 'men']] + [[p, named(p)[2], *named(p)[:2]] for p in PRES]
    T['4_judges_in_active_service.tsv'] = [['day', 'women', 'men', 'percent_women']] + [[d, *sitting(d), f'{100 * sitting(d)[0] / sum(sitting(d)):.0f}'] for d in ('1976-12-31', '2000-07-01', '2020-12-31', '2021-12-31', '2024-07-01', '2026-12-31')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    old = [s for s in DONE if s['commissioned'] < '1977']
    ok('people named 1789 to 1976, women and men', [people(old, F), people(old, M)], [10, 1813]); ok('the same without the trade court', people([s for s in old if s['court_type'] != 'Other'], F), 8)
    ok('men with the recess appointments that were never confirmed', len({s['judge_id'] for s in SEATS if s['sex'] == M and min(s['recess_date'] or '9', s['commissioned'] or '9') < '1977'}), 1832)
    ok('years, 1789 to 1976', 1976 - 1789 + 1, 188); ok('2021', BY[2021], (31, 7)); ok('2021 without the trade court', wm(year(2021, trade=False)), (31, 7))
    ok('2021, first seat ever', wm([s for s in FIRST.values() if s['commissioned'][:4] == '2021']), (29, 6)); ok('2021, all named by', {s['named_by'] for s in year(2021)}, {'Joseph R. Biden'}); ok('2021, all confirmed by the Senate', all(s['confirmed'] for s in year(2021)))
    ok('confirmed in 2021', wm(year(2021, 'confirmed')), (32, 8)); ok('2020, 2022 to 2026', [BY[y] for y in (2020, 2022, 2023, 2024, 2025, 2026)], [(10, 40), (40, 17), (33, 32), (39, 26), (14, 22), (7, 31)])
    ok('1977 and 2004', [BY[1977], BY[2004]], [(1, 30), (10, 24)]); ok('confirmed in 2023', wm(year(2023, 'confirmed')), (35, 34)); ok('Truman', named('Harry S Truman'), (1, 135, 'Democratic'))
    late = [s for s in LIFE if s['commissioned'] >= '1977']; many = {}
    for s in late: many.setdefault((s['judge_id'], s['commissioned']), set()).add(s['court'])
    many = [v for v in many.values() if len(v) > 1]; ok('commissions since 1977 that name several districts, and their extra lines in the file', (len(many), sum(len(v) - 1 for v in many), all('District Court' in c for v in many for c in v)), (18, 22, True))
    ok('commissioned, but never confirmed', sorted(s['commissioned'] for s in SEATS if s['commissioned'] and s not in LIFE), ['1948-09-01', '2004-01-16'])
    moved = [s for s in DONE if s['named_by'] == 'None (reassignment)' and s['commissioned'] >= '1977']; ok('judges moved by a law since 1977', [sum(s['commissioned'][:4] == y for s in moved) for y in ('1979', '1980', '1981', '1982', '1983')] + [len(moved)], [6, 10, 18, 15, 1, 50])
    named_only = {y: wm([s for s in year(y) if not s['named_by'].startswith('None')]) for y in (1979, 1980, 1981, 1982, 1983)}; ok('the same years without them, women in percent', [round(100 * w / (w + m)) for w, m in named_only.values()], [17, 19, 5, 4, 21])
    rank = sorted(((w / (w + m), y) for y, (w, m) in BY.items() if w + m), reverse=True); ok('years with the largest share of women', [(y, round(100 * p)) for p, y in rank[:3]], [(2021, 82), (2022, 70), (2024, 60)])
    ok('Kennedy, Nixon', [named('John F. Kennedy'), named('Richard M. Nixon')], [(1, 126, 'Democratic'), (1, 226, 'Republican')])
    ok('chief justices of the Supreme Court before 1977', sum(s['title'] == 'Chief Justice' and s['court'] == 'Supreme Court of the United States' and min(s['recess_date'] or '9', s['commissioned'] or '9') < '1977' for s in SEATS), 15)
    ok('active service July 1, 2024 and December 31, 2026', [sitting('2024-07-01'), sitting('2026-12-31')], [(323, 501), (341, 507)])
    q = {r['what']: float(r['value']) for r in tsv('lawyers_2024.tsv')}; ok('women among lawyers and judges, 2024, percent', round(100 * q['women among them'] / q['lawyers, judges and other judicial workers at work or with a job, 2024']), 42)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
