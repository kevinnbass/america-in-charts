#!/usr/bin/env python3
"""Women 40 to 44 with four or more children: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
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
def h2(age='Women 40-44'):
    """year -> dict(women in thousands, shares with none, one, two, three, four or more), all marital classes"""
    part = cls = ''; a = {}
    for r in sheet('census_h2.xlsx'):
        t = str(r[0])
        if t in ('All Marital Classes', 'Women Ever Married', 'Women Never Married'): cls = t
        elif re.match(r'Women \d\d-\d\d$', t): part = t
        elif cls == 'All Marital Classes' and part == age and re.match(r'\d{4}', t) and len(r) > 7:
            v = [x for x in r[1:] if isinstance(x, float)]                  # women, 100, none, one, two, three, four, five and six (or five and more), seven or more, average
            if len(v) < 9: continue                                         # 1978 has no shares
            a[int(t[:4])] = dict(women=v[0], none=v[2], one=v[3], two=v[4], three=v[5], big=sum(v[6:-1]), average=v[-1])
    return dict(sorted(a.items()))
def census1960():
    """age in 1960 -> (all women, women with four or more children); single women weren't asked and count as having none"""
    a = {}
    for r in tsv('census_1960_women_by_number_of_children.tsv'):
        k = [f'children_{i}' for i in range(12)] + ['children_12_or_more']; assert sum(int(r[x]) for x in k) == int(r['ever_married']), r
        a.setdefault(r['age_in_april_1960'], [int(r['all_women']), 0, int(r['single_women'])]); a[r['age_in_april_1960']][1] += sum(int(r[x]) for x in k[4:]); a[r['age_in_april_1960']][2] += int(r['ever_married'])
    assert all(v[0] == v[2] for v in a.values()); return {k: (v[0], v[1]) for k, v in a.items()}
def births():
    """birth years -> (share with four or more, source), oldest first"""
    c = census1960(); out = []
    for age in reversed(list(c)):
        lo = 1960 - int(age[-2:]); out.append((lo - 1, lo + 4, 100 * c[age][1] / c[age][0], f'census of 1960, women {age}'))
    for y, v in h2().items(): out.append((y - 45, y - 40, v['big'], f'survey of June {y}, women 40 to 44'))
    return out
def gallup(): return {int(r['year']): int(r['three_or_more_percent']) for r in tsv('gallup_ideal_family_size.tsv')}
def tables():
    a = h2(); f = lambda x: f'{x:.1f}'
    o = {'1_women_40_to_44_by_number_of_children_1976_2024.tsv': [['june_of_year', 'women_thousands', 'none', 'one', 'two', 'three', 'four_or_more']] + [[y, int(v['women'])] + [f(v[k]) for k in ('none', 'one', 'two', 'three', 'big')] for y, v in a.items()]}
    o['2_four_or_more_children_by_birth_years_of_the_women.tsv'] = [['born_from', 'born_to', 'percent_with_four_or_more', 'counted_in']] + [[p, q, f(s), n] for p, q, s, n in births()]
    o['3_three_or_more_children_is_ideal_gallup.tsv'] = [['year', 'percent']] + [[r['year'], r['three_or_more_percent']] for r in tsv('gallup_ideal_family_size.tsv')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    a = h2(); s = {y: round(v['big'], 1) for y, v in a.items()}; L = {y: p for y, p in s.items() if y >= 1990}; c = {k: round(100 * v[1] / v[0], 1) for k, v in census1960().items()}; g = gallup()
    ok('four or more, 1976, 1990 and 2024', (s[1976], s[1990], s[2024]), (35.9, 12.8, 12.6)); ok('surveys with shares', len(a), 30); ok('first and last', (min(a), max(a)), (1976, 2024))
    ok('lowest and highest since 1990', (min(L.values()), max(L.values())), (9.6, 13.2)); ok('the same as 100 minus the smaller families, within rounding', all(abs(100 - sum(v[k] for k in ('none', 'one', 'two', 'three')) - v['big']) < .25 for v in a.values()), True)
    ok('exactly two children, 1976 and 2024', (round(a[1976]['two'], 1), round(a[2024]['two'], 1)), (21.7, 33.5))
    ok('women 40 to 44, thousands, 1976 and 2024', (a[1976]['women'], a[2024]['women']), (5684, 10946)); ok('more women with four or more at the share of 1976, million', round((s[1976] - s[2024]) / 100 * a[2024]['women'] / 1000, 2), 2.55)
    t = [r for r in sheet('census_2024_table_1.xlsx') if str(r[0]).startswith('40 to 44')][0]; ok('second table, 2024', round(t[-1] + t[-2], 1), 12.6)
    j = {int(r['children_ever_born']): float(r['women_thousands']) for r in tsv('june_2024_survey_file_our_count.tsv')}; n = sum(v for k, v in j.items() if k >= 0); ok('our count of the survey file, 2024', round(100 * sum(v for k, v in j.items() if k >= 4) / n, 1), 12.6)
    ok('1960: women 40 to 44, and 50 to 54 (born 1905 to 1910)', (c['40 to 44'], c['50 to 54']), (22.8, 20.4)); ok('lowest group in 1960', min(c.values()) > max(L.values()), True)
    ok('Gallup, three or more is ideal, 1967, 1990, 2025', (g[1967], g[1990], g[2025]), (70, 29, 42))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
