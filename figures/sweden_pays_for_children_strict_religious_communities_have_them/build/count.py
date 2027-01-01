#!/usr/bin/env python3
"""Where families have children: makes the tables from sources/ and checks the numbers of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference
Only Python's own library. Where the folders of the other pages stand beside this one, --check also reads each number there."""
import csv, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(path):
    with open(path, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
src = lambda n: tsv(f'{ROOT}/sources/{n}')
OTHER = {q['name']: q for q in src('numbers_from_the_other_pages.tsv')}
num = lambda name: float(OTHER[name]['value'])
UN = {q['country']: float(q['children_per_woman']) for q in src('un_wpp2024_united_states_and_iran_2023.tsv')}
LIFE = {q['what']: int(q['extremely_or_very_important_percent']) for q in src('pew_fulfilling_life_april_2023.tsv')}
PARENT = {q['who']: int(q['one_of_the_most_important_things_in_life']) for q in src('pew_being_a_good_parent_2010_2011.tsv')}
KIDS = {q['who']: float(q['children_ever_born_average']) for q in src('pew_children_age_30_and_over_2023_2024.tsv')}
UNITS = {(q['year'], q['stratum']): int(q['units']) for q in src('sampling_units_per_stratum.tsv')}
def mean(women):
    """weighted average of the children ever born, and what each sampling unit adds to its error"""
    total = sum(float(q['weight']) for q in women); m = sum(float(q['weight']) * int(q['children_born']) for q in women) / total; part = defaultdict(float)
    for q in women: part[q['year'], q['stratum'], q['unit']] += float(q['weight']) * (int(q['children_born']) - m) / total
    return m, part
def minus(a, b):
    part = defaultdict(float)
    for k, v in a[1].items(): part[k] += v
    for k, v in b[1].items(): part[k] -= v
    return a[0] - b[0], part
def error(part):
    """standard error for a survey drawn in strata and sampling units; units without such a woman count as zero"""
    strata = defaultdict(list)
    for (y, s, _), v in part.items(): strata[y, s].append(v)
    e = 0
    for k, v in strata.items():
        n = UNITS[k]; mid = sum(v) / n
        if n > 1: e += n / (n - 1) * (sum((x - mid) ** 2 for x in v) + (n - len(v)) * mid ** 2)
    return e ** .5
def line(x):
    e = error(x[1]); return [f'{x[0]:.2f}', f'{x[0] - 1.96 * e:.2f}', f'{x[0] + 1.96 * e:.2f}']
forties = src('women_40_to_49_in_2021_2022_2024.tsv'); older = src('women_40_to_59_in_1972_to_2022.tsv')
EV = {g: [q for q in forties if q['evangelical'] == g] for g in ('yes', 'no')}
MO = {(a, b, g): [q for q in older if a <= int(q['year']) <= b and q['mormon'] == g] for a, b in ((1975, 1998), (2000, 2022), (1972, 1998)) for g in ('yes', 'no')}
def ladder():
    """(panel, name, when, children, decimals on the card, from)"""
    a, b = 'children per woman at the birth rates of the year or years', 'children already born to women aged 40 and over'
    m = lambda f, l: mean(MO[f, l, 'yes'])[0]
    return [(a, 'Sweden', '2025', num('Sweden, children per woman, 2025'), 2, 'Statistics Sweden'), (a, 'United States', '2023', UN['United States'], 2, 'United Nations'), (a, 'Iran', '2023', UN['Iran'], 2, 'United Nations'),
            (a, 'Secular Jewish women in Israel', '2022 to 2024', num('Israel, secular Jewish women, 2022 to 2024'), 2, 'Israel Democracy Institute'), (a, 'Haredi women in Israel, from records', '2022 to 2024', num('Israel, Haredi women, 2022 to 2024, from records'), 2, 'Israel Democracy Institute'),
            (b, 'All other women in America, aged 40 to 59', 'surveys 2000 to 2022', mean(MO[2000, 2022, 'no'])[0], 2, 'General Social Survey'),
            (b, 'Mormon women in America, aged 40 to 59', 'surveys 2000 to 2022', m(2000, 2022), 2, 'General Social Survey'), (b, 'Mormon women in America, aged 40 to 59', 'surveys 1975 to 1998', m(1975, 1998), 2, 'General Social Survey'),
            *[(b, f'Amish wives aged 45 and over, {c}', 'directory of 2020', num(f'Amish, {c}, children per wife'), 1, 'Troyer 2022') for c in ('New Order', 'Old Order', 'Dan church', 'Hostetler')]]
STEPS = [n for n in OTHER if n.startswith('Step to adulthood')]
def tables():
    E, O = mean(EV['yes']), mean(EV['no']); rows = [['women_in_their_forties', 'surveys', 'women_asked', 'children_born_per_woman', 'margin_from', 'margin_to'], ['evangelical', '2021, 2022, 2024', len(EV['yes']), *line(E)], ['all others with a known group', '2021, 2022, 2024', len(EV['no']), *line(O)], ['difference', '', '', *line(minus(E, O))]]
    M = {k: mean(v) for k, v in MO.items() if k[0] >= 1975}; p, q = (1975, 1998), (2000, 2022); g = {'yes': 'Mormon', 'no': 'all others with a known answer'}
    old = lambda w: [f'{mean(MO[1972, 1998, w])[0]:.2f}', '', '']
    mor = [['women_aged_40_to_59', 'surveys', 'women_asked', 'children_born_per_woman', 'margin_from', 'margin_to']] + [[g[w], f'{a} to {b}', len(MO[a, b, w]), *line(M[a, b, w])] for a, b in (p, q) for w in ('yes', 'no')]
    mor += [['difference, Mormon less others', f'{a} to {b}', '', *line(minus(M[a, b, 'yes'], M[a, b, 'no']))] for a, b in (p, q)] + [[f'change, {g[w]}', 'later less earlier', '', *line(minus(M[q + (w,)], M[p + (w,)]))] for w in ('yes', 'no')]
    mor += [[g[w] + ', with the surveys of 1972 to 1974', '1972 to 1998', len(MO[1972, 1998, w]), *old(w)] for w in ('yes', 'no')]
    T = {'1_where_families_have_children.tsv': [['what_is_counted', 'who', 'when', 'children', 'from']] + [[a, b, c, f'{v:.2f}', s] for a, b, c, v, _, s in ladder()],
         '2_seven_steps_and_a_fulfilling_life.tsv': [['question', 'answer', 'extremely_or_quite_important_2002', 'extremely_or_very_important_2023']] + [['what it takes to become an adult', n.split(': ')[1].split(', percent')[0], OTHER[n]['value'], ''] for n in STEPS] + [['what makes a fulfilling life', n, '', v] for n, v in LIFE.items()],
         '3_evangelical_women_in_their_forties.tsv': rows, '4_mormon_women_aged_40_to_59.tsv': mor}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    two = lambda w: f'{mean(w)[0]:.2f}'
    ok('women in their forties: evangelical and others', [two(EV['yes']), two(EV['no'])], ['2.30', '2.29']); ok('women asked', [len(EV['yes']), len(EV['no'])], [158, 657])
    ok('Mormon women aged 40 to 59, 1975 to 1998 and since 2000', [two(MO[1975, 1998, 'yes']), two(MO[2000, 2022, 'yes'])], ['3.92', '2.97']); ok('women asked', [len(MO[1975, 1998, 'yes']), len(MO[2000, 2022, 'yes'])], [74, 71])
    ok('others', [two(MO[1975, 1998, 'no']), two(MO[2000, 2022, 'no'])], ['2.81', '2.19'])
    a, b, c, d = (mean(MO[k])[0] for k in ((1975, 1998, 'yes'), (2000, 2022, 'yes'), (1975, 1998, 'no'), (2000, 2022, 'no'))); ok('share gone, percent: Mormon women, others', [round(100 - 100 * b / a), round(100 - 100 * d / c)], [24, 22])
    ok('Iran and the United States, 2023', [f"{UN['Iran']:.2f}", f"{UN['United States']:.2f}"], ['1.70', '1.62']); ok('Iran is the same on its own page', f"{UN['Iran']:.2f}" == OTHER['Iran, children per woman, 2023']['value'])
    ok('Sweden 2025', num('Sweden, children per woman, 2025'), 1.42); ok('secular women are above the highest country of the European Union', num('Israel, secular Jewish women, 2022 to 2024') > num('Highest country of the European Union, Bulgaria, 2022 to 2024'))
    ok('Haredi women, more than six in both counts', min(num(n) for n in OTHER if n.startswith('Israel, Haredi')) > 6)
    ok('four Amish churches', [f'{v:.1f}' for p, w, _, v, _, _ in ladder() if w.startswith('Amish')], ['5.8', '6.1', '7.8', '8.7'])
    r = [num(f'Romania, births, {y}') for y in (1966, 1967, 1983)]; ok('Romania: times in one year, and percent of the rise gone by 1983', [f'{r[1] / r[0]:.2f}', round(100 * (r[1] - r[2]) / (r[1] - r[0]))], ['1.93', 81])
    gap = lambda s, h: round(num(h) - num(s), 1); ok('gap of newcomers to Israel: late thirties, late teens', [gap('Came to Israel at 35 to 41, children', 'Born in Israel in the same years, children'), gap('Came to Israel at 15 to 21, children', 'Born in Israel in the same years as those, children')], [1.1, .2])
    ok('seven steps, a child is last', (len(STEPS), min(STEPS, key=num)), (7, 'Step to adulthood: having a child, percent')); ok('a full-time job and a child, percent', [num('Step to adulthood: a full-time job, percent'), num('Step to adulthood: having a child, percent')], [84.4, 30.5])
    ok('a fulfilling life: job, children', list(LIFE.values()), [71, 26]); ok('being a good parent: Mormons, all adults', list(PARENT.values()), [81, 50])
    ok('children of adults aged 30 and over: evangelicals, all adults, Mormons', [KIDS[k] for k in ('Evangelical Protestant', 'All U.S. adults', 'Latter-day Saint (Mormon)')], [2.2, 2.0, 3.1])
    there = 0
    for q in OTHER.values():
        f = os.path.join(os.path.dirname(ROOT), q['page'], q['file'])
        if not os.path.exists(f): continue
        there += 1; hit = [r[q['column']] for r in tsv(f) if list(r.values())[0] == q['row']]
        if [float(h) for h in hit] != [float(q['value'])]: ok('on its own page: ' + q['name'], hit, [q['value']])
    print(f'{there} of {len(OTHER)} numbers read again on the other pages' + ('' if there else ' (their folders are not beside this one)'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
