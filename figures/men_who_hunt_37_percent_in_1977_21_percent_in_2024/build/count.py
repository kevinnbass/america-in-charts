#!/usr/bin/env python3
"""Men who go hunting: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
C = [(int(r['year']), r['sex'], r['age'], r['place_at_16'], int(r['people_asked']), float(r['weighted_people']), float(r['weighted_go_hunting'])) for r in tsv('gss_hunting_counts.tsv')]
YEARS = sorted({r[0] for r in C}); YOUNG, OLD = '18 to 34', '55 and older'; PLACES = ('open country or farm', 'town under 50,000', 'city of 50,000 or more, or suburb')
EARLY = [y for y in YEARS if y <= 1989]; LATE = [2022, 2024]; GROUPS = {'1977 to 1989': EARLY, '1990 to 1998': [y for y in YEARS if 1990 <= y <= 1998], '2000 to 2008': [y for y in YEARS if 2000 <= y <= 2008], '2010 to 2018': [y for y in YEARS if 2010 <= y <= 2018], '2022 and 2024': LATE}
def rows(ys, sex='men', age=None, place=None): return [r for r in C if r[0] in ys and r[1] == sex and (age is None or r[2] == age) and (place is None or r[3] == place)]
def share(ys, sex='men', age=None, place=None): r = rows(ys, sex, age, place); return 100 * sum(x[6] for x in r) / sum(x[5] for x in r)
def asked(ys, sex='men', age=None, place=None): return sum(x[4] for x in rows(ys, sex, age, place))
def grew_up(ys, place): return 100 * sum(x[5] for x in rows(ys, place=place)) / sum(x[5] for p in PLACES for x in rows(ys, place=p))
def tables():
    T = {'1_every_survey_1977_2024.tsv': [['year', 'men_percent', 'men_under_35_percent', 'men_55_and_older_percent', 'women_percent', 'men_asked', 'men_under_35_asked', 'men_55_and_older_asked', 'women_asked']] + [[y, f'{share([y]):.1f}', f'{share([y], age=YOUNG):.1f}', f'{share([y], age=OLD):.1f}', f"{share([y], 'women'):.1f}", asked([y]), asked([y], age=YOUNG), asked([y], age=OLD), asked([y], 'women')] for y in YEARS]}
    T['2_men_by_the_place_they_grew_up_in.tsv'] = [['surveys', 'place_at_16', 'go_hunting_percent', 'share_of_men_from_there_percent', 'men_asked']] + [[k, p, f'{share(ys, place=p):.1f}', f'{grew_up(ys, p):.1f}', asked(ys, place=p)] for k, ys in GROUPS.items() for p in PLACES]
    T['3_license_holders.tsv'] = [['when', 'paid_license_holders', 'percent_of_the_highest']] + [[r['when'], r['paid_license_holders'], f"{100 * int(r['paid_license_holders']) / 16748541:.1f}"] for r in tsv('license_holders.tsv')]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    m = {y: round(share([y])) for y in YEARS}; a, b = [m[y] for y in YEARS if y <= 1996], [m[y] for y in YEARS if y >= 1998]
    ok('men, 1977 and 2024', (m[1977], m[2024]), (37, 21)); ok('men under 35, 1977 and 2024', (round(share([1977], age=YOUNG)), round(share([2024], age=YOUNG))), (45, 20))
    ok('every survey 1977 to 1996, lowest and highest', (min(a), max(a)), (27, 37)); ok('every survey since 1998, lowest and highest', (min(b), max(b)), (17, 25))
    ok('men 55 and older, 1977 and 2024', (round(share([1977], age=OLD)), round(share([2024], age=OLD))), (20, 23)); ok('women, 1977 and 2024', (round(share([1977], 'women')), round(share([2024], 'women'))), (8, 7))
    ok('men who grew up in the country, 1977 to 1989 and 2022 with 2024', [round(share(k, place=PLACES[0])) for k in (EARLY, LATE)], [46, 42]); ok('men who grew up in a city or suburb, the same surveys', [round(share(k, place=PLACES[2])) for k in (EARLY, LATE)], [21, 13])
    ok('share of men who grew up in the country, the same surveys', [round(grew_up(k, PLACES[0])) for k in (EARLY, LATE)], [31, 15])
    L = [int(r['paid_license_holders']) for r in tsv('license_holders.tsv')]; ok('license holders in millions, highest and 2024', (round(L[0] / 1e6, 1), round(L[3] / 1e6, 1)), (16.7, 15.8))
    V = tsv('house_vote_2023_407.tsv'); ok('House vote', (sum(int(r['yes']) for r in V), sum(int(r['no']) for r in V)), (424, 1)); ok('men who hunted in 2016, federal survey', tsv('federal_survey_2016.tsv')[0]['hunted_during_2016_percent'], '8')
    M = {(r['year'], r['who']): r for r in tsv('gss_margins_and_second_weight.tsv')}; ok('margins file agrees with the counts', all(abs(float(M[str(y), 'men']['go_hunting_percent']) - share([y])) < .06 for y in (1977, 2018, 2021, 2022, 2024)), True); ok('second weight, men in 2024', round(float(M['2024', 'men']['percent_with_weight_WTSSNRPS'])), 21)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
