#!/usr/bin/env python3
"""Murders and clearances in the United States, 1965 to 2025.
  python3 build/count.py --check            tests the tables, numbers in README.md, LIMITS.md, ALT.txt and ALT__v2.txt against each other; exit 1 on any fault
  python3 build/count.py --papers FOLDER    makes the tables again from the saved sources (needs pdftotext); add --check to compare instead of writing"""
import csv, io, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
num = lambda s: float(str(s).replace(',', ''))
def tsv(rows): return ''.join('\t'.join(map(str, r)) + '\n' for r in rows)
def load(n): return list(csv.DictReader(open(f'{T}/{n}', encoding='utf-8'), delimiter='\t'))
def pdf(p): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True, check=True).stdout

# read by eye from scanned pages (they have no text): 1965 Abstract table 202, 1970 Abstract table 222; offenses known, offenses cleared, cities that reported
SCANS = {1963: (2340, 2140, 91.5, 'Statistical Abstract 1965, table 202, 1,679 cities'), 1968: (4073, 3496, 85.8, 'Statistical Abstract 1970, table 222, 2,530 cities')}

def five_year_steps(rows):
    """rows of table 1 -> table 7: twelve steps of five years that have numbers, and the whole"""
    v = [(int(y), int(m), int(g), int(c)) for y, m, _, g, c in rows if m != '']; out = [('years', 'years_counted', 'estimated_murders', 'murders_minus_estimated_clearances', 'estimated_clearances')]
    for b in [v[i:i + 5] for i in range(0, len(v), 5)] + [v]:
        a, z = b[0][0], b[-1][0]; out.append((f'{a} to {z}' + (', without 2021' if a < 2021 < z else ''), len(b), *(sum(x[k] for x in b) for k in (1, 2, 3))))
    return out

