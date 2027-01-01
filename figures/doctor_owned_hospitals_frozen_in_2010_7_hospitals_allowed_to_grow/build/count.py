#!/usr/bin/env python3
"""Doctor-owned hospitals: makes the tables from the rows and the workbook in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def sheet():
    """the one sheet of the official workbook as a list of rows"""
    N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(f'{ROOT}/sources/nhe_table_23_prices.xlsx') as z:
        S = [''.join(t.text or '' for t in s.iter(N + 't')) for s in ET.fromstring(z.read('xl/sharedStrings.xml')).iter(N + 'si')]
        name = sorted(n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml$', n))[0]; out = []
        for r in ET.fromstring(z.read(name)).iter(N + 'row'):
            d = {}
            for c in r.iter(N + 'c'):
                v = c.find(N + 'v')
                if v is not None: d[re.match('[A-Z]+', c.get('r')).group()] = S[int(v.text)] if c.get('t') == 's' else float(v.text) if c.get('t') != 'str' else v.text
            out.append(d)
    return out
def prices():
    B = sheet(); head = next(r for r in B if str(r.get('B', '')).replace('.0', '') == '1980'); cols = {int(float(v)): k for k, v in head.items() if k != 'A'}
    top = next(i for i, r in enumerate(B) if r.get('B') == 'Price Index'); P = {}
    for r in B[top + 1:top + 18]:
        if r.get('A') in ('Hospital Care', 'Physician and Clinical Services'): P[r['A']] = {y: round(float(r[c]), 1) for y, c in cols.items()}
    return P
P = prices(); H, D = P['Hospital Care'], P['Physician and Clinical Services']; YEARS = list(range(2010, 2026))
def rise(s, a, b): return 100 * s[b] / s[a] - 100
def granted(): return [r for r in rows('requests.tsv') if r['decision'] == 'approved']
def pct(r, who): return 100 * int(r[who + '_cases']) / int(r[who + '_patients'])
def tables():
    T = {'1_prices_2010_2025.tsv': [['year', 'hospital_price_index', 'doctors_and_clinics_price_index', 'hospital_rise_since_2010_percent', 'doctors_and_clinics_rise_since_2010_percent']] + [[y, H[y], D[y], f'{rise(H, 2010, y):.1f}', f'{rise(D, 2010, y):.1f}'] for y in YEARS],
         '2_requests_to_grow.tsv': [list(rows('requests.tsv')[0])] + [list(r.values()) for r in rows('requests.tsv')],
         '3_deaths_and_returns_heart_hospitals_2003.tsv': [['measure', 'patients', 'doctors_hospitals_percent', 'rival_hospitals_percent']] + [[r['measure'], r['patients'], f"{pct(r, 'doctors_hospitals'):.2f}", f"{pct(r, 'rival_hospitals'):.2f}"] for r in rows('deaths_and_returns.tsv')],
         '4_bills.tsv': [list(rows('bills.tsv')[0])] + [list(r.values()) for r in rows('bills.tsv')]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f"| {r['hospital']}, {r['place']} | {r['published']} | {r['decision']} | {r['beds_and_rooms_added'] or '-'} |" for r in rows('requests.tsv')]
    o += [f"| {r['measure']} | {r['patients']} | {pct(r, 'doctors_hospitals'):.1f}% | {pct(r, 'rival_hospitals'):.1f}% |" for r in rows('deaths_and_returns.tsv')]
    return o + [f'| {y} | {H[y]} | {D[y]} | {rise(H, 2010, y):.0f}% | {rise(D, 2010, y):.0f}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the tables on the page', [l for l in page.splitlines() if l.startswith('| ') and not l.startswith(('| Hospital |', '| What |', '| Year |'))] == page_rows())
    ok('requests, approvals, hospitals approved', [len(rows('requests.tsv')), len(granted()), len({r['hospital'] for r in granted()})], [9, 8, 7])
    ok('rise 2010 to 2025, percent', [round(rise(H, 2010, 2025)), round(rise(D, 2010, 2025))], [41, 13])
    ok('rise 2000 to 2010, percent', [round(rise(H, 2000, 2010)), round(rise(D, 2000, 2010))], [45, 21])
    M = [r for r in rows('deaths_and_returns.tsv') if r['patients'] == 'severely ill, major heart group']
    ok('died, and readmitted, of 100', [[round(pct(r, w)) for w in ('doctors_hospitals', 'rival_hospitals')] for r in M], [[10, 12], [15, 11]])
    ok('fewer deaths in all six groups, more returns in all six', [all((pct(r, 'doctors_hospitals') < pct(r, 'rival_hospitals')) == (r['measure'] == 'died in hospital') for r in rows('deaths_and_returns.tsv')), len(rows('deaths_and_returns.tsv'))], [True, 12])
    W = {r['id']: r['words'] for r in rows('passages.tsv')}
    with open(f'{ROOT}/build/card.json', encoding='utf-8') as f: C = [p['text'].replace('==', '') for p in json.load(f)['passage']]
    ok('the card has the words of the letter', C == [W['lobby_competition'], W['lobby_ban']])
    ok('quotations on the page stand in the passages', all(q in ' '.join(W.values()) for q in re.findall(r'^> (.+)$', page, re.M)))
    ok('recorded votes on the six bills', sum(int(r['recorded_votes']) for r in rows('bills.tsv')), 0)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
