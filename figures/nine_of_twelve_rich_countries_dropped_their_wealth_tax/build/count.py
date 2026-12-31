#!/usr/bin/env python3
"""Nine of twelve rich countries have dropped their yearly tax on people's wealth.
  python3 build/count.py                  writes tables/*.tsv from sources/
  python3 build/count.py --check          makes the tables again, compares them with the saved ones and with the passages, and tests the first lines and two tables of README.md and the years in ALT.txt
  python3 build/count.py --papers FOLDER  cuts the money rows and passages again from the original files (addresses: sources.tsv), compares them with
                                          sources/, and works out each share a second way, from the OECD's own percent-of-GDP table (needs pdftotext)
Without --papers it reads only this folder."""
import csv, html, io, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
read = lambda p: open(p, encoding='utf-8-sig', errors='replace').read()
tsv = lambda n: list(csv.DictReader(io.StringIO(read(f'{S}/{n}')), delimiter='\t'))
flat = lambda s: ' '.join(s.replace('\u2019', "'").split())
LAST = 2026
NAMES = {'AUT': 'Austria', 'CHE': 'Switzerland', 'DEU': 'Germany', 'DNK': 'Denmark', 'ESP': 'Spain', 'FIN': 'Finland', 'FRA': 'France', 'ISL': 'Iceland', 'LUX': 'Luxembourg', 'NLD': 'Netherlands', 'NOR': 'Norway', 'SWE': 'Sweden'}

def laws():
    """country -> list of (first year with the tax, first year without it or None)"""
    return {r['country']: [(int(a), int(b) if b else None) for a, b in (x.split('-') for x in r['years_since_1990'].split(','))] for r in tsv('laws.tsv')}
def has(spans, y): return any(a <= y and (b is None or y < b) for a, b in spans)
def final(spans): return None if spans[0][1] is None or spans[-1][1] is None else spans[0][1]          # year of the repeal; a later short return stands in the notes
def money():
    return {(r['country'], int(r['year'])): (float(r['wealth_tax_of_individuals']) if r['wealth_tax_of_individuals'] else None, float(r['all_taxes'])) for r in tsv('oecd_money.tsv')}
def share(m, c, y):
    v = m.get((c, y)); return None if not v or v[0] is None else 100 * v[0] / v[1]

def spain(y):
    """Spain's two taxes on net wealth in percent of all taxes, without the tax on empty homes that category 4210 holds, too"""
    r = next((r for r in tsv('oecd_spain_parts.tsv') if int(r['year']) == y), None); return None if r is None else 100 * (float(r['wealth_tax']) + float(r['solidarity_tax_on_large_fortunes'] or 0)) / money()['ESP', y][1]