def from_papers(P):
    out = {}
    m = {int(r['Year']): (int(num(r['Estimated Homicides'])), num(r['Homicide Clearance Percentage']), int(num(r['Estimated Unsolved Homicides'])))
         for r in csv.DictReader(open(f'{P}/mad_tableau_clearance.csv', encoding='utf-8'))}
    rows = [('year', 'estimated_murders', 'annual_clearance_rate', 'murders_minus_estimated_clearances', 'estimated_clearances')]
    for y in range(1965, 2026):
        rows.append((y, m[y][0], f'{m[y][1]:g}', m[y][2], m[y][0] - m[y][2]) if y in m else (y, '', '', '', ''))
    out['1_murders_and_clearances_1965_2025.tsv'] = tsv(rows); out['7_five_years_a_bar.tsv'] = tsv(five_year_steps(rows[1:]))
    h = pdf(f'{P}/bjs_htius.pdf'); cnt, rate = {}, {}
    for y, n in re.findall(r'^\s*((?:19|20)\d\d)\s+\d+\.\d\s+([\d,]{5,7})\s*$', h, re.M): cnt.setdefault(int(y), int(num(n)))
    part = h[h.index('Homicides\n  Cleared by'):]; part = part[:part.index('Source: FBI')]
    for y, p in re.findall(r'^((?:19|20)\d\d)\s+(\d+)%', part, re.M): rate[int(y)] = float(p)
    a, b = pdf(f'{P}/bjs_hvus23.pdf'), pdf(f'{P}/bjs_hvus25.pdf'); jr, jn, je = {}, {}, {}
    for t in (a, b):                                                     # the newer edition replaces the older one
        s = t[t.rindex('for figure 3: Percent of homicide offenses'):]
        for y, p, e in re.findall(r'^(20\d\d)\s+(\d\d\.\d)%?\s+(\S+)', s[:s.index('Note:')], re.M): jr[int(y)] = float(p); je[int(y)] = e
        s = t[t.rindex('for figure 1: Number and rate'):]
        for y, n in re.findall(r'^(20\d\d)\s+([\d,]+)\s', s[:s.index('Note:')], re.M): jn[int(y)] = int(num(n))
    rows = [('year', 'murders', 'murders_from', 'clearance_rate', 'rate_from', 'murders_minus_clearances')]
    for y in range(1965, 2026):
        n, nf = (jn[y], 'BJS 2025 or 2023 edition') if y in jn else (cnt[y], 'BJS trends') if y in cnt else (m[y][0], 'table 1')
        p, pf = (jr[y], 'BJS 2025 or 2023 edition') if y in jr else (rate[y], 'BJS trends') if y in rate else (m[y][1], 'table 1')
        rows.append((y, n, nf, f'{p:g}', pf, round(n * (1 - p / 100))))
    out['2_second_count_with_justice_department_numbers.tsv'] = tsv(rows)
    c = ' '.join(pdf(f'{P}/cook_mancik_2024.pdf').split())
    five = [float(x) for x in re.search(r'FBI clearance rate\s+([\d. ]+?)\s+Prison', c).group(1).split()[:4]]
    rows = [('year', 'clearance_rate_table_1', 'clearance_rate_elsewhere', 'where')]
    for y, (k, q, p, w) in SCANS.items(): assert round(100 * q / k, 1) == p; rows.append((y, f'{m[y][1]:g}' if y in m else '', p, w))
    for y, p in zip((1970, 1991, 2000, 2010), five): rows.append((y, f'{m[y][1]:g}', p, 'Cook and Mancik 2024, table 5'))
    out['3_other_prints_of_the_rate.tsv'] = tsv(rows)
    rows = [('year', 'fbi_yearly_table', 'justice_department_same_years_murders', 'root_mean_square_error')]
    for y in range(2021, 2026): rows.append((y, f'{m[y][1]:g}' if y in m else '', jr[y], je[y].strip('%~')))
    out['4_two_official_rates_2021_2025.tsv'] = tsv(rows)
    g = lambda r, n: [float(x) for x in re.search(r + r'\s+((?:[−-]?\+?[\d.]+%?\s+){' + str(n) + '})', c).group(1).replace('−', '-').replace('%', '').replace('+', '').split()]
    a19 = g(r'Admit/Hom \(19 states\)', 4); al = g(r'Admit/Hom \(all\)', 4); bg = g('Black/gun', 2); wn = g('White/non-gun', 2)
    assert 'The number of homicides per 100 officers decreased from 6.0 to 2.4' in c, 'officers'
    rows = [('what', 'from', 'to', 'value_from', 'value_to')] + [('homicides per 100 sworn officers', 1970, 2000, 6.0, 2.4),
        ('prison admissions for murder or manslaughter, excluding negligent manslaughter after 1970, per 100 homicides of the year before, 19 states', 1970, 2000, a19[0], a19[2]), ('the same, 19 states', 1970, 2010, a19[0], a19[3]),
        ('the same, all states that reported', 1970, 2000, al[0], al[2]), ('the same, all states that reported', 1970, 2010, al[0], al[3]),
        ('change in the share of cases with a suspect of known age (the stand-in for clearance), Black victims, gun, points', 1977, 1994, '', bg[0]), ('change in the share of cases with a suspect of known age (the stand-in for clearance), white victims, no gun, points', 1977, 1994, '', wn[0])]
    out['5_what_the_study_found.tsv'] = tsv(rows)
    t6 = b[b.index('Percent of homicide victimizations, by clearance type and victim demographic characteristics, 2025\n'):]
    rows = [('victims', 'cleared_through_arrest', 'exceptional_clearance', 'not_cleared')]
    for lab, name in (('U.S. total', 'all'), (r'Male\*', 'men and boys'), ('Female', 'women and girls'), (r'White\*b', 'white'), ('Blackb', 'Black'), ('Hispanic', 'Hispanic'), ('11 or younger', '11 or younger'), (r'18 to 24\*', '18 to 24'), ('65 or older', '65 or older')):
        rows.append((name, *re.search(r'^\s*' + lab + r'\s+([\d.]+)%?(?: †)?\s+([\d.]+)%?(?: †)?\s+([\d.]+)', t6, re.M).groups()))
    out['6_cleared_by_victim_2025.tsv'] = tsv(rows); return out

def numbers(t): return re.findall(r'\d+(?:[.,]\d+)*%?', t)

