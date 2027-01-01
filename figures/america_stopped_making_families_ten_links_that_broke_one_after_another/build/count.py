#!/usr/bin/env python3
"""The ten links of the American family: makes the tables from sources/ (copies of the tables of our own pages) and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def col(n, key, val, f=float): return {int(re.search(r'\d{4}$', r[key].split(' (')[0])[0]): f(r[val]) for r in tsv(n) if r[val]}
CB = 'U.S. Census Bureau, '; CPS = CB + 'Current Population Survey, '
PAGE = dict(births='births_beat_deaths_by_2_7_million_in_1957_now_536_000', homes='homes_raising_a_child_49_percent_in_1960_24_percent_in_2026',
    father='children_with_no_father_at_home_11_percent_in_1960_25_percent_now', men='more_men_aged_25_to_29_live_with_their_parents_than_with_a_wife',
    baby='women_25_to_29_who_had_never_given_birth_31_percent_in_1976_63_percent_in_2024', big='women_with_four_or_more_children_36_percent_in_1976_13_percent_in_2024',
    one='mothers_with_just_one_child_11_percent_in_1976_22_percent_in_2024', never='almost_one_in_three_men_around_40_has_never_married', married='americans_married_more_in_the_great_depression_than_they_do_now')
# key: (words, unit, is a high number the good end, series, page of ours, its source)
LINKS = {
 'births': ('Births minus deaths', 'million', True, {y: v / 1e6 for y, v in col('births_minus_deaths', 'period', 'births_minus_deaths').items()}, 'births', CB + 'P-25 Nos. 706 and 1023, Statistical Abstract, population estimates to Vintage 2026'),
 'homes': ('Homes raising a child', 'percent', True, col('homes_raising_a_child', 'year', 'percent'), 'homes', CPS + 'tables FM-1 and HH-1'),
 'father': ('Children with no father at home', 'percent', False, col('no_father_at_home', 'year', 'no_father_at_home_percent'), 'father', CB + 'census of 1960 and Current Population Survey, table CH-1'),
 'wife': ('Men 25 to 29 living with a wife', 'percent', True, col('men_25_to_29', 'year', 'with_a_spouse_percent'), 'men', CPS + 'printed reports 1970 to 1995, survey files 1998 to 2026'),
 'parents': ('Men 25 to 29 living with parents', 'percent', False, col('men_25_to_29', 'year', 'with_parents_percent'), 'men', CPS + 'printed reports 1970 to 1995, survey files 1998 to 2026'),
 'baby': ('Women 25 to 29 who never gave birth', 'percent', False, col('never_given_birth', 'year', 'women_25_to_29_percent'), 'baby', CPS + 'June surveys, historical table H1'),
 'big': ('Women 40 to 44 with four or more children', 'percent', True, col('women_40_to_44_by_children', 'june_of_year', 'four_or_more'), 'big', CPS + 'June surveys, historical table H2'),
 'never': ('Men 35 to 44 who never married', 'percent', False, {y: v for y, v in col('men_35_to_44_never_married', 'year', 'percent').items() if y >= 1950}, 'never', CB + 'censuses of 1950 to 2000, American Community Survey from 2010, table B12002'),
 'none40': ('Women 40 to 44 who never gave birth', 'percent', False, col('never_given_birth', 'year', 'women_40_to_44_percent'), 'baby', CPS + 'June surveys, historical table H1'),
 'one': ('Mothers 40 to 44 with just one child', 'percent', False, col('mothers_40_to_44_by_children', 'june_of_year', 'one_child'), 'one', CPS + 'June surveys, historical table H2')}
def best(k):
    """the year with the best number of the whole series: after it the link never was that good again"""
    s = LINKS[k][3]; f = max if LINKS[k][2] else min; v = f(s.values()); y = [a for a in s if s[a] == v]; return max(y), v
def moved(k, a=1990):
    """how much worse the newest count is than the one of year a (or the last before it), in points; births minus deaths in percent of year a"""
    s = LINKS[k][3]; a = max(y for y in s if y <= a); n = s[max(s)]; d = (s[a] - n) if LINKS[k][2] else (n - s[a]); return round(100 * d / s[a] if k == 'births' else d, 1)
def held(k): return k != 'births' and moved(k) < 3
ORDER = sorted(LINKS, key=lambda k: best(k)[0])
def other():
    """numbers of the text and of the cards that are no link: (what, number, page of ours, source)"""
    kids = col('mothers_40_to_44_by_children', 'june_of_year', 'children_a_mother'); w = col('never_given_birth', 'year', 'women_45_to_50_percent'); m = {r['group']: r for r in tsv('never_married_then_and_now')}; r = col('marriage_rate', 'year', 'marriages_per_1000_people')
    k = col('kids_per_100_adults', 'year', 'under_18_for_every_100_aged_18_to_64'); p = {x[list(x)[0]].lower(): x for x in tsv('never_married_men_who_they_live_with_2024')}; h2 = LINKS['one'][5]; h1 = LINKS['baby'][5]; q = [v for a, v in p.items() if 'partner' in a][0]
    return [('children a mother aged 40 to 44, 1977', kids[1977], 'one', h2), ('children a mother aged 40 to 44, 1990', kids[1990], 'one', h2), ('children a mother aged 40 to 44, 2024', kids[2024], 'one', h2),
        ('women 45 to 50 who never gave birth, percent, 2012', w[2012], 'baby', h1), ('women 45 to 50 who never gave birth, percent, 2024', w[2024], 'baby', h1),
        ('men 45 to 54 who never married, percent, 1970', float(m['men 45 to 54']['percent_1970']), 'never', CB + 'census of 1970'), ('men 45 to 54 who never married, percent, 2025', float(m['men 45 to 54']['percent_2025']), 'never', CB + 'American Community Survey 2025, table B12002'),
        ('never-married men 35 to 44 with a partner at home, percent, 2024', float([v for v in q.values() if re.fullmatch(r'\d+\.\d+', v)][0]), 'never', CB + 'American Community Survey 2024, person file'),
        ('marriages per 1,000 people, 1932', r[1932], 'married', CB + 'Historical Statistics, series B 214'), ('marriages per 1,000 people, highest year from 2003 to 2023', max(r[y] for y in range(2003, 2024)), 'married', 'National Center for Health Statistics'),
        ('marriages per 1,000 people, 2023', r[2023], 'married', 'National Center for Health Statistics'), ('kids for every 100 adults 18 to 64, 1960', k[1960], 'homes', CB + 'population by age, July 1, 1960'), ('kids for every 100 adults 18 to 64, 2025', k[2025], 'homes', CB + 'population by age, July 1, 2025')]
def tables():
    f = lambda k, v: f'{v:.2f}' if k == 'births' else f'{v:.1f}'; o = {}; a = [['link', 'unit', 'best_year', 'best', 'in_1990', 'newest_year', 'newest', 'worse_since_1990_points', 'since_1990', 'page_of_ours', 'its_source']]
    for k in ORDER:
        w, u, _, s, p, src = LINKS[k]; y, v = best(k); n = max(s); a.append([w, u, y, f(k, v), f(k, s[1990]), n, f(k, s[n]), moved(k) if k != 'births' else f'{moved(k)} percent', 'held' if held(k) else 'kept breaking', PAGE[p], src])
    o['1_the_ten_links.tsv'] = a
    o['2_every_count_of_each_link.tsv'] = [['link', 'unit', 'year', 'number', 'page_of_ours']] + [[LINKS[k][0], LINKS[k][1], y, f(k, v), PAGE[LINKS[k][4]]] for k in ORDER for y, v in sorted(LINKS[k][3].items())]
    o['3_other_numbers_of_the_post.tsv'] = [['what', 'number', 'page_of_ours', 'its_source']] + [[w, n, PAGE[p], s] for w, n, p, s in other()]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    S = {k: LINKS[k][3] for k in LINKS}; o = {w: n for w, n, _, _ in other()}
    ok('order and year of the turn', [(k, best(k)[0]) for k in ORDER], [('births', 1957), ('homes', 1957), ('father', 1960), ('wife', 1972), ('parents', 1974), ('baby', 1976), ('big', 1977), ('never', 1980), ('none40', 1981), ('one', 1982)])
    ok('all ten worse in 1990 than at their best', all((v[1990] < best(k)[1]) if LINKS[k][2] else (v[1990] > best(k)[1]) for k, v in S.items()))
    ok('held since 1990', sorted(k for k in S if held(k)), ['big', 'father', 'none40', 'one']); ok('the others moved 9 points or more', all(moved(k) >= 9 for k in S if not held(k)))
    ok('from every start year 1990 to 2000: the held ones under 3.5 points, the others over 7', all(moved(k, y) < 3.5 if held(k) else moved(k, y) > 7 for k in S for y in range(1990, 2001)))
    b = S['births']; ok('births minus deaths 1957, highest since, 2026, million', (round(b[1957], 2), round(max(v for y, v in b.items() if y > 1957), 2), round(b[2026], 2)), (2.73, 2.67, .54))
    ok('homes 1960, 1990, 2026', (S['homes'][1960], S['homes'][1990], S['homes'][2026]), (48.7, 34.6, 24.4)); ok('no father 1960, 1980, 1990, top, 2026', (S['father'][1960], S['father'][1980], S['father'][1990], max(S['father'], key=S['father'].get), S['father'][2026]), (11.2, 21.7, 24.4, 1996, 24.7))
    w = S['wife']; ok('with a wife 1972, 1985, 1986, never half again', (w[1972], w[1985], w[1986], max(v for y, v in w.items() if y >= 1986) < 50), (75.3, 52.2, 49.4, True)); ok('2026: with parents, with a wife', (S['parents'][2026], w[2026]), (27.5, 23.4))
    ok('four or more 1977, 1990, 2024', (S['big'][1977], S['big'][1990], S['big'][2024]), (36.7, 12.8, 12.6)); ok('one child 1982, 1990, 2024', (S['one'][1982], S['one'][1990], S['one'][2024]), (10.6, 20.1, 22.2))
    ok('children a mother', (o['children a mother aged 40 to 44, 1990'], o['children a mother aged 40 to 44, 2024']), (2.43, 2.36))
    ok('no birth at 25 to 29: 1990, 2024', (S['baby'][1990], S['baby'][2024]), (42.1, 63.0)); n = S['none40']; z = [n[y] for y in (2016, 2018, 2020, 2022, 2024)]
    ok('no birth at 40 to 44: 2006, 2016, 2024, up in every survey since 2016', (n[2006], n[2016], n[2024], z == sorted(set(z)) and [y for y in n if y >= 2016] == [2016, 2018, 2020, 2022, 2024]), (20.4, 14.4, 18.8, True))
    ok('no birth at 45 to 50: 2012, 2024', (o['women 45 to 50 who never gave birth, percent, 2012'], o['women 45 to 50 who never gave birth, percent, 2024']), (16.8, 14.9)); ok('men never married 35 to 44: 1980, 1990, 2025', (S['never'][1980], S['never'][1990], S['never'][2025]), (7.8, 13.4, 31.5))
    ok('men never married 45 to 54', (o['men 45 to 54 who never married, percent, 1970'], o['men 45 to 54 who never married, percent, 2025']), (6.4, 18.2)); ok('with a partner at home 2024', o['never-married men 35 to 44 with a partner at home, percent, 2024'], 23.2)
    ok('marriages 1932, highest 2003 to 2023', (o['marriages per 1,000 people, 1932'], o['marriages per 1,000 people, highest year from 2003 to 2023']), (7.9, 7.8)); ok('kids per 100 adults', (o['kids for every 100 adults 18 to 64, 1960'], o['kids for every 100 adults 18 to 64, 2025']), (64.9, 35.1))
    # a second way: the shares divided again from the counts, and two Census tables against each other
    d = lambda n, a, b, c, y: all(abs(100 * sum(float(r[i]) for i in a) / float(r[b]) - float(r[c])) < .06 for r in tsv(n) if all(r[i] for i in a) and r[b])
    ok('divided again: homes, fathers, wives, parents, never married', [d('homes_raising_a_child', ['homes_raising_own_child_under_18_thousands'], 'homes_thousands', 'percent', 0), d('no_father_at_home', ['mother_only_thousands', 'neither_parent_thousands'], 'children_thousands', 'no_father_at_home_percent', 0), d('men_25_to_29', ['with_a_spouse_thousands'], 'men_25_to_29_thousands', 'with_a_spouse_percent', 0), d('men_25_to_29', ['with_parents_thousands'], 'men_25_to_29_thousands', 'with_parents_percent', 0), d('men_35_to_44_never_married', ['never_married'], 'men_35_to_44', 'percent', 0)], [True] * 5)
    h2 = col('women_40_to_44_by_children', 'june_of_year', 'none'); far = {y: round(abs(h2[y] - n[y]), 1) for y in n if y in h2 and abs(h2[y] - n[y]) > .15}; ok('no birth at 40 to 44, table H1 against table H2, years apart', far, {})
    one = col('women_40_to_44_by_children', 'june_of_year', 'one'); ok('one child, mothers out of all women', max(abs(100 * one[y] / (100 - h2[y]) - S['one'][y]) for y in one) < .1)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