def tables():
    L, m, t = laws(), money(), {}
    t['1_countries.tsv'] = [['country', 'had_the_tax_in_1990', 'repealed_in', 'has_it_in_2026', 'note']] + [[r['country'], 'yes' if has(L[r['country']], 1990) else 'no', final(L[r['country']]) or '', 'yes' if has(L[r['country']], LAST) else 'no', r['note']] for r in tsv('laws.tsv')]
    t['2_count_by_year_1990_2026.tsv'] = [['year', 'countries_of_the_twelve_with_the_tax', 'names']] + [[y, sum(has(s, y) for s in L.values()), ', '.join(c for c, s in L.items() if has(s, y))] for y in range(1990, LAST + 1)]
    t['3_share_of_all_taxes_1965_2025.tsv'] = [['year'] + [NAMES[c] for c in NAMES if c != 'LUX'] + ['Spain_its_two_wealth_taxes_without_the_tax_on_empty_homes']] + [[y] + ['' if share(m, c, y) is None else f'{share(m, c, y):.2f}' for c in NAMES if c != 'LUX'] + ['' if spain(y) is None else f'{spain(y):.2f}'] for y in range(1965, 2026)]
    t['4_france_moves.tsv'] = [['years', 'tax', 'households_that_left_a_year', 'households_that_came_back_a_year'], ['2011-2016', 'wealth tax (ISF)', 950, 370], ['2018-2021', 'real estate wealth tax (IFI)', 260, 380]]
    t['5_starting_points.tsv'] = [[k for k in tsv('thresholds.tsv')[0]]] + [list(r.values()) for r in tsv('thresholds.tsv')]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    L, m = laws(), money(); saved = {r[0]: r for r in csv.reader(io.StringIO(read(f'{T}/2_count_by_year_1990_2026.tsv')), delimiter='\t')}
    n = {y: int(saved[str(y)][1]) for y in range(1990, LAST + 1)}
    ok('1990 twelve', n[1990], 12); ok('2017 four, as the OECD counts', n[2017], 4); ok('2020 and 2026 three', [n[2020], n[2026]], [3, 3])
    gone = sorted(c for c in L if has(L[c], 1990) and not has(L[c], LAST)); ok('dropped it', len(gone), 9)
    o = flat(read(f'{S}/oecd_2018_passages.txt')); f = flat(read(f'{S}/france_2023_passages.txt')); g = flat(read(f'{S}/germany_1995_passage.txt')); tf = flat(read(f'{S}/europe_2026_list.txt'))
    ok('the OECD sentence, 12 to 4', 'dropped from 12 in 1990 to 4 in 2017' in o)
    for c in gone: ok(f'repeal year of {c} in the OECD text', final(L[c]), int({'Austria': re.search(r'Austria \(in (\d+)\)', o), 'Denmark': re.search(r'Denmark \(in (\d+)\)', o), 'Germany': re.search(r'Germany \(in (\d+)\)', o), 'Netherlands': re.search(r'the Netherlands \(in (\d+)\)', o), 'Finland': re.search(r'Finland, Iceland, Luxembourg \(all three in (\d+)\)', o), 'Iceland': re.search(r'Finland, Iceland, Luxembourg \(all three in (\d+)\)', o), 'Luxembourg': re.search(r'Finland, Iceland, Luxembourg \(all three in (\d+)\)', o), 'Sweden': re.search(r'Sweden \(in (\d+)\)', o), 'France': re.search(r'with effect from 1 January (\d+)', o)}[c][1]))
    y26 = {a: b for a, b in re.findall(r'([A-Z][a-z]+) \([A-Z]{2}\) (Yes|No) ', tf)}
    ok('2026 list: the nine have none, the three have one', [y26[c] for c in gone] + [y26[c] for c in ('Norway', 'Spain', 'Switzerland')], ['No'] * 9 + ['Yes'] * 3)
    parts = tsv('oecd_spain_parts.tsv'); ok('Spain: the parts add up to the whole category in every year', [r['year'] for r in parts if abs(sum(float(r[k] or 0) for k in list(r)[1:4]) - float(r['category_4210'])) > .01 or abs(float(r['category_4210']) - m['ESP', int(r['year'])][0]) > .01], [])
    s = lambda c, y: round(spain(y) if c == 'ESP' else share(m, c, y), 1); want = {('ESP', 2025): .4, ('NOR', 2025): 1.6, ('CHE', 2025): 4.2, ('FRA', 2017): .5}
    for k, v in want.items(): ok(f'share of all taxes {k}', s(*k), v)
    ok('France: 950 left, 370 came back', 's\'est élevé en moyenne à 950, contre 370 retours en moyenne' in f); ok('France: 1.5% and 0.1%', 'facialement en 2017 à 1,5 %' in f and 'pour les 0,001 % plus fortunés était de 0,1 %' in f); ok('France: 370 households', 'parmi les 370 ménages les plus aisés' in f)
    ok('France: households subject to the tax', '351 152 tax households' in o); ok('The Dutch: worked like 1.2%', 'equivalent to a net wealth tax of 1.2% between 2001 and 2016' in o); ok('France: highest start for a single person', 'In 2017, France had the highest exemption threshold' in o and 'EUR 1 300 000' in o)
    ok('OECD: only levied on the very wealthy', 'only levied on the very wealthy' in o); ok('Germany: old values, end of 1996', '1964/74' in g and '31. Dezember 1996' in g)
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'); top = R.split('\n')[:5]
    words = {3: 'three', 4: 'four', 9: 'nine', 12: 'twelve'}; w = lambda v: words.get(v, str(v)); left = sorted(c for c in L if has(L[c], LAST))
    ok('README, title', top[0], f'# {w(len(gone)).capitalize()} of {w(n[1990])} rich countries have dropped their yearly tax on wealth')
    ok('README, first paragraph', top[2], f"In 1990 {w(n[1990])} members of the OECD taxed people's net wealth every year. By {LAST} {w(len(gone))} of them had dropped the tax. {left[0]}, {left[1]} and {left[2]} still have it.")
    said = dict(re.findall(r'(Spain|Norway|Switzerland) (\d+(?:\.\d+)?%)', top[4]))
    for k, c in (('ESP', 'Spain'), ('NOR', 'Norway'), ('CHE', 'Switzerland')): ok(f'README, second paragraph, the percentage right behind {c}', said.get(c), f'{s(k, 2025)}%')
    ok('README, second paragraph, all of it', top[4], f"In 2025 the tax brought Spain {s('ESP', 2025)}% of all its taxes, Norway {s('NOR', 2025)}% and Switzerland {s('CHE', 2025)}%.")
    for row in (f"| Spain | 2025 | {s('ESP', 2025)}% |", f"| Norway | 2025 | {s('NOR', 2025)}% |", f"| Switzerland | 2025 | {s('CHE', 2025)}% |", f"| France, last year of the tax | 2017 | {s('FRA', 2017)}% |"): ok('README, second table: ' + row, row in R.split('\n'))
    for c in L:
        row = next((l for l in R.split('\n') if l.startswith(f'| {c} |')), ''); ok(f'README row {c}', row.split('|')[2].strip() if row else 'missing', str(final(L[c]) or 'still has it'))
        ok(f'ALT {c}', (f'{c} {final(L[c])}' if final(L[c]) else c) in A)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(folder):
    bad = 0; txt = lambda n: flat(subprocess.run(['pdftotext', '-layout', f'{folder}/{n}', '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace'))
    def ok(what, good): 
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what)
    ok('money rows cut again are the same', cut_money(f'{folder}/oecd_revenue_statistics_4210.csv') == read(f'{S}/oecd_money.tsv'))
    ok('the parts of Spain\'s category cut again are the same', cut_spain(f'{folder}/oecd_revenue_statistics_4210.csv') == read(f'{S}/oecd_spain_parts.tsv'))
    web = lambda n: flat(html.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>', ' ', read(f'{folder}/{n}'), flags=re.S)))
    for ours, theirs in (('oecd_2018_passages.txt', txt('oecd_2018_net_wealth_taxes_report.pdf')), ('france_2023_passages.txt', txt('france_strategie_isf_2023.pdf')), ('germany_1995_passage.txt', web('court_servat.html')), ('europe_2026_list.txt', web('taxfoundation_eu.html'))):
        ps = [flat(l) for l in read(f'{S}/{ours}').split('\n') if l.strip() and not l.startswith('#')]
        miss = [p[:70] for p in ps if p not in theirs]; ok(f'{ours}: {len(ps)} passages stand in the original {miss}', not miss)
    G = {}                                                              # the second way: wealth tax in percent of GDP divided by all taxes in percent of GDP
    for r in csv.DictReader(open(f'{folder}/oecd_comparative_shares.csv', encoding='utf-8-sig')):
        if r['SECTOR'] == 'S13' and r['CTRY_SPECIFIC_REVENUE'] == '_T' and r['UNIT_MEASURE'] == 'PT_B1GQ' and r['STANDARD_REVENUE'] in ('T_4210', '_T') and r['OBS_VALUE']: G[r['REF_AREA'], int(r['TIME_PERIOD']), r['STANDARD_REVENUE']] = float(r['OBS_VALUE'])
    m = money(); both = [(c, y) for c, y in m if m[c, y][0] is not None and (c, y, 'T_4210') in G and (c, y, '_T') in G]
    off = [(c, y) for c, y in both if abs(share(m, c, y) - 100 * G[c, y, 'T_4210'] / G[c, y, '_T']) > .03]
    ok(f'{len(both)} shares worked out a second way from the percent-of-GDP table, apart by more than 0.03 points: {off[:5]}', len(both) > 300 and not off)
    p = next(r for r in tsv('oecd_spain_parts.tsv') if r['year'] == '2025'); a, b = round(spain(2025), 1), round(100 * G['ESP', 2025, 'T_4210'] / G['ESP', 2025, '_T'] * (1 - float(p['empty_homes_and_others']) / float(p['category_4210'])), 1); ok(f'Spain 2025, its two wealth taxes: {a}% one way, {b}% the other', a == b)
    for c, y in (('NOR', 2025), ('CHE', 2025), ('FRA', 2017)): a, b = round(share(m, c, y), 1), round(100 * G[c, y, 'T_4210'] / G[c, y, '_T'], 1); ok(f'{c} {y}: {a}% one way, {b}% the other', a == b)
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

def cut_money(path):
    d = {}
    for r in csv.DictReader(open(path, encoding='utf-8-sig')):
        if r['SECTOR'] == 'S13' and r['CTRY_SPECIFIC_REVENUE'] == '_T' and r['REF_AREA'] in NAMES and r['STANDARD_REVENUE'] in ('T_4210', '_T') and r['OBS_VALUE']: d.setdefault((r['REF_AREA'], int(r['TIME_PERIOD']), r['UNIT_MEASURE']), {})[r['STANDARD_REVENUE']] = r['OBS_VALUE']
    return 'country\tyear\tcurrency_millions\twealth_tax_of_individuals\tall_taxes\n' + ''.join(f'{c}\t{y}\t{u}\t{v.get("T_4210", "")}\t{v["_T"]}\n' for (c, y, u), v in sorted(d.items()) if '_T' in v)

def cut_spain(path):
    d = {}; K = ('L_3281', 'L_6132', 'L_3282', '_T')
    for r in csv.DictReader(open(path, encoding='utf-8-sig')):
        if r['SECTOR'] == 'S13' and r['REF_AREA'] == 'ESP' and r['STANDARD_REVENUE'] == 'T_4210' and r['CTRY_SPECIFIC_REVENUE'] in K and r['OBS_VALUE']: d.setdefault(int(r['TIME_PERIOD']), {})[r['CTRY_SPECIFIC_REVENUE']] = r['OBS_VALUE']
    return 'year\twealth_tax\tsolidarity_tax_on_large_fortunes\tempty_homes_and_others\tcategory_4210\n' + ''.join(f'{y}\t' + '\t'.join(v.get(k, '') for k in K) + '\n' for y, v in sorted(d.items()) if 'L_3281' in v)

if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    print('wrote', ', '.join(sorted(os.listdir(T))))
