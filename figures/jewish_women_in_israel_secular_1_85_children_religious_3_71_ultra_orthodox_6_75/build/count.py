#!/usr/bin/env python3
"""Children per Jewish woman in Israel by how religious she calls herself: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, json, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
GROUPS = ['ultra_orthodox_haredi', 'religious', 'traditional_religious', 'traditional_not_so_religious', 'secular_not_religious']
EU = 'BE BG CZ DK DE EE IE EL ES FR HR IT CY LV LT LU HU MT NL AT PL PT RO SI SK FI SE'.split()
HEAD = {'C': 'סך כול היהודיות', 'D': 'חרדיות', 'E': 'דתיות', 'F': 'מסורתיות דתיות', 'G': 'מסורתיות לא כל כך דתיות', 'H': 'לא דתיות /חילוניות'}
TYPO = {'2005-20023': (2003, 2005), '2005-2023': (2003, 2005)}      # misprints for 2003 to 2005 in the editions; the values are the same in all of them
def edition(y):
    """(first year, last year) -> [all Jewish women, then the five groups]"""
    z = zipfile.ZipFile(f'{ROOT}/sources/idi_{y}_table_a6.xlsx'); ss = [''.join(t.text or '' for t in s.iter(M + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]; c = {}
    for x in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(M + 'c'):
        v = x.find(M + 'v')
        if v is not None: c[x.get('r')] = ss[int(v.text)].strip() if x.get('t') == 's' else float(v.text)
    assert all(c[k + ('5' if k == 'C' else '6')] == h for k, h in HEAD.items()), 'the columns have moved'
    out = {}
    for r in range(9, 40):
        p = c.get(f'B{r}')
        if not isinstance(p, str) or not re.match(r'\d{4}-\d{4,5}$', p): continue
        k = TYPO.get(p) or tuple(sorted(int(t) for t in p.split('-'))); assert k[1] - k[0] == 2, p; out[k] = [round(c[f'{q}{r}'], 2) for q in 'CDEFGH']
    return out
def israel():
    """all periods; the editions must agree wherever they overlap"""
    a = {}
    for y in (2024, 2025, 2026):
        for k, v in edition(y).items(): assert a.get(k, v) == v, (y, k, a[k], v); a[k] = v
    return dict(sorted(a.items()))
def europe(first, last):
    """[(average of the years, country)], highest first; only countries with all years"""
    with open(f'{ROOT}/sources/eurostat_total_fertility_rate.json', encoding='utf-8') as f: d = json.load(f)
    g = d['dimension']['geo']['category']; t = d['dimension']['time']['category']['index']; out = []
    for c in EU:
        v = [d['value'].get(str(g['index'][c] * len(t) + t[str(y)])) for y in range(first, last + 1)]
        if None not in v: out.append((sum(v) / len(v), g['label'][c], v))
    return sorted(out, reverse=True)
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def tables():
    a = israel(); o = {'1_children_per_jewish_woman_in_israel_1979_2024.tsv': [['first_year', 'last_year', 'all_jewish_women'] + GROUPS] + [[*k] + [f'{x:.2f}' for x in v] for k, v in a.items()]}
    o['2_european_union_2022_2024.tsv'] = [['country', '2022', '2023', '2024', 'average']] + [[n] + [f'{x:.2f}' for x in v] + [f'{m:.2f}'] for m, n, v in europe(2022, 2024)]
    b = [['first_year', 'last_year', 'secular_jewish_women_in_israel', 'highest_country_of_todays_eu', 'its_average', 'countries_with_data', 'countries_above']]
    for k, v in a.items(): e = europe(*k); b.append([*k, f'{v[5]:.2f}', e[0][1], f'{e[0][0]:.2f}', len(e), sum(x[0] > v[5] + 1e-9 for x in e)])
    o['3_secular_women_of_israel_and_the_highest_eu_country_by_period.tsv'] = b
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    a = israel(); ok('2022 to 2024: all, then from Haredi to secular', a[2022, 2024], [3.09, 6.75, 3.71, 2.71, 2.11, 1.85]); ok('periods, first, last', (len(a), min(a), max(a)), (24, (1979, 1981), (2022, 2024)))
    ok('periods in which the order is the same', sum(v[1] > v[2] > v[3] > v[4] > v[5] for v in a.values()), 24)
    e = europe(2022, 2024); ok('EU countries with all three years', len(e), 27); ok('highest', (e[0][1], round(e[0][0], 2)), ('Bulgaria', 1.77)); ok('EU countries above the secular women', sum(x[0] > 1.85 for x in e), 0); ok('highest single country and year', max(max(x[2]) for x in e), 1.81)
    o = europe(1991, 1993); ok('1991 to 1993: secular, highest, countries above', (a[1991, 1993][5], o[0][1], round(o[0][0], 2), sum(x[0] > 1.77 for x in o)), (1.77, 'Cyprus', 2.35, 9))
    h = {r['period']: float(r['administrative_records']) for r in tsv('idi_2026_box_1_two_counts_of_haredi_women.tsv')}['2022-2024']; ok('second count of Haredi women, and its distance to religious women', (h, round(h - a[2022, 2024][2], 2)), (6.04, 2.33))
    ok('largest effect of the cut in the allowance, percent', max(float(r['effect_of_the_cut_2004_2007_percent']) for r in tsv('working_paper_101_table_4_married_ultra_orthodox_women.tsv')), 2.7)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
