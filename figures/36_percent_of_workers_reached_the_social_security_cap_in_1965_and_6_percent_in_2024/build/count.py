#!/usr/bin/env python3
"""Workers reaching the Social Security cap: the count behind the card.
  python3 build/count.py --check            tests the tables against each other and MANIFEST.sha256, and the numbers of README.md and ALT.txt against the tables
  python3 build/count.py --papers FOLDER    makes the tables from the saved official papers (names in sources.tsv)
  python3 build/count.py --papers FOLDER --check    makes them again and compares, writes nothing
Reads and writes only this folder. Python 3, nothing else."""
import csv, hashlib, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
rows = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
YEARS = [1937, 1940, 1945] + list(range(1950, 2025))      # the printed table's years
RATE = 0.124                                              # employer and employee, 6.2 percent each
B1, B2 = 1340, 8077                                       # steps of the pension formula for 2027, Federal Register

def pension(year_pay):                                    # monthly base benefit in dollars, 35 years averaging that pay after wage indexing, no cap, before later cost-of-living raises
    a = int(year_pay) // 12                               # average monthly pay, down to the dollar; the benefit goes down to the next 10 cents
    return (90 * min(a, B1) + 32 * max(0, min(a, B2) - B1) + 15 * max(0, a - B2)) // 10 / 10

def from_papers(P):
    t, b1, b4 = read(f'{P}/ssa_supplement_2025_4b.txt'), {}, {}
    n = lambda x: None if x == '--' else int(x.replace(',', ''))
    one, four = t[t.index('Table 4.B1'):t.index('Table 4.B2')], t[t.index('Table 4.B4'):t.index('Table 4.B5')]
    for m in re.finditer(r'^((?:19|20)\d\d)(?: [a-g])?((?: +(?:[\d,.]+|--)){8}) *$', one.replace('\n     e\n', '\n'), re.M): b1[int(m[1])] = m[2].split()
    for m in re.finditer(r'^((?:19|20)\d\d)(?: b)? +([\d.]+) +([\d.]+) +([\d.]+) .* ([\d,]+) *$', four, re.M): b4[int(m[1])] = [*m.groups()[1:4], n(m[5])]
    assert sorted(b1) == YEARS and sorted(b4) == YEARS[:-1], (sorted(b1), sorted(b4))
    ff = ' '.join(re.sub(r'<[^>]+>', ' ', read(f'{P}/ssa_fast_facts_2025.html')).split()).replace('&nbsp;', ' ')
    assert '2024 82.6 6.3 SOURCE: SSA, Office of the Chief Actuary' in ff and '1965 71.3 36.1' in ff and 'a peak of 36% in 1965' in ff
    crs = ' '.join(read(f'{P}/crs_IF12360_20261223.txt').split())
    for s in ('aggregate earnings in 1982 to 83% in 2024', '$50,256', 'achieve a base under which 90% of all covered payroll'): assert s in crs, s
    fr = ' '.join(html.unescape(re.sub(r'<[^>]+>', '', read(f'{P}/fr_2026-10-26.xml'))).split())
    for s in ('90 percent of the first $1,340', '32 percent of their AIME between $1,340 and $8,077', '15 percent of their AIME above $8,077', 'base is $192,300 for 2027'): assert s in fr, s
    pv = ' '.join(re.sub(r'<[^>]+>', ' ', read(f'{P}/policyviz.html')).split())
    for s in ('58% of the 75-year shortfall', '73%, 57%, and 45% of the shortfall'): assert s in pv, s
    pf = ' '.join(re.sub(r'<[^>]+>', ' ', read(f'{P}/pgpf_options_to_raise_revenues.html')).split())
    assert 'while providing benefit credit for those earnings would raise an additional $3.4 trillion over 10 years (2026 to 2035)' in pf
    cap24 = next(int(r['annual_maximum_taxable_earnings_dollars']) for r in rows(f'{P}/ssa_supplement_2024_table_2A8_rows.tsv') if r['year_'] == '2024')
    out = [['year', 'cap_dollars', 'workers_thousands', 'workers_at_or_over_the_cap_thousands', 'percent_of_workers', 'pay_millions', 'taxed_pay_millions', 'percent_of_pay_over_the_cap', 'source_of_the_share_of_workers']]
    sex = [['year', 'percent_of_workers_below_the_cap', 'percent_of_men_below', 'percent_of_women_below', 'percent_of_men_at_or_over', 'percent_of_women_at_or_over']]
    for y in YEARS:
        w, m, _, pay, tax, share = b1[y][:6]; w, m, pay, tax = n(w), n(m), n(pay), n(tax)
        assert abs(100 * tax / pay - float(share)) < .06, y
        if m: part, src, c = f'{100 * m / w:.1f}', 'table 4.B1', b4[y][3]; assert abs(100 - 100 * m / w - float(b4[y][0])) < .11, y
        else: assert y == 2024; part, src, c = '6.3', 'Fast Facts 2025', cap24
        out.append([y, c, w, m or '', part, pay, tax, f'{100 - 100 * tax / pay:.1f}', src])
        if y in b4: sex.append([y, *b4[y][:3], *(f'{100 - float(x):.1f}' for x in b4[y][1:3])])
    small = [['what', 'number', 'unit', 'source'],
        ['share of the 75-year gap closed by taxing all pay, pensions stay capped', 58, 'percent', 'PolicyViz from SSA, 2026 Trustees Report'],
        ['share of the 75-year gap closed by taxing all pay, extra pay counts under the current formula', 45, 'percent', 'PolicyViz from SSA, 2026 Trustees Report'],
        ['added revenue from taxing all pay, 2026 to 2035, extra pay counts toward pensions', 3400, 'billion dollars', 'Peter G. Peterson Foundation page'],
        ['the cap in 2024', cap24, 'dollars', 'SSA'],
        ['monthly pension, at the cap from 22 through 66, claiming at 67 in 2027', 4188, 'dollars', 'CRS, Dec. 23, 2026'],
        ['the cap in 2027', 192300, 'dollars', 'Federal Register, Oct. 26, 2026'],
        ['monthly base benefit by the 2027 formula, 35 years averaging $1 million a year after wage adjustment, no cap', round(pension(1e6)), 'dollars', 'our sum'],
        ['monthly base benefit by the 2027 formula, 35 years averaging $10 million a year after wage adjustment, no cap', round(pension(1e7)), 'dollars', 'our sum'],
        ['pay over the cap in 2024', out[-1][5] - out[-1][6], 'million dollars', 'SSA table 4.B1, preliminary'],
        ['12.4 percent of it', round(RATE * (out[-1][5] - out[-1][6])), 'million dollars', 'our sum']]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_workers_reaching_the_cap_and_pay_over_it_1937_2024.tsv', out), ('2_men_and_women_1937_2023.tsv', sex), ('3_other_numbers.tsv', small))}

