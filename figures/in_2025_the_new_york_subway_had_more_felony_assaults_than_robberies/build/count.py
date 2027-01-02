#!/usr/bin/env python3
"""Felony assaults and robberies in the New York subway and on the NYPD's transit beat: makes the tables from the saved files.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          makes the tables again, compares them with the saved ones, tests the main numbers,
                                          and compares the first lines, the two tables of README.md, ALT.txt and ALT__v2.txt with them
  python3 build/count.py --papers FOLDER  counts 2006 to 2025 again from the single complaints, each number once, and reads the two reports again
                                          (addresses: sources.tsv; the reports need pdftotext)
Reads only this folder, and FOLDER when named."""
import collections as C, csv, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8').read()
rows = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8')))
Y = range(2006, 2026)
KEY = {'101': 'murder', '104': 'rape', '105': 'robbery', '106': 'felony_assault', '107': 'burglary', '109': 'grand_larceny', '110': 'car_theft'}
KINDS = list(KEY.values())

def reports(text=None):
    """year ending June 30 -> kind -> count, from the two printed tables"""
    out = {}; t = (text or read(f'{S}/mayors_report_crime_in_transit.txt')).split('## ')[1:]
    for block, (a, b) in zip(t, ((1999, 2000), (2000, 2001))):
        for name, k in (('Robbery', 'robbery'), ('Felonious Assault', 'felony_assault'), ('Major Felony Crimes', 'all_seven')):
            x, y = [int(v.replace(',', '')) for v in re.search(name + r'\s+([\d,]+)\s+\*\s+([\d,]+)', block).groups()]
            for q, v in ((a, x), (b, y)):
                assert out.setdefault(q, {}).setdefault(k, v) == v, 'the two reports differ'
    return out

def police():
    d = C.defaultdict(C.Counter)
    for r in rows('nypd_transit_by_year_offense.csv'):
        if r['ky_cd'] in KEY: d[int(r['y'])][KEY[r['ky_cd']]] += int(r['n'])
    return d

def victims():
    """felony assaults: on police and peace officers, on other public employees, all others"""
    d = C.defaultdict(C.Counter)
    for r in rows('nypd_transit_by_detail.csv'):
        if r['ky_cd'] == '106':
            p = r['pd_desc']; d[int(r['y'])]['police' if 'POLICE' in p else 'public' if 'PUBLIC SERVICE' in p else 'others'] += int(r['n'])
        if r['pd_desc'] == 'ASSAULT 3': d[int(r['y'])]['misdemeanor'] += int(r['n'])
    return d

def mta():
    d = {}
    for r in rows('mta_major_felonies.csv'):
        if r['agency'] == 'NYCT':
            k = r['month'][:7], r['felony_type']; assert k not in d, 'a row twice'; d[k] = int(r['felony_count'])
    return d
def mta_sum(y, kind=None, last=12):
    return sum(v for (m, k), v in mta().items() if m[:4] == str(y) and int(m[5:]) <= last and kind in (None, k))

def rides():
    d = C.defaultdict(dict)
    for r in rows('mta_monthly_ridership.csv'):
        if r['agency'] == 'Subway': d[int(r['month'][:4])][int(r['month'][5:7])] = float(r['ridership'])
    return d
def evasion():
    d = C.defaultdict(list)
    for r in rows('mta_fare_evasion.csv'):
        if r['fare_evasion']: d[int(r['time_period'][:4])].append(float(r['fare_evasion']))
    return {y: sum(v) / len(v) for y, v in d.items()}

def months(y, last=9):
    d = C.Counter()
    if y == 2026:
        for r in rows('nypd_transit_2026_january_to_september.csv'): d[r['ky_cd']] += int(r['n'])
    else:
        for r in rows('nypd_transit_by_month.csv'):
            if r['y'] == str(y) and int(r['m']) <= last: d[r['ky_cd']] += int(r['n'])
    return d['105'], d['106']

def three():
    """2025 counted three ways: (name, felony assaults, robberies)"""
    p, q = police()[2025], C.Counter()
    for r in rows('nypd_subway_premises.csv'):
        if r['y'] == '2025': q[r['ky_cd']] += int(r['n'])
    return [("NYPD, transit beat (transit jurisdiction)", p['felony_assault'], p['robbery']), ('NYPD, subway premises alone', q['106'], q['105']),
            ("MTA, subway table, numbers sent in by the police", mta_sum(2025, 'Felony Assault'), mta_sum(2025, 'Robbery'))]

def places():
    """robberies and felony assaults on the transit beat 2006 to 2025: with a bus or a street as their place, all"""
    r = rows('nypd_transit_by_premises.csv')
    return sum(int(q['n']) for q in r if q['prem_typ_desc'] in ('STREET', 'BUS (NYC TRANSIT)')), sum(int(q['n']) for q in r)

def series():
    """(year, robberies, felony assaults), every year that has a count by kind"""
    r, p = reports(), police()
    return [(y, r[y]['robbery'], r[y]['felony_assault']) for y in sorted(r)] + [(y, p[y]['robbery'], p[y]['felony_assault']) for y in Y]

