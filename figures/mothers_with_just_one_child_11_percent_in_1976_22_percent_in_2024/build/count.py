#!/usr/bin/env python3
"""Mothers 40 to 44 with exactly one child: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only. Base everywhere: mothers, that is women who have had at least one child."""
import csv, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def sheet(name):
    """rows of the first sheet as lists of texts and numbers"""
    z = zipfile.ZipFile(f'{ROOT}/sources/{name}'); ss = [''.join(t.text or '' for t in s.iter(M + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]; out = []
    for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(M + 'row'):
        c = [(x.get('t'), x.find(M + 'v')) for x in r.iter(M + 'c')]; out.append([ss[int(v.text)].strip() if t == 's' else round(float(v.text), 4) for t, v in c if v is not None])
    return [r for r in out if r]
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def h2(age='Women 40-44', wanted='All Marital Classes'):
    """year -> mothers in thousands, shares of mothers with one, two, three, four or more, children a mother"""
    part = cls = ''; a = {}
    for r in sheet('census_h2.xlsx'):
        t = str(r[0])
        if t in ('All Marital Classes', 'Women Ever Married', 'Women Never Married'): cls = t
        elif re.match(r'Women \d\d-\d\d$', t): part = t
        elif cls == wanted and part == age and re.match(r'\d{4}', t) and len(r) > 7:
            v = [x for x in r[1:] if isinstance(x, float)]                  # women, 100, none, one, two, three, four, five and six (or five and more), seven or more, children per 1,000 women
            if len(v) < 9: continue                                         # 1978 has no shares
            m = 100 - v[2]; a[int(t[:4])] = dict(mothers=v[0] * m / 100, one=100 * v[3] / m, two=100 * v[4] / m, three=100 * v[5] / m, more=100 * sum(v[6:-1]) / m, average=v[-1] / 1000 / (m / 100))
    return dict(sorted(a.items()))
def census(year):
    """age -> (mothers, mothers with one child, children if 1970); only women who had ever married were asked"""
    a = {}
    for r in tsv(f'census_{year}_women_by_number_of_children.tsv'):
        k = [x for x in r if x.startswith('children_') and x != 'children_ever_born']; assert sum(int(r[x]) for x in k) == int(r['ever_married']), r
        v = a.setdefault(r[f'age_in_april_{year}'], [0, 0, 0]); v[0] += int(r['ever_married']) - int(r['children_0']); v[1] += int(r['children_1']); v[2] += int(r.get('children_ever_born', 0)) or sum(i * int(r[x]) for i, x in enumerate(k))
    return a
def births():
    """(born from, born to, share of mothers with one child, source), oldest first"""
    out = []
    for y, ages in ((1960, ('60 to 64', '55 to 59', '50 to 54', '45 to 49', '40 to 44')), (1970, ('45 to 49', '40 to 44'))):
        c = census(y)
        for g in ages: lo = y - int(g[-2:]); out.append((lo - 1, lo + 4, 100 * c[g][1] / c[g][0], f'census of {y}, mothers {g}'))
    return out + [(y - 45, y - 40, v['one'], f'survey of June {y}, mothers 40 to 44') for y, v in h2().items()]
def tables():
    f = lambda x: f'{x:.1f}'
    o = {'1_mothers_40_to_44_by_number_of_children_1976_2024.tsv': [['june_of_year', 'mothers_thousands', 'one_child', 'two', 'three', 'four_or_more', 'children_a_mother']] + [[y, round(v['mothers'])] + [f(v[k]) for k in ('one', 'two', 'three', 'more')] + [f"{v['average']:.2f}"] for y, v in h2().items()]}
    o['2_mothers_with_one_child_by_birth_years_of_the_mothers.tsv'] = [['born_from', 'born_to', 'percent_with_one_child', 'counted_in']] + [[p, q, f(s), n] for p, q, s, n in births()]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    a = h2(); s = {y: round(v['one'], 1) for y, v in a.items()}; L = [p for y, p in s.items() if y >= 1990]; c6, c7 = census(1960), census(1970); p = lambda c, g: round(100 * c[g][1] / c[g][0], 1)
    ok('mothers with one child, 1976, 1990, 2024', (s[1976], s[1990], s[2024]), (10.7, 20.1, 22.2)); ok('surveys with shares, first, last', (len(a), min(a), max(a)), (30, 1976, 2024))
    ok('lowest and highest since 1990', (min(L), max(L)), (20.1, 23.1)); ok('lowest and highest of all', (min(s.values()), max(s.values())), (10.6, 23.1))
    ok('children a mother, 1976 and 2024', (round(a[1976]['average'], 1), round(a[2024]['average'], 1)), (3.4, 2.4))
    ok('shares add up to 100, within rounding', all(abs(sum(v[k] for k in ('one', 'two', 'three', 'more')) - 100) < .3 for v in a.values()), True)
    ok('mothers fewer with one child at the share of 1976, million', round((a[2024]['one'] - a[1976]['one']) / 100 * a[2024]['mothers'] / 1000, 2), 1.02)
    t = [r for r in sheet('census_2024_table_1.xlsx') if str(r[0]).startswith('40 to 44')][0]; ok('second table, 2024', round(100 * t[3] / (100 - t[2]), 1), 22.2)
    j = {int(r['children_ever_born']): float(r['women_thousands']) for r in tsv('june_2024_survey_file_our_count.tsv')}; ok('our count of the survey file, 2024', round(100 * j[1] / sum(v for k, v in j.items() if k >= 1), 1), 22.2)
    ok('census of 1960: mothers 50 to 54, 45 to 49, 40 to 44', (p(c6, '50 to 54'), p(c6, '45 to 49'), p(c6, '40 to 44')), (25.5, 23.7, 20.1)); ok('census of 1970: mothers 40 to 44 and 45 to 49', (p(c7, '40 to 44'), p(c7, '45 to 49')), (12.7, 15.9))
    ok('second road to 1976: the census of 1970, mothers 35 to 39, born 1930 to 1935', p(c7, '35 to 39'), 10.7); ok('children a mother: 50 to 54 in 1960, 40 to 44 in 1970', (round(c6['50 to 54'][2] / c6['50 to 54'][0], 1), round(c7['40 to 44'][2] / c7['40 to 44'][0], 1)), (3.0, 3.4))
    e = h2(wanted='Women Ever Married'); ok('only mothers who ever married, 1976 and 2024', (round(e[1976]['one'], 1), round(e[2024]['one'], 1)), (10.4, 20.0))
    k = {r['children_under_18_in_2023']: int(r['thousands']) for r in tsv('census_2023_children_by_siblings_at_home.tsv')}; ok('children with no sibling at home, 2023', round(100 * k['no sibling in the home'] / k['all children'], 1), 21.1)
    ok('Gallup 2025, one child is ideal', [r['percent'] for r in tsv('gallup_2025_ideal_number_of_children.tsv') if r['answer_in_july_2025'] == 'one'], ['4'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
