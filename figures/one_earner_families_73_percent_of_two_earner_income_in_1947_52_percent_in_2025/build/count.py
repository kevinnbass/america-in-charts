#!/usr/bin/env python3
"""American families by number of earners: makes the tables from the official workbooks in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv and the large table in README.md
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def read(name):
    """cells of the one sheet of a workbook, {'A1': text}"""
    z = zipfile.ZipFile(f'{ROOT}/sources/{name}'); strings = [''.join(t.text or '' for t in s.iter(NS + 't')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]; out = {}
    for c in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(NS + 'c'):
        v = c.find(NS + 'v')
        if v is not None: out[c.get('r')] = strings[int(v.text)] if c.get('t') == 's' else v.text
    return out
F, A = read('f12ar.xlsx'), read('f11ar.xlsx')
BLOCK = {'all': (7, 'All Families'), 'none': (91, 'No Earners'), 'one': (175, 'One Earner'), 'two': (259, 'Two Earners')}
def num(s): return None if s == 'N' else int(s)
def rows():
    """one dict for each row of the official table, oldest first; 2013 and 2017 stand there twice"""
    for top, name in BLOCK.values(): assert F[f'A{top}'] == name and F[f'B{top + 1}'] == 'Number (thousands)' and F[f'C{top + 1}'] == 'Median income' and F[f'D{top + 2}'].split() == ['2025', 'dollars'], name
    assert A['A511'] == '65 Years and Older'; out = []
    for r in range(90, 9, -1):
        label = F[f'A{r}']; d = {'label': label, 'year': int(label[:4]), 'note': ' '.join(re.findall(r'\((\d+)\)', label))}
        for k, (top, _) in BLOCK.items():
            q = top + r - 7; assert F[f'A{q}'] == label; d[k] = num(F[f'B{q}']); d['m_' + k] = num(F[f'D{q}'])
        assert A[f'A{r + 504}'] == label; d['all_f11'] = num(A[f'B{r}']); d['older'] = num(A[f'B{r + 504}'])
        d['ratio'] = 100 * d['m_one'] / d['m_two']; d['gap'] = d['m_two'] - d['m_one']
        for k in ('none', 'one', 'two'): d['s_' + k] = None if d[k] is None else 100 * d[k] / d['all']
        d['s_older'] = None if d['older'] is None else 100 * d['older'] / d['all_f11']
        d['s_work'] = None if d['one'] is None else 100 * d['one'] / (d['all'] - d['none']); out.append(d)
    return out
ROWS = rows()
def at(y, newest=True): return [d for d in ROWS if d['year'] == y][-1 if newest else 0]
def p1(x): return 'N' if x is None else f'{x:.1f}'
def n(x): return 'N' if x is None else str(x)
def tables():
    T = {'1_median_income_one_and_two_earners_1947_2025.tsv': [['year', 'census_note', 'one_earner_median_2025_dollars', 'two_earners_median_2025_dollars', 'one_as_percent_of_two', 'gap_2025_dollars']] + [[d['year'], d['note'], d['m_one'], d['m_two'], p1(d['ratio']), d['gap']] for d in ROWS],
         '2_families_by_earners_1947_2025.tsv': [['year', 'census_note', 'all_families_thousands', 'no_earner_thousands', 'one_earner_thousands', 'two_earners_thousands', 'no_earner_percent', 'one_earner_percent', 'two_earners_percent', 'one_earner_percent_of_families_with_an_earner']] + [[d['year'], d['note'], d['all'], n(d['none']), n(d['one']), n(d['two']), p1(d['s_none']), p1(d['s_one']), p1(d['s_two']), p1(d['s_work'])] for d in ROWS],
         '3_families_with_a_householder_65_or_older_1947_2025.tsv': [['year', 'census_note', 'all_families_thousands', 'householder_65_or_older_thousands', 'percent']] + [[d['year'], d['note'], d['all_f11'], n(d['older']), p1(d['s_older'])] for d in ROWS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
MARK = ('<!-- table: start -->\n', '<!-- table: end -->')
def page_table():
    twice = {(2013, '38'): ' (old questions)', (2013, '39'): ' (new questions)', (2017, ''): ' (old processing)', (2017, '40'): ' (new processing)'}
    o = ['| Year | One earner, median income | Two earners, median income | One as a share of two | Gap | Families with one earner, share of all | Families with one earner | All families |', '|---|---|---|---|---|---|---|---|']
    for d in ROWS: o.append(f"| {d['year']}{twice.get((d['year'], d['note']), '')} | ${d['m_one']:,} | ${d['m_two']:,} | {d['ratio']:.1f}% | ${d['gap']:,} | " + ('not available | not available' if d['one'] is None else f"{d['s_one']:.1f}% | {d['one'] * 1000:,}") + f" | {d['all'] * 1000:,} |")
    return '\n'.join(o) + '\n'
def page():
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: return f.read()
def page_lines():
    """rows and phrases with numbers that the page has to carry outside the large table"""
    a, z, s, f = at(1947), at(2025), at(1973), at(2014); usd = lambda *v: ' | '.join(f'${x:,}' for x in v); pc = lambda k, d: f'{d[k]:.1f}%'; mil = lambda d: f"{d['one'] / 1000:.1f} million"; up = lambda k, x, y: f'{100 * (y[k] / x[k] - 1):.0f}%'
    low = min((d for d in ROWS if 1973 < d['year'] < 2014), key=lambda d: d['m_one'])
    return [f"# One-earner families fell from {a['ratio']:.0f}% to {z['ratio']:.0f}% of two-earner income", f"with one earner was {a['ratio']:.0f}% of the median income of families with two earners. In 2025, it was {z['ratio']:.0f}%.**",
            f"| Median income, one earner | {usd(a['m_one'], z['m_one'])} |", f"| Median income, two earners | {usd(a['m_two'], z['m_two'])} |", f"| One earner as a share of two | {pc('ratio', a)} | {pc('ratio', z)} |", f"| Gap between the two | {usd(a['gap'], z['gap'])} |"] + \
           [f"| Families with {w}, share of all | {pc(k, a)} | {pc(k, z)} |" for w, k in (('exactly one earner', 's_one'), ('exactly two earners', 's_two'), ('no earner', 's_none'))] + \
           [f"| Median income, {w} | {usd(s[k], f[k], z[k])} |" for w, k in (('one earner', 'm_one'), ('two earners', 'm_two'))] + \
           [f"![Median income of families with one earner as a share of that of families with two earners, every year: {a['ratio']:.0f}% in 1947, {at(1960)['ratio']:.0f}% in 1960, {z['ratio']:.0f}% in 2025]", f"one earner from ${a['m_one']:,} in 1947 to ${z['m_one']:,} in 2025, two earners from ${a['m_two']:,} to ${z['m_two']:,}]",
            f"the one-earner median rose by {up('m_one', a, z)} from 1947 to 2025, the two-earner median by {up('m_two', a, z)}.", f"at ${low['m_one']:,} in {low['year']}. The two-earner median was {up('m_two', s, f)} higher in 2014 than in 1973",
            f"the gap was ${a['gap']:,} in 1947 and ${z['gap']:,} in 2025", f"Yes: ${a['m_one']:,} in 1947, ${z['m_one']:,} in 2025. By 1973 it was already ${s['m_one']:,}.", f"in {pc('s_older', a)} of families in 1947 and in {pc('s_older', z)} in 2025", f"went from {pc('s_work', a)} to {pc('s_work', z)} of the rest",
            f"The ratio was {pc('ratio', at(2007))} in 2007 and {pc('ratio', z)} in 2025", f"rose from {a['ratio']:.0f}% in 1947 to {at(1960)['ratio']:.0f}% in 1960, and from {pc('ratio', at(2024))} in 2024 to {pc('ratio', z)} in 2025", f"already {pc('s_one', at(1980))} in 1980, and it was lower in 1989 ({pc('s_one', at(1989))}) than in 2025 ({pc('s_one', z)})", f"from about {mil(a)} to about {mil(z)}"]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pin = {r['file_here']: r['sha256_of_the_official_file'] for r in csv.DictReader(f, delimiter='\t')}
    for w in ('f12ar.xlsx', 'f11ar.xlsx'):
        with open(f'{ROOT}/sources/{w}', 'rb') as f: ok(w + ' is the official file', hashlib.sha256(f.read()).hexdigest() == pin[w])
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    ok('the large table on the page', page().split(MARK[0])[1].split(MARK[1])[0] == page_table())
    ok('rows and phrases with numbers on the page that are missing or changed', [l for l in page_lines() if page().count(l) != 1], [])
    ok('two earners above one in every year', all(d['gap'] > 0 for d in ROWS))
    a, z = at(1947), at(2025)
    ok('81 rows, 79 years', (len(ROWS), sorted({d['year'] for d in ROWS}) == list(range(1947, 2026))), (81, True))
    ok('one as percent of two', [round(d['ratio'], 1) for d in (a, at(1960), at(1980), at(2007), at(2024), z)], [73.0, 80.6, 67.8, 51.5, 50.5, 51.8])
    ok('most and least', [(d['year']) for d in (max(ROWS, key=lambda d: d['ratio']), min(ROWS, key=lambda d: d['ratio']))], [1960, 2024])
    ok('medians 1947 and 2025', [a['m_one'], a['m_two'], z['m_one'], z['m_two']], [32400, 44380, 76460, 147500])
    ok('rise after inflation, percent', [round(100 * (z[k] / a[k] - 1)) for k in ('m_one', 'm_two')], [136, 232])
    ok('gap', [a['gap'], z['gap']], [11980, 71040]); ok('gap of 2025 as percent of the one-earner median', round(100 * z['gap'] / z['m_one']), 93)
    ok('1973 and 2014, one and two earners', [at(y)[k] for y in (1973, 2014) for k in ('m_one', 'm_two')], [62050, 83580, 61880, 120500]); ok('two earners 1973 to 2014, percent', round(100 * (at(2014)['m_two'] / at(1973)['m_two'] - 1)), 44)
    ok('least one-earner median between', min((d['m_one'], d['year']) for d in ROWS if 1973 < d['year'] < 2014), (53860, 1993))
    ok('years between 1973 and 2014 above the median of 1973', sorted({d['year'] for d in ROWS if 1973 < d['year'] <= 2014 and d['m_one'] > at(1973)['m_one']}), [2006])
    ok('share with one earner', [p1(d['s_one']) for d in (a, at(1955), at(1956), at(1980), at(1989), at(2013, False), at(2013), z)], ['58.8', '50.8', '48.5', '30.8', '27.5', '33.5', '34.3', '30.7'])
    ok('no earner, two earners, older householder, 1947 and 2025', [p1(d[k]) for k in ('s_none', 's_two', 's_older') for d in (a, z)], ['6.0', '17.6', '26.5', '40.8', '11.7', '25.5'])
    ok('one earner among families with an earner', [p1(d['s_work']) for d in (a, z)], ['62.5', '37.2']); ok('families with one earner, thousands', [a['one'], z['one']], [21890, 26990])
    ok('years in which the two tables give another number of families', [(d['year'], d['all'], d['all_f11']) for d in ROWS if d['all'] != d['all_f11']], [(1952, 41830, 40830)])
    ok('year without a count', [d['year'] for d in ROWS if d['one'] is None], [1953])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
    t = page(); h, rest = t.split(MARK[0]); tail = rest.split(MARK[1])[1]
    with open(f'{ROOT}/README.md', 'w', encoding='utf-8') as f: f.write(h + MARK[0] + page_table() + MARK[1] + tail)