def tables():
    t, p, v, r, e = {}, police(), victims(), rides(), evasion()
    t['1_robberies_and_felony_assaults.tsv'] = [['year', 'what_the_year_is', 'robberies', 'felony_assaults', 'assaults_per_100_robberies', 'difference', 'standard_error_of_the_difference', 'source']] + [
        [y, 'July to June' if y < 2002 else 'calendar year', a, b, round(100 * b / a), b - a, round(math.sqrt(a + b)), "Mayor's Management Report" if y < 2002 else 'NYPD complaint file'] for y, a, b in series()]
    t['2_seven_major_felonies.tsv'] = [['year'] + KINDS + ['all_seven']] + [[y] + [p[y][k] for k in KINDS] + [sum(p[y].values())] for y in Y]
    t['3_felony_assaults_by_who_was_attacked.tsv'] = [['year', 'police_and_peace_officers', 'other_public_employees', 'neither_code', 'all_but_officers', 'misdemeanor_assaults']] + [
        [y, v[y]['police'], v[y]['public'], v[y]['others'], v[y]['public'] + v[y]['others'], v[y]['misdemeanor']] for y in Y]
    t['4_rides_for_one_felony_assault.tsv'] = [['year', 'paid_rides', 'felony_assaults', 'paid_rides_for_one', 'share_who_did_not_pay_percent', 'all_rides_for_one']] + [
        [y, round(sum(r[y].values())), p[y]['felony_assault'], round(sum(r[y].values()) / p[y]['felony_assault']), f'{100 * e[y]:.1f}', round(sum(r[y].values()) / (1 - e[y]) / p[y]['felony_assault'])] for y in range(2018, 2026)]
    F = (None, 'Felony Assault', 'Robbery', 'Grand Larceny', 'Murder')
    t['5_mta_count.tsv'] = [['year', 'months', 'all_seven', 'felony_assaults', 'robberies', 'grand_larcenies', 'murders']] + [
        [y, w, *(mta_sum(y, k, l) for k in F)] for w, l, ys in (('all', 12, range(2019, 2026)), ('January to November', 11, range(2019, 2027))) for y in ys]
    t['6_police_file_january_to_september.tsv'] = [['year', 'robberies', 'felony_assaults']] + [[y, *months(y)] for y in range(2019, 2027)]
    c = C.Counter()
    for q in rows('nypd_city_assault_robbery.csv'): c[int(q['y']), q['ky_cd']] += int(q['n'])
    t['7_whole_city.tsv'] = [['year', 'robberies', 'felony_assaults', 'felony_assaults_outside_the_transit_jurisdiction']] + [[y, c[y, '105'], c[y, '106'], c[y, '106'] - p[y]['felony_assault']] for y in Y]
    t['three_counts_2025.tsv'] = [['count_of_2025', 'felony_assaults', 'robberies']] + [list(q) for q in three()]
    return {k: '\n'.join('\t'.join(map(str, q)) for q in v) + '\n' for k, v in t.items()}

bad = 0
def ok(what, a, b=True):
    global bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')

