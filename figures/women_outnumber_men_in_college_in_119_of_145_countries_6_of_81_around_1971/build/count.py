#!/usr/bin/env python3
"""Women and men in college, country by country: makes the tables from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers of the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
UN = {r['code']: r['country'] for r in rows('un_member_states.tsv')}
S = {}
for r in rows('unesco_students_by_sex.tsv'):
    w = float(r['women_25057']); m = float(r['men_42620']) if r['men_42620'] else float(r['both_25053']) - w
    if w + m > 0: S.setdefault(r['code'], {})[int(r['year'])] = (w, m)   # a few rows say 0 and 0: no college in the country that year
NEW = {k: (max(v),) + v[max(v)] for k, v in S.items() if max(v) >= 2022}
def first(k):
    """the year nearest to 1971: 1971 itself, else 1970, else 1972"""
    return next(((y,) + S[k][y] for y in (1971, 1970, 1972) if y in S[k]), None)
THEN = {k: first(k) for k in S if first(k)}
BOTH = sorted(k for k in THEN if k in NEW)
ahead = lambda d, ks: sum(d[k][1] > d[k][2] for k in ks)
def in_year(y): e = [v[y] for v in S.values() if y in v]; return len(e), sum(w > m for w, m in e)
US = {int(r['year']): r for r in rows('nces_2025_table_302_10.tsv')}
WB = rows('world_bank_rates.tsv')
def tables():
    p = lambda a, b: f'{100 * a / b:.1f}'
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {
        '1_newest_year_145_countries.tsv': [['country', 'year', 'women', 'men', 'women_per_100_men', 'more']] + [[UN[k], y, round(w), round(m), p(w, m), 'women' if w > m else 'men'] for k, (y, w, m) in sorted(NEW.items(), key=lambda t: -t[1][1] / t[1][2])],
        '2_around_1971_and_newest_same_81_countries.tsv': [['country', 'year_then', 'women_then', 'men_then', 'women_per_100_men_then', 'year_newest', 'women_newest', 'men_newest', 'women_per_100_men_newest']] + [[UN[k], THEN[k][0], round(THEN[k][1]), round(THEN[k][2]), p(*THEN[k][1:]), NEW[k][0], round(NEW[k][1]), round(NEW[k][2]), p(*NEW[k][1:])] for k in sorted(BOTH, key=lambda k: UN[k])],
        '3_america_straight_to_college_1960_2024.tsv': [['year', 'girls_percent', 'boys_percent', 'girls_minus_boys_points']] + [[y, r['girls_in_college_percent'], r['boys_in_college_percent'], f"{float(r['girls_in_college_percent']) - float(r['boys_in_college_percent']):.1f}"] for y, r in sorted(US.items())]}.items()}
def page_rows():
    return [f'| {UN[k]} | {y} | {round(w):,} | {round(m):,} | {100 * w / m:.0f} |' for k, (y, w, m) in sorted(NEW.items(), key=lambda t: -t[1][1] / t[1][2])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the 145 rows on the page', all(r in page.splitlines() for r in page_rows()))
    ok('UN member states', len(UN), 193)
    ok('countries with a count of 2022 or later, women more', (len(NEW), ahead(NEW, NEW)), (145, 119))
    ok('nobody exactly even', [k for k in NEW if NEW[k][1] == NEW[k][2]], [])
    ok('years of the newest counts', {y: sum(v[0] == y for v in NEW.values()) for y in range(2022, 2027)}, {2022: 3, 2023: 10, 2024: 72, 2025: 52, 2026: 8})
    ok('students, millions, women and men', [round(sum(v[i] for v in NEW.values()) / 1e6) for i in (1, 2)], [136, 124])
    ok('same countries, then, newest', (len(BOTH), ahead(THEN, BOTH), ahead(NEW, BOTH)), (81, 6, 62))
    ok('women more around 1971', sorted(UN[k] for k in BOTH if THEN[k][1] > THEN[k][2]), ['Bahrain', 'Belize', 'Bulgaria', 'Fiji', 'Philippines', 'Russia'])
    ok('years then', {y: sum(THEN[k][0] == y for k in BOTH) for y in (1970, 1971, 1972)}, YT)
    ok('all countries around 1971', (len(THEN), ahead(THEN, THEN)), (101, 6))
    pick = lambda g: sum((lambda y: S[k][y][0] > S[k][y][1])(g(y for y in (1970, 1971, 1972) if y in S[k])) for k in BOTH)
    ok('women more around 1971 with the first year, with the last year', (pick(min), pick(max)), (5, 6))
    ok('newest counts within 3 percent of even', sum(abs(w / m - 1) <= .03 for y, w, m in NEW.values()), 14)
    ok('fewer than 5,000 students', sum(w + m < 5000 for y, w, m in NEW.values()), 14)
    old = {k: v[max(v)] for k, v in S.items() if k not in NEW}; ok('countries with an older count only, women more', (len(old), sum(w > m for w, m in old.values())), (38, 13))
    ok('in 2000 and in 2015', (in_year(2000), in_year(2015)), ((103, 59), (142, 97)))
    for c, a in (('TUN', (1971, 2136, 8211)),): ok('Tunisia around 1971', tuple(map(round, THEN[c])), a)
    ok('Tunisia, newest', tuple(map(round, NEW['TUN'])), (2025, 207560, 117004))
    ok('named countries, women more', [c for c in ('DZA', 'TUN', 'MAR', 'JOR', 'EGY', 'TUR', 'SWE', 'ISL', 'USA') if NEW[c][1] <= NEW[c][2]], [])
    ok('America, straight to college, girls and boys', [(US[y]['girls_in_college_percent'], US[y]['boys_in_college_percent']) for y in (1974, 2024)], [('45.9', '49.4'), ('69.5', '55.4')])
    ok('World Bank, after the size of the age group', (len(WB), sum(float(r['women_to_men_after_size_of_age_group']) > 1 for r in WB)), (153, 133))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
YT = {1970: 4, 1971: 74, 1972: 3}
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
