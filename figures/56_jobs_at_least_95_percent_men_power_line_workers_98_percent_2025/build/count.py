#!/usr/bin/env python3
"""Who does the jobs: men's share by occupation, pay and the hour of leaving home, 2025, from the files in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources'
def row(name):
    with open(f'{SRC}/{name}', encoding='latin1') as f: L = f.read().split('\n')
    return next(dict(zip(L[0].split('|'), l.split('|'))) for l in L[1:] if l.startswith('0100000US|'))
A, M, F, P, D = (row(f'acsdt1y2025-{n}.dat') for n in ('b24114', 'b24115', 'b24116', 'b24121', 'b08011_united_states'))
with open(f'{SRC}/line_names_b24114_b08011.txt', encoding='utf-8') as f: NAME = {v[3]: v[4] for v in (l.split('|') for l in f) if len(v) > 4}
def job(n):
    """name, workers, men, women, men's share in percent, its 90 percent margin (the bureau's formula for a share, taken on the smaller of the two sexes), median pay, its margin"""
    t, m, w = int(A['B24114_E' + n]), int(M['B24115_E' + n]), int(F['B24116_E' + n]); assert m + w == t, n
    p = m / t; et = int(A['B24114_M' + n]); x, e = (w, int(F['B24116_M' + n])) if w < m else (m, int(M['B24115_M' + n])); q = x / t; v = e * e - q * q * et * et; v = v if v >= 0 else e * e + q * q * et * et
    return dict(n=n, name=NAME['B24114_' + n], workers=t, men=m, women=w, share=100 * p, margin=100 * v ** .5 / t, pay=P['B24121_E' + n], pay_margin=P['B24121_M' + n])
JOBS = {n: job(n) for n in (k[8:] for k in A if k.startswith('B24114_E') and k != 'B24114_E001')}; ALL = job('001')
MEN95 = sorted((j for j in JOBS.values() if j['men'] >= .95 * j['workers']), key=lambda j: -j['share']); WOMEN95 = sorted((j for j in JOBS.values() if j['women'] >= .95 * j['workers']), key=lambda j: j['share'])
CARD = [('411', 'Sewer and water pipe layers'), ('400', 'Bricklayers'), ('460', 'Power line workers'), ('449', 'Truck and bus mechanics'), ('412', 'Plumbers'), ('421', 'Elevator mechanics'), ('448', 'Car mechanics'), ('454', 'Heating and AC mechanics'), ('407', 'Electricians'), ('401', 'Carpenters'), ('415', 'Roofers'), ('403', 'Concrete finishers'), ('417', 'Ironworkers'), ('296', 'Tree trimmers'), ('263', 'Firefighters')]
NEXT = ['426', '513', '541', '565']
def xlsx(name):
    """rows of the bureau's small workbook as lists of text, first sheet"""
    z = zipfile.ZipFile(f'{SRC}/{name}'); un = lambda s: re.sub('<[^>]*>', '', s).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    S = [un(s) for s in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode(), re.S)]; o = []
    for r in re.findall(r'<row[^>]*>(.*?)</row>', z.read('xl/worksheets/sheet1.xml').decode(), re.S):
        o.append([S[int(v)] if 't="s"' in a else v for a, v in re.findall(r'<c([^>]*)>.*?<v>(.*?)</v>', re.sub(r'<c[^>]*/>', '', r), re.S)])
    return o
def degree(sex):
    """median earnings in 2025, people 25 and older, full time all year: bachelor's or more, bachelor's only"""
    R = xlsx(f'pinc03_{sex}_2_2_1.xlsx'); t = ' '.join(c for r in R[:10] for c in r); assert 'Worked Full-Time, Year-Round' in t and '25 Years and Over' in t and 'Earnings in 2025' in t
    m = next(r for r in R if r and r[0].startswith('Median earnings')); return int(float(m[7])), int(float(m[8]))
PAY = [('Power line workers', int(P['B24121_E460'])), ('College graduates', degree(1)[0]), ("Bachelor's degree only", degree(1)[1])]
HOURS = [(l, k) for l, k in (('Midnight to 4:59 a.m.', ['002']), ('5:00 to 5:59 a.m.', ['003', '004']), ('6:00 to 6:59 a.m.', ['005', '006']), ('7:00 to 7:59 a.m.', ['007', '008']), ('8:00 to 8:59 a.m.', ['009', '010']), ('9:00 a.m. to 11:59 a.m.', ['011', '012', '013']), ('Noon to 11:59 p.m.', ['014', '015']), ('All who leave home for work', ['001']))]
def hours():
    o = []
    for l, k in HOURS:
        t, m, w = (sum(int(D[f'B08011_E{int(x) + s:03d}']) for x in k) for s in (0, 15, 30)); assert abs(m + w - t) <= 1; o.append([l, t, m, w, f'{100 * m / t:.1f}'])
    return o
