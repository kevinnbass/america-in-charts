#!/usr/bin/env python3
"""Who is killed at work in America, by sex, 1992 to 2024: makes and checks the tables.
  python3 build/count.py --check                  tests every number on this page against the tables
  python3 build/count.py --check --papers FOLDER  makes the tables again from the saved sources first and compares them
  python3 build/count.py --write --papers FOLDER  writes the tables from the saved sources"""
import csv, html, io, json, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
N = lambda s: int(s.replace(',', ''))
T1, T2, T3 = '1_killed_at_work_1992_2024.tsv', '2_people_at_work_1992_2024.tsv', '3_hours_and_jobs_2024.tsv'
T4 = '4_every_fourth_year_2024_to_2004.tsv'      # the second card, cut out of T1

def make(folder):
    raw = lambda n: read(os.path.join(folder, n))
    def page(n):
        t = re.sub(r'(?s)<(script|style).*?</\1>', ' ', raw(n)); return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', t)).split())
    def one(pat, text):
        m = re.search(pat, text); assert m, 'not in the source: ' + pat; return m
    # yearly totals, printed
    total = {}
    for y, n in re.findall(r'^\s+(19\d\d|20\d\d)\d?\s+(\d,\d{3})5?\s+[\d,]+\s+\d\.\d', raw('aflcio_pages_yearly_totals.txt'), re.M):
        if 1992 <= int(y) <= 2024: total.setdefault(int(y), N(n))
    total[1992] = N(one(r'19922\s+(6,217)', raw('aflcio_pages_yearly_totals.txt'))[1])
    out = {}
    def put(y, men, women, how, src): out[y] = [y, total[y], men, women, how, src]
    # 1993 to 2000: women's share, printed with one decimal
    ny = one(r'NYS US NYS_EXC_96 (.*?) 2000 US data', page('ny_state_cfoi_1992_2000.html'))[1].split()
    for i in range(0, len(ny), 4):
        y, s = int(ny[i]), float(ny[i + 2]); w = round(total[y] * s / 100); put(y, total[y] - w, w, f'from the printed share, {s}% women', 'ny')
    # exact years
    wy, b = page('wyoming_1997_2002.html'), ' '.join(raw('bls_btn_2014_cornell.txt').split())
    m = N(one(r'a total of 6,217 fatalities occurred\. Of those, (5,774) were men', wy)[1]); put(1992, m, total[1992] - m, 'printed', 'wyoming')
    w = N(one(r'Women accounted for (477) \(7\.6%\)', wy)[1]); put(1997, total[1997] - w, w, 'printed', 'wyoming')
    m = N(one(r'92\.0 percent \((5,092)\)', wy)[1]); put(2002, m, total[2002] - m, 'printed', 'wyoming')
    m = N(one(r'a high in 1994 with (6,104) fatal', b)[1]); put(1994, m, total[1994] - m, 'printed', 'bls20')
    w = N(one(r'to a high of (539) \(9 percent\) in 1995', b)[1]); put(1995, total[1995] - w, w, 'printed', 'bls20')
    d = {}
    for l in raw('lake_cfoi_men_women_2003_2018.tsv').split('\n'):
        if l: y, c, n = l.split('\t'); d[int(y), c] = int(n)
    for y in range(2003, 2019):
        assert d[y, 'Total1'] == total[y], ('two sources differ', y); put(y, d[y, 'Men'], d[y, 'Women'], 'printed', 'bls0318')
    # 2001: what is left of the bureau's own total for 1992 to 2011
    all20 = N(one(r'incurred by men \((106,194) fatalities\)', b)[1]); m = all20 - sum(v[2] for y, v in out.items() if y <= 2011); put(2001, m, total[2001] - m, "what is left of the bureau's total of 106,194 men, 1992 to 2011", 'bls20')
    s = float(one(r'in 2019, women were (8\.2) percent', page('wia_2020.html'))[1]); w = round(total[2019] * s / 100); put(2019, total[2019] - w, w, f'from the printed share, {s}% women', 'wia20')
    m = N(one(r'to (4,377) in 2020', page('wia_2020.html'))[1]); put(2020, m, total[2020] - m, 'printed', 'wia20')
    w22 = N(one(r'(445) women died from work-related injuries in 2022\. This was down by three compared to 2021', page('wia_2022.html'))[1])
    put(2021, total[2021] - w22 - 3, w22 + 3, 'printed (three more women than in 2022)', 'wia22'); put(2022, total[2022] - w22, w22, 'printed', 'wia22')
    w = N(one(r'Women accounted for 8\.5% \((447)\)', page('insurancejournal_2023.html'))[1]); put(2023, total[2023] - w, w, 'printed', 'ij23')
    a = one(r'In 2024, (413) women died on the job, compared with (4,657) men', raw('aflcio_page_64_women_and_men_2024.txt')); put(2024, N(a[2]), N(a[1]), 'printed', 'aflcio')
    rows = [['year', 'killed', 'men', 'women', 'men_percent', 'women_percent', 'how', 'source']] + [[y, t, m, w, f'{100*m/t:.2f}', f'{100*w/t:.2f}', h, s] for y, t, m, w, h, s in (out[y] for y in sorted(out))]
    e = [['year', 'men_20_and_older_thousands', 'women_20_and_older_thousands', 'men_percent']]
    for y, m, w in re.findall(r'^(\d{4}) \D+ [\d,]+ ([\d,]+) ([\d,]+) [\d,]+ ', raw('economic_report_2026_page_402.txt'), re.M):
        if 1992 <= int(y) <= 2024: e.append([y, N(m), N(w), f'{100*N(m)/(N(m)+N(w)):.2f}'])
    def acs(t):
        a = raw(f'acsdt1y2024-{t}.dat').split('\n'); u = next(x for x in a if x.startswith('0100000US')); return dict(zip(a[0].split('|'), u.split('|')))
    h, k, j = acs('b23020'), acs('b23022'), acs('c24010')
    hm, hw, km, kw = float(h['B23020_E002']), float(h['B23020_E003']), int(k['B23022_E003']), int(k['B23022_E027']); cm, cw = int(j['C24010_E032']), int(j['C24010_E068'])
    r = [['what', 'men', 'women', 'men_percent'], ['usual hours a week, ages 16 to 64', hm, hw, ''], ['people who worked in the year, ages 16 to 64', km, kw, f'{100*km/(km+kw):.2f}'],
         ['hours of all of them together', round(hm*km), round(hw*kw), f'{100*hm*km/(hm*km+hw*kw):.2f}'], ['construction and extraction jobs', cm, cw, f'{100*cm/(cm+cw):.2f}']]
    # sentences that carry no table
    assert re.search(r'more than nine times higher than female rates', json.dumps(json.load(open(os.path.join(folder, 'epmc_trends_meta.json')))))
    assert 'explain about one-quarter of occupational gender segregation' in page('deleire_levy_econpapers.html') and 'single moms and dads are the most averse to risk' in page('deleire_levy_econpapers.html')
    v = page('vpppa_2024.html'); s = v[v.index('There were 5,070 fatal'):v.index('TECHNICAL NOTES')]
    assert re.findall(r'(?i)\b(?:wo)?men\b|\bmales?\b|\bfemales?\b', s) == ['Women'] and 'Women accounted for 8.1 percent (413) of all worker fatalities but 15.3 percent (72) of fatalities due to homicides in 2024' in s
    assert 'Total Records 58,220' in page('nara_vietnam.html')
    f4 = [['year', 'killed', 'men', 'women']] + [[y, *out[y][1:4]] for y in range(2024, 2003, -4)]
    return {n: '\n'.join('\t'.join(map(str, x)) for x in t) + '\n' for n, t in ((T1, rows), (T2, e), (T3, r), (T4, f4))}

