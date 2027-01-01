#!/usr/bin/env python3
"""Who pays for U.S. research and development and who does it, 1953 to 2024.
  python3 build/count.py                  makes tables/*.tsv from sources/
  python3 build/count.py --check          makes them again and compares; tests the digits and percentages in README.md's title and opening paragraphs, two wordings there, the rows of its first table and the digits and percentages in ALT.txt and ALT__v2.txt
  python3 build/count.py --papers FOLDER  compares the years and columns used with the text of the printed report and looks up the typed numbers (needs pdftotext)
Standard library only."""
import os, re, subprocess, sys, zipfile
import xml.etree.ElementTree as ET
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8').read()
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
YEARS = list(range(1953, 2025))

def sheet(n):
    """table n of NSF 26-313: (current dollars, constant 2017 dollars), each {year: {column letter: number}}; table 1 has one block"""
    z = zipfile.ZipFile(f'{S}/nsf26313-tab{n:03d}.xlsx')
    ss = [''.join(t.text or '' for t in s.iter(N + 't')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    out = [{}, {}]; k = 0
    for r in ET.fromstring(z.read(sorted(x for x in z.namelist() if x.startswith('xl/worksheets/sheet'))[0])).iter(N + 'row'):
        d = {}
        for c in r:
            v = c.find(N + 'v')
            if v is not None: d[re.match('[A-Z]+', c.get('r')).group(0)] = ss[int(v.text)] if c.get('t') == 's' else v.text
        a = d.get('A', '')
        if a.startswith('Constant'): k = 1
        if re.match(r'(19|20)\d\d(\.0|[a-z]+)?$', a):
            row = {}
            for c, v in d.items():
                try: row[c] = float(v)
                except ValueError: row[c] = 0.0                      # NA: not collected in that year
            out[k][int(a[:4])] = row
    return out

_c = {}
def t(n, k=0):
    if n not in _c: _c[n] = sheet(n)
    return _c[n][k]
pc = lambda a, b: 100 * a / b
# table 6 to 8, who pays (all, basic, applied): B all, C Washington, O companies.   table 2 to 4, who does it: B all, C Washington's own labs and centers, G states, I companies (K paid by Washington), P universities (Q paid by Washington), V nonprofits
def pays(y, tabs=(6,)):
    a = sum(t(n)[y]['B'] for n in tabs); c = sum(t(n)[y]['O'] for n in tabs); w = sum(t(n)[y]['C'] for n in tabs)
    return a, c, w, pc(c, a), pc(w, a)
def does(y, n=2):
    r = t(n)[y]; return [pc(r[c], r['B']) for c in 'IPC'] + [pc(r['V'] + r['G'], r['B'])]

# typed from two later releases: company survey 2024 (NSF 27-301, table 1), millions of dollars, companies with 10 or more employees
BERD = {'all_2023': 721792, 'all_2024': 765082, 'federal_2023': 32008, 'federal_2024': 30995, 'basic_2023': 43465, 'basic_2024': 40530, 'development_2024': 608194}
def newest():
    """2024 again with the survey's count in place of the estimate. The smallest companies (1 to 9 employees) stay as in 2023."""
    r, p = t(2), t(6)[2024]; small, smallfed = r[2023]['I'] - BERD['all_2023'], r[2023]['K'] - BERD['federal_2023']
    d, f = BERD['all_2024'] + small - r[2024]['I'], BERD['federal_2024'] + smallfed - r[2024]['K']; a = p['B'] + d
    b = t(3)[2024]; e = BERD['basic_2024'] + t(3)[2023]['I'] - BERD['basic_2023'] - b['I']
    return {'all': a, 'companies_percent': pc(p['O'] + d - f, a), 'washington_percent': pc(p['C'] + f, a), 'washington_part_of_company_work_percent': pc(r[2024]['K'] + f, r[2024]['I'] + d),
            'basic_all': b['B'] + e, 'companies_part_of_basic_percent': pc(b['I'] + e, b['B'] + e), 'universities_part_of_basic_percent': pc(b['P'], b['B'] + e)}

def tables():
    o = {}; f = lambda v: f'{v:.2f}'
    o['1_who_pays_1953_2024.tsv'] = [['year', 'all_million_dollars', 'companies_million_dollars', 'washington_million_dollars', 'companies_percent', 'washington_percent', 'everybody_else_percent']] + [
        [y, int(a), int(c), int(w), f(x), f(z), f(100 - x - z)] for y in YEARS for a, c, w, x, z in [pays(y)]]
    o['2_who_does_it_1953_2024.tsv'] = [['year', 'companies_percent', 'universities_percent', 'washingtons_labs_and_centers_percent', 'nonprofits_and_states_percent', 'part_of_the_companies_work_paid_by_washington_percent', 'development_part_of_the_companies_work_percent']] + [
        [y, *map(f, does(y)), f(pc(t(2)[y]['K'], t(2)[y]['I'])), f(pc(t(5)[y]['I'], t(2)[y]['I']))] for y in YEARS]
    o['3_who_pays_without_development.tsv'] = [['year', 'basic_and_applied_million_dollars', 'companies_percent', 'washington_percent']] + [[y, int(a), f(x), f(z)] for y in YEARS for a, c, w, x, z in [pays(y, (7, 8))]]
    o['4_basic_research.tsv'] = [['year', 'basic_million_dollars', 'paid_by_companies_percent', 'paid_by_washington_percent', 'done_by_companies_percent', 'done_by_universities_percent', 'done_in_washingtons_labs_and_centers_percent', 'done_by_nonprofits_and_states_percent', 'part_of_the_universities_basic_research_paid_by_washington_percent']] + [
        [y, int(a), f(x), f(z), *map(f, does(y, 3)), f(pc(t(3)[y]['Q'], t(3)[y]['P']))] for y in YEARS for a, c, w, x, z in [pays(y, (7,))]]
    o['5_after_inflation.tsv'] = [['year', 'companies_million_2017_dollars', 'washington_million_2017_dollars', 'companies_percent_of_gdp', 'washington_percent_of_gdp', 'washington_for_work_at_companies_million_2017_dollars']] + [
        [y, int(t(6, 1)[y]['O']), int(t(6, 1)[y]['C']), t(1)[y]['L'], t(1)[y]['M'], int(t(2, 1)[y]['K'])] for y in YEARS]
    a, c, w, x, z = pays(2024); n = newest(); b = does(2024, 3)
    o['6_2024_with_the_newest_company_count.tsv'] = [['measure', 'national_patterns_february_2026', 'with_the_company_survey_of_october_2026']] + [
        ['all_million_dollars', int(a), int(n['all'])], ['paid_by_companies_percent', f(x), f(n['companies_percent'])], ['paid_by_washington_percent', f(z), f(n['washington_percent'])],
        ['part_of_the_companies_work_paid_by_washington_percent', f(pc(t(2)[2024]['K'], t(2)[2024]['I'])), f(n['washington_part_of_company_work_percent'])],
        ['basic_research_million_dollars', int(t(3)[2024]['B']), int(n['basic_all'])], ['basic_research_done_by_companies_percent', f(b[0]), f(n['companies_part_of_basic_percent'])], ['basic_research_done_by_universities_percent', f(b[1]), f(n['universities_part_of_basic_percent'])]]
    o['7_who_pays_every_tenth_year.tsv'] = [['year', 'who_pays', 'million_dollars', 'all_funders_million_dollars', 'percent']] + [
        [y, who, int(v), int(a), f'{pc(v, a):.4f}'] for y in range(1964, 2025, 10) for a, c, w, x, z in [pays(y)] for who, v in (('Washington', w), ('Companies', c))]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}

def check():
    bad = 0; r = lambda v: f'{v:.0f}%'
    def ok(what, a, b=True):
        nonlocal bad; g = a == b; bad += not g; print('OK  ' if g else 'BAD ', what, '' if a is True else a, '' if g else f'wanted {b}')
    for n, x in tables().items(): ok('made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    s = {y: pays(y) for y in YEARS}; lead = [y for y in YEARS if s[y][3] > s[y][4]]
    ok('every year from 1953 to 2024', sorted(t(6)), YEARS); ok('companies lead in every year since 1980 and in none before', lead, list(range(1980, 2025)))
    ok('Washington highest in', max(YEARS, key=lambda y: s[y][4]), 1964)
    ok('1964 and 2024, companies and Washington', [r(s[y][k]) for y in (1964, 2024) for k in (3, 4)], ['31%', '67%', '75%', '19%'])
    # a second way: who pays, added up from the tables that are sorted by who does the work
    p = t(2); ok('Washington again from table 2, every year, within 3 million', max(abs(sum(p[y][c] for c in 'DFHKQW') - s[y][2]) for y in YEARS) <= 3)
    ok('both again as shares of GDP, table 1, every year within 0.6 points', max(max(abs(pc(t(1)[y]['L'], t(1)[y]['G']) - s[y][3]), abs(pc(t(1)[y]['M'], t(1)[y]['G']) - s[y][4])) for y in YEARS) < .6)
    ok('basic, applied and development add up to all, within 5 million', max(abs(t(3)[y]['B'] + t(4)[y]['B'] + t(5)[y]['B'] - p[y]['B']) for y in YEARS) <= 5)
    ok('companies did the most work in every year, least in', (lambda m: (round(m[0], 1), m[1]))(min((does(y)[0], y) for y in YEARS)), (65.8, 1975))
    ok('Washington paid more than half of the companies work', [y for y in YEARS if p[y]['K'] > p[y]['I'] / 2], list(range(1957, 1967)))
    ok('... in 1964 and 2023', [round(pc(p[y]['K'], p[y]['I']), 1) for y in (1964, 2023)], [55.6, 4.5])
    n = pays(2023, (7, 8)); ok('without development 2023', [r(n[3]), r(n[4])], ['50%', '33%'])
    b = pays(2023, (7,)); ok('basic research 2023: companies, Washington, universities do, Washington pays of theirs', [r(b[3]), r(b[4]), r(does(2023, 3)[1]), r(pc(t(3)[2023]['Q'], t(3)[2023]['P']))], ['34%', '41%', '47%', '53%'])
    ok('Washington pays more of basic research than companies in every year', all(pays(y, (7,))[4] > pays(y, (7,))[3] for y in YEARS))
    q = t(6, 1); x = [round(q[2024][c] / q[1964][c], 1) for c in 'CO']; ok('after inflation, 2024 over 1964: Washington, companies', x, [1.9, 16.4])
    i = t(2, 1); cut = 100 - pc(i[2024]['K'], i[1964]['K']); ok('after inflation, Washington for work at companies, 2024 under 1964', r(cut), '36%')
    w = newest(); ok('2024 with the newest company count: companies, Washington', [r(w['companies_percent']), r(w['washington_percent'])], ['75%', '18%'])
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'); top = R.split('\n![')[0]
    want = [r(s[1964][4]), r(s[2024][3]), '1964', r(s[1964][4]), r(s[1964][3]), '2024', r(s[2024][3]), r(s[2024][4]), str(lead[0]),
            r(does(1964)[0]), '1964', r(does(2024)[0]), '2024', '1964', r(pc(p[1964]['K'], p[1964]['I'])), '2023', '5%', r(cut), '2024', '1964', '2024', '1964', f'{q[2024]["O"] / q[1964]["O"]:.0f}']
    ok('digits and percentages in the title and opening paragraphs of README.md', re.findall(r'\d+%?', top), want); ok('... "less than 5%" and "nearly twice"', 'less than 5%' in top and pc(p[2023]['K'], p[2023]['I']) < 5 and 'nearly twice as much in 2024 as in 1964' in top and 1.8 < q[2024]['C'] / q[1964]['C'] < 2)
    for y in (1953, 1964, 1979, 1980, 2000, 2023, 2024):
        row = next((l for l in R.split('\n') if l.startswith(f'| {y} |')), ''); d = does(y)
        ok(f'README.md row {y}', row, f'| {y} | ${s[y][0] / 1000:,.1f} billion | {r(s[y][3])} | {r(s[y][4])} | {r(d[0])} | {r(d[1])} | {r(d[2])} |')
    a, z, e = s[1964], s[2024], s[1953]
    ok('digits and percentages in ALT.txt', re.findall(r'\d+%?', A), [r(a[4]), r(z[3]), '1953', '2024', r(e[4]), r(a[4]), '1964', r(z[4]), '2024', r(e[3]), '1953', r(a[3]), '1964', r(z[3]), '2024',
        str(lead[0] - 1), str(lead[0]), str(lead[0]), r(100 - z[3] - z[4]), '2024', '2024', '2008', '2016', '2023', '2026'])
    A2, ten = read(f'{ROOT}/ALT__v2.txt'), range(1964, 2025, 10)
    ok('digits and percentages in ALT__v2.txt', re.findall(r'\d+%?', A2), [v for k in (4, 3) for y in ten for v in (str(y), r(s[y][k]))] + ['2024', '1964', '2026', '6', '7'])
    ok('more than half: Washington in 1964, companies in 2024', s[1964][4] > 50 and s[2024][3] > 50)
    ok('Washington between the years drawn: 2000, 2004, 2009', [f'{s[y][4]:.1f}%' for y in (2000, 2004, 2009)], ['25.1%', '30.0%', '31.2%'])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(folder):
    bad = 0; txt = lambda f: subprocess.run(['pdftotext', '-layout', f'{folder}/{f}', '-'], capture_output=True, text=True, check=True).stdout
    def ok(what, g):
        nonlocal bad; bad += not g; print('OK  ' if g else 'BAD ', what)
    lines = txt('nsf26313.pdf').split('\n'); miss = []; count = 0
    for n, cols, k in ((2, 'BCIKPV', 0), (3, 'BCIPQ', 0), (5, 'BI', 0), (6, 'BCO', 0), (7, 'BCO', 0), (8, 'BCO', 0), (2, 'BK', 1), (6, 'BCO', 1)):
        for y in YEARS:
            want = [f'{t(n, k)[y][c]:,.0f}' for c in cols]; count += len(want); near = []
            for l in lines:
                m = re.match(rf'\s*{y}[a-z]?\s', l)
                if m: near.append(l[m.end():].split())
            if not any(set(want) <= set(g) and g[0] == want[0] for g in near): miss.append((n, k, y))
    ok(f'{count} numbers stand in the lines of their year in the printed report; not found: {miss}', not miss)
    b = txt('nsf27301.pdf')
    for k, v in BERD.items(): ok(f'company survey, {k} {v:,}', f'{v:,}' in b)
    m = ' '.join(txt('moretti_steinwender_vanreenen.pdf').split())
    for w in ('generates a 5% to 6% additional increase in privately funded R&D', '26 industries, and 23 years, from 1987 to 2009', 'is associated with a 1.2% increase'): ok('the study: ' + w, w in m or all(x in m for x in w.split(', ')))
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    print('tables made')