def check():
    bad = 0
    def ok(what, good):
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what)
    man = {l[66:]: l[:64] for l in read(f'{ROOT}/MANIFEST.sha256').split('\n') if l}
    for n in sorted(os.listdir(T)): ok(f'same bytes as in MANIFEST: {n}', man.get('tables/' + n) == hashlib.sha256(open(f'{T}/{n}', 'rb').read()).hexdigest())
    t = {int(r['year']): r for r in rows(f'{T}/1_workers_reaching_the_cap_and_pay_over_it_1937_2024.tsv')}; s = {int(r['year']): r for r in rows(f'{T}/2_men_and_women_1937_2023.tsv')}; o = {r['what']: int(r['number']) for r in rows(f'{T}/3_other_numbers.tsv')}
    ok('78 years', sorted(t) == YEARS)
    ok('shares follow from the counts', all((not r['workers_at_or_over_the_cap_thousands'] or f"{100 * int(r['workers_at_or_over_the_cap_thousands']) / int(r['workers_thousands']):.1f}" == r['percent_of_workers']) and f"{100 - 100 * int(r['taxed_pay_millions']) / int(r['pay_millions']):.1f}" == r['percent_of_pay_over_the_cap'] for r in t.values()))
    ok('the second federal table agrees within 0.15 points', all(abs(100 - float(r['percent_of_workers_below_the_cap']) - float(t[y]['percent_of_workers'])) < .15 for y, r in s.items()))
    w, p = {y: 100 * int(r['workers_at_or_over_the_cap_thousands']) / int(r['workers_thousands']) if r['workers_at_or_over_the_cap_thousands'] else float(r['percent_of_workers']) for y, r in t.items()}, {y: 100 - 100 * int(r['taxed_pay_millions']) / int(r['pay_millions']) for y, r in t.items()}
    ok('1965 is the top of both lines', max(w, key=w.get) == max(p, key=p.get) == 1965)
    ok('workers above pay in every year 1945 to 1974, pay above workers in 1937, 1940 and every year since 1975', [y for y in YEARS if w[y] > p[y]] == [1945, *range(1950, 1975)])
    ok('lines less than 1 point apart 1974 to 1978 (side by side 1974 to 1978), pay above by more than 2 since 1979', all(abs(p[y] - w[y]) < 1 for y in range(1974, 1979)) and all(p[y] - w[y] > 2 for y in range(1979, 2025)))
    ok('base benefit without a cap', [round(pension(1e6)), round(pension(1e7))] == [o['monthly base benefit by the 2027 formula, 35 years averaging $1 million a year after wage adjustment, no cap'], o['monthly base benefit by the 2027 formula, 35 years averaging $10 million a year after wage adjustment, no cap']])
    over = int(t[2024]['pay_millions']) - int(t[2024]['taxed_pay_millions']); ok('pay over the cap in 2024', [over, round(RATE * over)] == [o['pay over the cap in 2024'], o['12.4 percent of it']])
    R = read(f'{ROOT}/README.md'); f = lambda x: f'{x:.0f}%'
    want = [f'In 1965, {f(w[1965])} of the workers in Social Security reached its cap. In 2024, {f(w[2024])} did.',
        f"When the tax began in 1937, {f(w[1937])} did.",
        f"The pay over the cap was {f(p[1965])} of all pay in covered jobs in 1965, {f(p[1983])} in 1983 and {f(p[2024])} in 2024."]
    want += [f"| {y} | ${int(t[y]['cap_dollars']):,} | {w[y]:.1f}% | {p[y]:.1f}% |" for y in (1937, 1950, 1965, 1975, 1983, 2000, 2024)]
    want += [f"{100 - float(s[1965]['percent_of_men_below']):.0f}% of the men", f"${o['monthly base benefit by the 2027 formula, 35 years averaging $10 million a year after wage adjustment, no cap']:,}", f"${o['monthly pension, at the cap from 22 through 66, claiming at 67 in 2027']:,}", f"{o['share of the 75-year gap closed by taxing all pay, pensions stay capped']}%", f"{o['share of the 75-year gap closed by taxing all pay, extra pay counts under the current formula']}%"]
    head, against = R.split('## Sources')[0], R.split('## What speaks against a big reading')[1]
    want += [f"{100 - float(s[1965]['percent_of_women_below']):.0f}% of the women", f"${o['added revenue from taxing all pay, 2026 to 2035, extra pay counts toward pensions'] / 1000:.1f} trillion for 2026 to 2035", f"${over / 1e6:.2f} trillion, and 12.4% of it is ${RATE * over / 1e3:.0f} billion",
        f"${o['the cap in 2027']:,} in 2027", f"each pay {100 * RATE / 2:.1f}% of pay", f"90% of the first ${B1:,} of average monthly pay, 32% of the pay from there to ${B2:,}, 15% of all pay above", f"${o['monthly base benefit by the 2027 formula, 35 years averaging $1 million a year after wage adjustment, no cap']:,}"]
    for x in want: ok('README: ' + x, x in head)
    title = f'Workers reaching the Social Security cap: {f(w[1965])} in 1965, {f(w[2024])} in 2024'; L = R.split('\n')
    ok('README opens with the title and these lines', L[0] == '# ' + title and L[2] == want[0] + ' ' + want[1] and L[4] == want[2] + ' The two lines ran side by side from 1974 to 1978. Since 1979, pay above the cap has been the larger share.')
    q = lambda v, y: f'{v[y]:.0f} percent'
    ok('README: the words of the picture', f'Workers reaching the cap: {q(w, 1937)}, {q(w, 1965)} in 1965, {q(w, 2024)} in 2024. Pay over the cap: {q(p, 1937)}, {q(p, 1965)} in 1965, {q(p, 2024)} in 2024' in head)
    late = [w[y] for y in YEARS if y >= 1983]
    for x in (f'{100 - p[2024]:.0f}% against {100 - p[1965]:.0f}%', f'The {f(w[1937])} of 1937 is lower than the {f(w[2024])} of 2024', f'between {min(late):.1f}% and {max(late):.1f}%', f"${int(t[1965]['cap_dollars']):,} to ${int(t[1966]['cap_dollars']):,} the year after, and the share of workers reaching it fell to {f(w[1966])}", f'{p[2000]:.1f}% of all pay in 2000 and {p[2024]:.1f}% in 2024'): ok('README, against: ' + x, x in against)
    A = read(f'{ROOT}/ALT.txt')
    for x in (f'titled "{title}"', f'{f(w[1937])} in 1937, {f(w[1965])} in 1965, {f(w[2024])} in 2024.', f'{f(p[1937])} in 1937, {f(p[1965])} in 1965, {f(p[1983])} in 1983, {f(p[2024])} in 2024.'): ok('ALT: ' + x, x in A)
    return bad

if __name__ == '__main__':
    a, bad = sys.argv[1:], 0
    if '--papers' in a:
        for n, x in from_papers(a[a.index('--papers') + 1]).items():
            if '--check' in a: g = read(f'{T}/{n}') == x; bad += not g; print('OK  ' if g else 'BAD ', 'made again from the papers:', n)
            else: open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print('wrote', n)
    if '--check' in a: bad += check(); print('CHECK OK' if not bad else f'{bad} BAD')
    if not a: sys.exit(__doc__)
    sys.exit(1 if bad else 0)
