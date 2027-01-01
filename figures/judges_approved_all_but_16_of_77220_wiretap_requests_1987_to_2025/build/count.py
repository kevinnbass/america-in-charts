#!/usr/bin/env python3
"""How often judges said yes: makes the tables from the official files and rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources/'
def book(name):
    """rows of the first sheet of an .xlsx, as lists of words"""
    n = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(SRC + name) as z:
        words = [''.join(t.text or '' for t in s.iter(n + 't')).strip() for s in E.fromstring(z.read('xl/sharedStrings.xml'))]; out = []
        for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(n + 'row'):
            out.append([words[int(c.find(n + 'v').text)] if c.get('t') == 's' else c.find(n + 'v').text for c in r if c.find(n + 'v') is not None])
    return [r for r in out if r]
def rows(name):
    with open(SRC + name, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def first(b, name): return next(r for r in b if r[0] == name and r[1][:1].isdigit())[1:]   # a head row has words behind its name
W = book('wiretap_table_7_2015_to_2025.xlsx'); W18 = book('wiretap_table_7_2008_to_2018.xlsx'); CRIME = book('delayed_notice_table_2_2024.xlsx'); ACT = book('delayed_notice_table_1_2024.xlsx')
def wiretaps():
    """year -> (requested, approved); where two tables have the same year they must agree; for 2018 the report of that year stands (2,939 requests), the later ones print 2,937"""
    o = {}
    new = [('2025', y, a, b) for y, a, b in zip(first(W, 'Year of Intercepts'), first(W, 'Intercept applications requested'), first(W, 'Intercept applications authorized'))]
    own = [('2018', y, a, b) for y, a, b in zip(first(W18, 'Year of Intercepts'), first(W18, 'Intercept applications requested'), first(W18, 'Intercept applications authorized'))]
    assert [r[2:] for r in own + new if r[1] == '2018'] == [('2939', '2937'), ('2937', '2937')]; new = [r for r in new if r[1] != '2018']
    for rep, y, a, b in [tuple(r.values()) for r in rows('wiretap_rows_from_the_pdf_tables.tsv')] + own + new:
        v = (int(a), int(b)); assert o.get(int(y), v) == v, ('two tables differ', y); o[int(y)] = v
    return dict(sorted(o.items()))
WT = wiretaps(); YEARS = list(WT); ASKED = sum(v[0] for v in WT.values()); YES = sum(v[1] for v in WT.values()); GAP = ASKED - YES
DRUGS, TERROR = (int(first(CRIME, k)[2]) for k in ('Drugs', 'Terrorism')); SEARCH = [int(x) for x in first(ACT, 'Total')]   # all, warrants 4, extensions 4
REST = SEARCH[1] - DRUGS - TERROR
SPELLED = {1988: 2, 1996: 1, 1998: 2, 2002: 1, 2005: 1, 2010: 1, 2011: 2, 2012: 2, 2013: 1, 2014: 1, 2016: 2, 2018: 2}   # named as denied in a table row or in the text of the report
DN = rows('delayed_notice_rows_2007_to_2024.tsv'); FI = rows('intelligence_court_rows_2016_to_2025.tsv')
def tables():
    T = {'1_wiretap_requests_1987_2025.tsv': [['year', 'requested', 'approved', 'not_approved', 'named_as_denied_in_the_report']] + [[y, a, b, a - b, SPELLED.get(y, 0)] for y, (a, b) in WT.items()] + [['all', ASKED, YES, GAP, sum(SPELLED.values())]],
         '2_searches_with_late_notice_2007_2024.tsv': [list(DN[0])] + [list(r.values()) for r in DN],
         '3_crimes_named_in_late_notice_requests_2024.tsv': [['crime', 'requests', 'percent']] + [[k, v, f'{100 * v / SEARCH[1]:.1f}'] for k, v in (('drugs', DRUGS), ('terrorism', TERROR), ('all other', REST), ('all', SEARCH[1]))],
         '4_intelligence_court_2016_2025.tsv': [list(FI[0]) + ['changed_cut_or_refused']] + [list(r.values()) + [sum(int(r[k]) for k in ('modified', 'denied_in_part', 'denied_in_full'))] for r in FI]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {y} | {a:,} | {b:,} | {a - b} |' for y, (a, b) in WT.items()] + [f'| **All 39 years** | **{ASKED:,}** | **{YES:,}** | **{GAP}** |']
    n = lambda x: f'{int(x):,}' if x.isdigit() else x
    o += [f"| {r['fiscal_year']} | {n(r['requests'])} | {r['denied']} | {n(r['extensions_requested'])} | {r['extensions_denied']} | {n(r['requests_naming_drugs'])} | {r['requests_naming_terrorism']} |" for r in DN]
    return o + [f"| {r['year']} | {n(r['requests'])} | {r['modified']} | {r['denied_in_part']} | {r['denied_in_full']} |" for r in FI]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['file_here'] and not r['file_here'].endswith('.tsv'):
                with open(SRC + r['file_here'], 'rb') as g: ok('official file ' + r['file_here'], hashlib.sha256(g.read()).hexdigest() == r['sha256_of_the_official_file'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the three tables on the page', [l for l in page if re.match(r'\| (\*\*All|\d{4} )', l)] == page_rows())
    ok('every year from 1987 to 2025', YEARS, list(range(1987, 2026)))
    ok('wiretaps: asked, approved, not approved', [ASKED, YES, GAP], [77222, 77204, 18])
    ok('every gap between asked and approved is named as denied in a report', {y: a - b for y, (a, b) in WT.items() if a != b}, SPELLED)
    ok('average wiretap of 2025: people, communications, incriminating', [round(float(first(W, k)[-1])) for k in ('Avg. number of persons intercepted [2]', 'Average number of intercepted communications [2]', 'Average number of incriminating intercepted communications [2]')], [153, 6504, 1184])
    ok('late notice, 2024', SEARCH, [25217, 17475, 17424, 26, 25, 7742, 7735, 5, 2])
    ok('the year 2024 in the rows is the official table', [int(DN[-1][k]) for k in list(DN[-1])[1:]], SEARCH[1:] + [DRUGS, TERROR])
    ok('drugs, terrorism, all other', [DRUGS, TERROR, REST], [12040, 145, 5290])
    num = lambda r, *k: [int(r[x]) for x in k]
    ok('requests are the sum of their parts, every year', all(int(r['requests']) == sum(num(r, 'granted', 'granted_as_modified', 'denied')) and int(r['extensions_requested']) == sum(num(r, 'extensions_granted', 'extensions_modified', 'extensions_denied')) for r in DN))
    ok('denied, all printed years', [int(r['denied']) for r in DN], [0, 3, 16, 10, 5, 26, 22, 18, 36, 9, 26, 16, 52, 55, 73, 25])
    ok('intelligence court 2025', num(FI[-1], 'requests', 'granted', 'modified', 'denied_in_part', 'denied_in_full'), [287, 179, 91, 15, 4])
    ok('rows of the intelligence court', hashlib.sha256('|'.join(','.join(r.values()) for r in FI).encode()).hexdigest()[:16], FI_SUM)
    ok('rows of the late notice reports', hashlib.sha256('|'.join(','.join(r.values()) for r in DN).encode()).hexdigest()[:16], DN_SUM)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
FI_SUM = 'd989a0fc8cafc88a'; DN_SUM = '7a9880860f7ff630'
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