def check():
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    s = {y: (a, b) for y, a, b in series()}; p, v, r = police(), victims(), rides()
    ok('robberies and felony assaults 1999, 2006, 2025', [s[y] for y in (1999, 2006, 2025)], [(1757, 398), (944, 194), (401, 593)])
    ok('years with more felony assaults than robberies', [y for y in s if s[y][1] > s[y][0]], [2023, 2024, 2025])
    ok('the MTA count has the same years', [y for y in range(2019, 2026) if mta_sum(y, 'Felony Assault') > mta_sum(y, 'Robbery')], [2023, 2024, 2025])
    ok('all seven 2006 and 2025', [sum(p[y].values()) for y in (2006, 2025)], [2681, 2166])
    ok('three counts of 2025, felony assaults and robberies', [q[1:] for q in three()], [(593, 401), (584, 397), (539, 380)])
    ok('felony assaults 2009 and 2019', [s[y][1] for y in (2009, 2019)], [155, 380])
    ok('without officers 2006, 2025', [v[y]['public'] + v[y]['others'] for y in (2006, 2025)], [137, 432]); ok('without other public employees too, 2025', v[2025]['others'], 395)
    ok('million paid rides for one felony assault, 2019 and 2025', [round(sum(r[y].values()) / s[y][1] / 1e6, 1) for y in (2019, 2025)], [4.5, 2.2])
    ok('MTA, felony assaults January to November 2026', mta_sum(2026, 'Felony Assault', 11), 613)
    ok('year sums and month sums of the police file agree', all(months(y, 12) == s[y] for y in Y))
    A, R_ = read(f'{ROOT}/ALT.txt'), read(f'{ROOT}/README.md'); title, rest = R_.split('\n', 1); new, old = rest.split('\n## 2025: more felony assaults than robberies\n'); top = (title + old).split('\n| Year')[0]
    f = lambda n: f'{n:,}'; nums = lambda t: re.findall(r'\d+(?:,\d{3})*(?:\.\d+)?', t); w = three(); cells = lambda l: [c.strip() for c in l.strip('| ').split('|')]
    ok('first lines of README, number by number', nums(re.sub(r'!\[.*?\)', '', top)), ['2025', '2025', '593', '401', '30', '1999', *map(f, (s[1999][1], s[1999][0], *s[2006][::-1])), '2006',
        '2025', *(f(n) for q in w for n in q[1:]), *map(f, places()), '2006', '2025', '2023', *map(f, (s[2023][1], s[2023][0]))])
    ok('picture line of README', nums(re.search(r'!\[(.*?)\]', top).group(1)), ['1999', '2025', *map(f, (s[1999][0], s[2025][0], s[1999][1], s[2025][1]))])
    for y in (1999, 2006, 2009, 2019, 2023, 2024, 2025):
        l = next((l for l in R_.split('\n') if l.startswith(f'| {y}')), ''); o = f(v[y]['public'] + v[y]['others']) if y in Y else ''
        q = f'{sum(r[y].values()) / s[y][1] / 1e6:.1f} million' if y > 2018 else ''; ok(f'README row {y}', (cells(l.rstrip()[:-1] + ' ')[1:] + ['', ''])[:4] if l else [], [f(s[y][0]), f(s[y][1]), o, q])
    ok('ALT, number by number', nums(A), ['2025', '1999', '2025', *map(f, (s[1999][0],)), '1999', f(s[2025][0]), '2025', f(s[1999][1]), '1999', f(s[2009][1]), '2009', f(s[2025][1]), '2025', '2023', f(s[2023][1]), f(s[2023][0]), '2002', '2005',
        f(v[2025]['public'] + v[2025]['others']), f(s[2025][0]), '2025', *(f(n) for q in w[1:] for n in q[1:]), '1999', '2001'])
    full = [(y, mta_sum(y, 'Felony Assault')) for y in range(2019, 2026)]; n26 = mta_sum(2026, 'Felony Assault'); bars = [str(x) for q in full for x in q]; part = {y: mta_sum(y, 'Felony Assault', 11) for y in range(2019, 2026)}; hi = max(part, key=part.get)
    ok('2026 above every full year of the MTA table and above the police file of 2025', n26 > max(n for _, n in full) and n26 > s[2025][1])
    ok('the MTA table has every month from January 2019 to November 2026', sorted(m for m, k in mta() if k == 'Felony Assault'), [f'{y}-{m:02}' for y in range(2019, 2027) for m in range(1, 13)][:-1])
    off = sum(int(q['n']) for q in rows('nypd_transit_2026_january_to_september.csv') if q['ky_cd'] == '106' and 'POLICE' in q['pd_desc']); rd = sum(n for m, n in r[2026].items() if m < 12)
    N26, O26, P26, P25 = map(str, (n26, off, months(2026)[1], months(2025)[1])); flip = [str(x) for y, n in full for x in (n, y)]
    ok('first card in the README, its picture line', nums(re.search(r'!\[(.*?)\]', new).group(1)), [*flip, N26, '2026'])
    ok('first card in the README, number by number', nums(re.sub(r'\]\(.*?\)', ']', re.sub(r'!\[.*?\)', '', new))), ['2026', '2019', N26, '2025', f(full[-1][1]), '2026', str(part[hi]), str(hi), P26, '2026', P25, '2025', '2025', str(s[2025][1]), N26,
        O26, P26, '2026', f(round(rd / 1e6)), '2026', str(round(rd / n26 / 1e6)), '30', '2026'])
    ok('ALT__v2, number by number', nums(read(f'{ROOT}/ALT__v2.txt')), ['2026', '2019', *bars, '2026', N26, str(s[2025][1]), '2025', P26, '2026', P25, '2025', '30', '2026'])
    ok('LIMITS, officers and other public employees in 2025, and the least number of officers in the MTA count', [v[2025]['police'], v[2025]['public'], full[-1][1] - v[2025]['public'] - v[2025]['others']], [161, 37, 107])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(folder):
    s = {y: (a, b) for y, a, b in series()}; d, seen = C.Counter(), C.Counter()
    for r in csv.DictReader(open(f'{folder}/nypd_transit_rows_2006_2025.csv')): seen[r['cmplnt_num']] += 1; d[int(r['rpt_dt'][:4]), r['ky_cd']] += seen[r['cmplnt_num']] == 1
    ok('single complaints give the same counts 2006 to 2025', {y: (d[y, '105'], d[y, '106']) for y in Y}, {y: s[y] for y in Y}); ok('complaint numbers that stand twice', sum(n > 1 for n in seen.values()), 1)
    t = ''.join('## ' + subprocess.run(['pdftotext', '-layout', '-f', '6', '-l', '6', f'{folder}/{n}', '-'], capture_output=True, text=True).stdout.split('CRIME IN TRANSIT SYSTEM')[1] for n in ('nyc_mmr_fiscal2000_vol2.pdf', 'nyc_mmr_fiscal2001_vol2.pdf'))
    ok('the two reports read again', reports(t) == reports()); print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