def tab(n): return list(csv.DictReader(io.StringIO(read(os.path.join(T, n))), delimiter='\t'))

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; g = a == b; bad += not g; print('OK  ' if g else 'BAD ', what, '' if a is True else a, '' if g else f'wanted {b}')
    a = {int(r['year']): r for r in tab(T1)}; M = {y: int(r['men']) for y, r in a.items()}; W = {y: int(r['women']) for y, r in a.items()}; K = {y: int(r['killed']) for y, r in a.items()}
    ok('33 years, none missing', sorted(a) == list(range(1992, 2025)))
    ok('men and women add up, one death without a sex in 2013', {y: K[y] - M[y] - W[y] for y in a if K[y] != M[y] + W[y]}, {2013: 1})
    ok('men and women, 1992 and 2024', [M[1992], W[1992], M[2024], W[2024]], [5774, 443, 4657, 413])
    ok('men for each woman, 2024', round(M[2024] / W[2024], 1), 11.3); ok('men for each woman, 1992', round(M[1992] / W[1992], 1), 13.0)
    ok('percent men 1992, 2024', [round(100 * M[y] / K[y]) for y in (1992, 2024)], [93, 92])
    hi = max(a, key=lambda y: W[y] / K[y]); ok("women's highest share, under 9 percent, and its year", [hi, round(100 * W[hi] / K[hi], 1)], [2021, 8.6])
    ok('men killed, 1992 to 2011', sum(M[y] for y in range(1992, 2012)), 106194)
    s = sum(M.values()); ok('men killed, 1992 to 2024, over 166,000 even with 100 too many', 166100 < s < 167000); print('     exactly', s, 'women', sum(W.values()))
    ok('fewer men in 2024 than in 1992', M[1992] - M[2024], 1117)
    e = {int(r['year']): float(r['men_percent']) for r in tab(T2)}; ok('percent men at work, 20 and older, 1992 and 2024', [round(e[1992], 1), round(e[2024], 1)], [54.5, 53.0])
    q = {r['what']: r for r in tab(T3)}; h = float(q['hours of all of them together']['men_percent']); ok('percent of hours worked by men', round(h), 55); ok('percent men in construction and extraction', round(float(q['construction and extraction jobs']['men_percent'])), 96)
    ok('hour for hour, men against women, 2024', round((M[2024] / h) / (W[2024] / (100 - h)), 1), 9.2)
    R = read(os.path.join(ROOT, 'README.md')); A = read(os.path.join(ROOT, 'ALT.txt'))
    for n in ('5,774', '443', '4,657', '413', '92%', '93%', '55%', '96%', '166,000'): ok('README says ' + n, n in R)
    for n in ('5,774', '443', '4,657', '413'): ok('ALT says ' + n, n in A)
    # the second card: every fourth year
    F = tab(T4); V = read(os.path.join(ROOT, 'ALT__v2.txt')); L = read(os.path.join(ROOT, 'LIMITS.md')); q = {y: M[y] / W[y] for y in a}
    ok('every fourth year, 2024 back to 2004', [int(r['year']) for r in F], list(range(2024, 2003, -4)))
    for r in F:
        y = int(r['year']); ok(f'{y} as in the long table, and adds up', [int(r[k]) for k in ('killed', 'men', 'women')] == [K[y], M[y], W[y]] and K[y] == M[y] + W[y])
        ok(f'README has the row of {y}', f'| {y} | {M[y]:,} | {W[y]} | {q[y]:.1f} |' in R); ok(f'ALT__v2 has {y}', f'{y}, {M[y]:,} and {W[y]}.' in V)
    ok('years under 11, 2004 to 2024', [y for y in range(2004, 2025) if q[y] < 11], [2021, 2023]); ok('men for each woman, 2021 and 2023', [round(q[y], 1) for y in (2021, 2023)], [10.6, 10.8]); ok('2024, two decimals', round(q[2024], 2), 11.28)
    z = [y for y in range(2004, 2025) if y % 4]; lo, hi = min(z, key=q.get), max(z, key=q.get); ok('lowest and highest year left out, 2004 to 2024', [lo, round(q[lo], 1), hi, round(q[hi], 1)], [2021, 10.6, 2013, 13.4])
    ok('LIMITS says so', 'from 10.6 (2021) to 13.4 (2013)' in L and '4,657 divided by 413 is 11.28' in L)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    f = sys.argv[sys.argv.index('--papers') + 1] if '--papers' in sys.argv else None
    if not sys.argv[1:] or '--write' in sys.argv and not f: sys.exit(__doc__)
    bad = 0
    if f:
        for n, x in make(f).items():
            p = os.path.join(T, n)
            if '--write' in sys.argv: open(p, 'w', encoding='utf-8').write(x)
            same = os.path.exists(p) and read(p) == x; bad += not same; print('OK  ' if same else 'BAD ', 'made again from the saved sources:', n)
    if '--check' in sys.argv: bad += check()
    sys.exit(1 if bad else 0)