def check():
    bad = 0
    def ok(what, good):
        nonlocal bad; bad += not good; print('ok  ' if good else 'BAD ', what)
    GAP, RATE, CLR = 'murders_minus_estimated_clearances', 'annual_clearance_rate', 'estimated_clearances'
    r = load('1_murders_and_clearances_1965_2025.tsv'); v = {int(x['year']): (int(x['estimated_murders']), num(x[RATE]), int(x[GAP]), int(x[CLR])) for x in r if x['estimated_murders']}
    ok('61 years, 1965 to 2025, only 2021 empty', [int(x['year']) for x in r] == list(range(1965, 2026)) and sorted(set(range(1965, 2026)) - set(v)) == [2021])
    ok('each year: murders times the share without a clearance gives murders minus clearances', all(abs(m * (1 - p / 100) - g) <= 1 for m, p, g, c in v.values()))
    ok('each year: clearances and the difference add up to the murders', all(c + g == m for m, p, g, c in v.values()))
    M, N, C = (sum(x[k] for x in v.values()) for k in (0, 2, 3))
    low = sum(m * (1 - (p + (.5 if y <= 2003 else .05)) / 100) for y, (m, p, g, c) in v.items())
    ok(f'sums: {N:,} = {M:,} murders minus {C:,} clearances', (N, M, C) == (334729, 1082192, 747463)); ok(f'every rate raised by half its printed rounding unit: {low:,.0f}', round(low) == 330874)
    s = load('2_second_count_with_justice_department_numbers.tsv'); G = 'murders_minus_clearances'; j = {int(x['year']): (int(x['murders']), num(x['clearance_rate']), int(x[G])) for x in s}
    S, SM = sum(x[2] for x in j.values()), sum(x[0] for x in j.values()); S0 = S - j[2021][2]; late = sum(x[2] for y, x in v.items() if y <= 2020) + sum(x[2] for y, x in j.items() if y >= 2021)
    ok('mixed series: each year adds up', all(abs(m * (1 - p / 100) - g) <= 1 for m, p, g in j.values()))
    ok(f'mixed series {S:,} of {SM:,}, without 2021 {S0:,}; Justice Department numbers from 2021 on only {late:,}', (S, SM, S0, late) == (350199, 1111650, 339176, 350159))
    ok('mixed series: rates equal table 1 to 2020 (to 2005 as whole numbers)', all(abs(num(x['clearance_rate']) - (round(v[int(x['year'])][1]) if int(x['year']) <= 2005 and x['rate_from'] == 'BJS trends' else v[int(x['year'])][1])) < .01 for x in s if int(x['year']) <= 2020))
    ok('other prints within one point', all(abs(num(x['clearance_rate_table_1']) - num(x['clearance_rate_elsewhere'])) <= 1 for x in load('3_other_prints_of_the_rate.tsv') if x['clearance_rate_table_1']))
    ok('lowest rate and largest difference: 2022', min(v, key=lambda y: v[y][1]) == 2022 == max(v, key=lambda y: v[y][2]))
    two = {int(x['year']): x for x in load('4_two_official_rates_2021_2025.tsv')}; same = 'justice_department_same_years_murders'
    ok('two official rates equal tables 1 and 2', all((not x['fbi_yearly_table'] and y == 2021 or num(x['fbi_yearly_table']) == v[y][1]) and num(x[same]) == j[y][1] for y, x in two.items()) and list(two) == list(range(2021, 2026)))
    st = [tuple(x.values()) for x in load('5_what_the_study_found.tsv')]
    ok('study', [x[3:] for x in st] == [('6.0', '2.4'), ('34.8', '63.3'), ('34.8', '61.2'), ('35.8', '67.1'), ('35.8', '60.4'), ('', '-29.1'), ('', '6.3')])
    six = {x['victims']: [num(x[k]) for k in ('cleared_through_arrest', 'exceptional_clearance', 'not_cleared')] for x in load('6_cleared_by_victim_2025.tsv')}
    ok('2025 by victim: each row adds up to 100, all victims as in table 4', all(abs(sum(x) - 100) < .25 for x in six.values()) and abs(sum(six['all'][:2]) - j[2025][1]) < .01)
    R, A, L = (open(f'{ROOT}/{n}', encoding='utf-8').read() for n in ('README.md', 'ALT.txt', 'LIMITS.md'))
    s7 = load('7_five_years_a_bar.tsv'); B, whole = s7[:-1], s7[-1]
    ok('five years a bar: as added up from table 1', tsv([list(s7[0])] + [x.values() for x in s7]) == tsv(five_year_steps([x.values() for x in r])))
    ok(f'five years a bar: twelve bars of five years, together {sum(int(x[GAP]) for x in B):,}', len(B) == 12 and all(x['years_counted'] == '5' for x in B) and sum(int(x[GAP]) for x in B) == int(whole[GAP]) == N)
    p = lambda y: f'{v[y][1]:.0f}%'; T, share, rough = f'{round(N, -3):,}', f'{100 * N / M:.0f}', f'{round(j[2021][2], -3):,}'
    def same_numbers(what, text, want):
        got = numbers(text); ok(f'{what}: every number, in order' + ('' if got == want else f'; there {got}, from the tables {want}'), got == want)
    same_numbers('README first lines', R[:R.index('![')], [T, '1965', '1965', '2025', '2021', f'{M:,}', f'{C:,}', f'{N:,}', share, '100', p(1965), '1965', p(2022), '2022', p(2025), '2025'])
    a = R.index('## How the sum is made'); same_numbers('README, How the sum is made', R[a:R.index('\n## ', a + 5)], ['1965', '2025', '2021', '2021', '2021', '2021', rough, '2021', f'{S:,}', f'{SM:,}'])
    rows = re.findall(r'^\| (\d{4}) \| ([\d,]+) \| ([\d.]+)% \| ([\d,]+) \| ([\d,]+) \|$', R, re.M)
    ok('README, table under the card: eight years as in table 1', len(rows) == 8 and all((int(num(m)), num(q), int(num(g)), int(num(c))) == v[int(y)] for y, m, q, c, g in rows))
    same_numbers('ALT', A, [T, '1965', '1965', '2025', f'{v[1965][2]:,}', '1965', p(1965), f'{v[2022][2]:,}', '2022', p(2022), f'{v[2025][2]:,}', '2025', p(2025), f'{v[2025][3]:,}', '2021', '2021', share, '100'])
    d = num(two[2025]['fbi_yearly_table']) - num(two[2025][same]); K = j[2021][0]; took = d / 100 * K
    a = L.index('- **Clearances made in 2021 for older murders.**'); same_numbers('LIMITS, clearances made in 2021', L[a:L.index('\n', a)], ['2021', '2025', f'{d:.1f}', f'{d:.1f}', '2021', f'{K:,}', f'{round(took, -2):,.0f}', f'{round(N - took, -2):,.0f}', '330,000', f'{N - 330000:,}', f'{100 * (N - 330000) / (.513 * K):.0f}', '100', '2021', '51.3%', '2021', f'{round(N - .513 * K, -2):,.0f}'])
    n7 = lambda x: f'{int(x[GAP]):,}'; sh = lambda x: f"{100 * int(x[GAP]) / int(x['estimated_murders']):.0f}"; top = max(B, key=lambda x: int(x[GAP])); Z = B[-1]
    a = R.index('## The same count, five years a bar'); t = R[a:R.index('\n## ', a + 5)]; t = t[t.index('](CARD__v2.png)') + 15:t.index('Draw this card')].replace('ALT__v2.txt', '').replace('tables/7_', '')
    same_numbers('README, five years a bar', t, [n7(B[0]), '1965', '1969', n7(top), '1990', '1994', n7(Z), '2020', '2025', '2021', f'{N:,}', f'{v[2022][2]:,}', '2022', f'{v[2025][2]:,}', '2025'])
    same_numbers('ALT__v2', open(f'{ROOT}/ALT__v2.txt', encoding='utf-8').read(), [T, '1965'] + [q for x in B for q in numbers(x['years']) + [n7(x)]] + [f'{N:,}', '2021', '2026'])
    a = L.index('- **Five years a bar.**'); same_numbers('LIMITS, five years a bar', L[a:L.index('\n', a)], ['2020', '2025', '2021', f'{v[2022][2]:,}', '2022', f'{v[2025][2]:,}', '2025', f'{v[2022][1]}%', f'{v[2025][1]}%', sh(B[0]), '100', '1965', '1969', sh(top), '1990', '1994', sh(Z)])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    a = sys.argv[1:]; bad = 0
    if '--papers' in a:
        for n, x in from_papers(a[a.index('--papers') + 1]).items():
            if '--check' in a:
                same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('ok  ' if same else 'BAD ', n, 'as made from the sources')
            else: open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print('wrote', n)
    if '--check' in a: bad += check()
    if not a: sys.exit(__doc__)
    sys.exit(1 if bad else 0)