def person():
    with open(f'{SRC}/person_file_2024_counts.tsv', encoding='utf-8') as f: return {r['measure']: r['value'] for r in csv.DictReader(f, delimiter='\t')}
cols = ['occupation', 'workers', 'men', 'women', 'men_percent', 'margin_90_points', 'median_pay_full_time_all_year', 'pay_margin_90']
def line(j): return [j['name'], j['workers'], j['men'], j['women'], f"{j['share']:.1f}", f"{j['margin']:.1f}", j['pay'], j['pay_margin']]
def tables():
    T = {'1_jobs_at_least_95_percent_men_2025.tsv': [cols] + [line(j) for j in MEN95], '2_jobs_at_least_95_percent_women_2025.tsv': [cols] + [line(j) for j in WOMEN95],
         '3_all_565_jobs_2025.tsv': [cols] + [line(j) for j in sorted(JOBS.values(), key=lambda j: -j['share'])], '4_leaving_for_work_by_hour_2025.tsv': [['hour', 'all', 'men', 'women', 'men_percent']] + hours(),
         '5_pay_2025.tsv': [['who', 'median_earnings_2025_dollars', 'bachelors_only']] + [['power line workers, all', PAY[0][1], '']] + [[f'college graduates 25 and older, {n}', *degree(s)] for s, n in ((1, 'all'), (2, 'men'), (3, 'women'))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def md(j): return f"| {j['name']} | {j['workers']:,} | {j['men']:,} | {j['women']:,} | {j['share']:.1f}% | {j['margin']:.1f} |"
def page_rows(): return [f"| {n} | {JOBS[k]['share']:.1f}% | {JOBS[k]['workers']:,} | ${int(JOBS[k]['pay']):,} |" for k, n in CARD] + [md(j) for j in MEN95] + [md(j) for j in WOMEN95] + [md(JOBS[k]) for k in NEXT] + [f'| {a} | {b:,} | {c:,} | {e}% |' for a, b, c, d, e in hours()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 200 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: S = list(csv.DictReader(f, delimiter='\t'))
    for s in S:
        if s['whole_file'] == 'yes':
            with open(f"{SRC}/{s['file_here']}", 'rb') as f: ok('official file ' + s['file_here'], hashlib.sha256(f.read()).hexdigest() == s['sha256_of_the_official_file'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); ok('rows on the page, in order', [l for l in page if l in set(want)] == want); ok('number of rows of numbers on the page', sum(l.startswith('| ') and not l.startswith(('| Job', '| Leaving', '| Who')) for l in page), len(want) + 4)
    ok('occupations', len(JOBS), 565); ok('95 percent men, 95 percent women', [len(MEN95), len(WOMEN95)], [56, 5]); ok('men in the 56 jobs', sum(j['men'] for j in MEN95), 10388198); ok('of 100 working men', round(100 * sum(j['men'] for j in MEN95) / ALL['men']), 12)
    ok('the jobs add up to all workers', sum(j['workers'] for j in JOBS.values()), ALL['workers']); ok('women in the 5 jobs', sum(j['women'] for j in WOMEN95), 1215798)
    ok('above 95 even at the low end of the margin', sum(j['share'] - j['margin'] >= 95 for j in MEN95), 31); ok('at least 90 percent men, women', [sum(j['men'] >= .9 * j['workers'] for j in JOBS.values()), sum(j['women'] >= .9 * j['workers'] for j in JOBS.values())], [104, 14])
    ok('card 1', [round(JOBS[k]['share']) for k, _ in CARD], [99, 99, 98, 98, 98, 98, 98, 97, 97, 97, 97, 97, 96, 96, 95]); ok('card 1, every job is one of the 56', all(JOBS[k] in MEN95 for k, _ in CARD)); ok('all workers', round(ALL['share']), 52); ok('garbage collectors', round(JOBS['565']['share']), 88)
    ok('card 2', [v for _, v in PAY], [101093, 92170, 83430]); ok('men and women with a degree', [degree(2), degree(3)], [(105800, 97050), (81000, 72120)]); ok('accountants', P['B24121_E' + next(n for n, j in JOBS.items() if j['name'].startswith('Accountants'))], '94020')
    ok('before 5 a.m.', hours()[0][1:], [7866088, 5515319, 2350769, '70.1']); x = person(); ok('person file 2024', [x[k] for k in ('men_percent_of_power_line_workers', 'bachelors_or_more_percent_of_power_line_workers', 'usually_50_hours_or_more_percent_of_power_line_workers', 'usually_50_hours_or_more_percent_of_all_workers', 'occupations_95_percent_men')], ['98.0', '6.19', '28.33', '14.64', '57'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--rows' in sys.argv: print('\n'.join(page_rows())); sys.exit()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
