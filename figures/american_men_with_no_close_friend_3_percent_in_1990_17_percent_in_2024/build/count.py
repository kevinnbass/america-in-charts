#!/usr/bin/env python3
"""Men with no close friend, 1990 to 2024: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = ['none', 'one', 'two', 'three', 'four', 'five', 'six_to_nine', 'ten_or_more', 'no_answer']
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def num(): return {r['id']: int(r['percent']) for r in tsv('sources/close_friends_every_number.tsv')}
def answers(): return {r['survey']: {c: int(r[c] or 0) for c in COLS} for r in tsv('sources/all_adults_by_number_of_close_friends.tsv')}
def tables():
    n = num(); a = answers()
    t1 = [['survey', 'men', 'women', 'all_adults']] + [[s, n[k + '_men_none'], n[k + '_women_none'], n[k + '_all_none']] for s, k in (('Gallup, January 1990, counted by the Survey Center', 'g90'), ('Survey Center on American Life, May 2021', 's21'), ('Pew Research Center, July 2023', 'p23'), ('Survey Center on American Life, 2024', 's24'), ('Pew Research Center, September 2024', 'p24'))]
    t2 = [['group', '1990', '2021']] + [[g, n[f'g90_{g}_six'], n[f's21_{g}_six']] for g in ('men', 'women')]
    t3 = [['survey', 'none_percent', 'six_or_more_percent', 'all_answers_added_up']] + [[s, r['none'], r['six_to_nine'] + r['ten_or_more'], sum(r.values())] for s, r in a.items()]
    t4 = [['men', '1990', '2024']] + [[g, n['g90_men_none_' + k], n['s24_men_none_' + k]] for g, k in (('with a college degree', 'degree'), ('without a college degree', 'no_degree'))]
    T = {'1_no_close_friend_men_and_women_1990_2024.tsv': t1, '2_six_or_more_close_friends_1990_2021.tsv': t2, '3_all_adults_five_surveys_1990_2023.tsv': t3, '4_men_with_no_close_friend_by_degree.tsv': t4}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x, True)
    n = num(); a = answers(); known = {r['name'] for r in tsv('sources.tsv')}
    ok('every number names a source that is listed', {r['printed_in'] for f in ('close_friends_every_number', 'all_adults_by_number_of_close_friends') for r in tsv(f'sources/{f}.tsv')} <= known, True)
    ok('men with no close friend, 1990 and 2024', (n['g90_men_none'], n['s24_men_none']), (3, 17)); ok('women, 1990 and 2024', (n['g90_women_none'], n['s24_women_none']), (2, 16))
    ok('men with six or more, 1990 and 2021', (n['g90_men_six'], n['s21_men_six']), (55, 27)); ok('Pew, men, 2023 and 2024', (n['p23_men_none'], n['p24_men_none']), (9, 20))
    ok('men in 2024 with and without a degree', (n['s24_men_none_degree'], n['s24_men_none_no_degree']), (11, 21))
    later = [n[k] for k in ('s21_men_none', 'p23_men_none', 's24_men_none', 'p24_men_none')]; ok('lowest of the four later counts of men', min(later), 9)
    ok('  is above every count of men in 1990, by degree too', min(later) > max(n[k] for k in ('g90_men_none', 'g90_men_none_degree', 'g90_men_none_no_degree')), True)
    def between(k, m): return min(n[f'{k}_men_{m}'], n[f'{k}_women_{m}']) <= n[f'{k}_all_{m}'] <= max(n[f'{k}_men_{m}'], n[f'{k}_women_{m}'])
    ok('men and women lie on both sides of all adults in every survey', [between(k, 'none') for k in ('g90', 's21', 'p23', 's24', 'p24')], [True] * 5)
    ok('men in 2024: the total lies between the two groups by degree', n['s24_men_none_degree'] < n['s24_men_none'] < n['s24_men_none_no_degree'], True)
    six = {s: r['six_to_nine'] + r['ten_or_more'] for s, r in a.items()}; ok('all adults with six or more, five surveys', list(six.values()), [47, 54, 45, 25, 24])
    ok('six or more in 1990: men and women lie on both sides of all adults', n['g90_women_six'] < six['Gallup, January 1990'] < n['g90_men_six'], True); ok('the same in 2021', n['s21_women_six'] < six['Survey Center on American Life, May 2021'] < n['s21_men_six'], True)
    ok('the answers of each survey add up to 97 to 101', [97 <= sum(r.values()) <= 101 for r in a.values()], [True] * 5)
    ok('the open difference of 1990: men by degree are both above the 3 percent for all men', n['g90_men_none'] < min(n['g90_men_none_degree'], n['g90_men_none_no_degree']), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
