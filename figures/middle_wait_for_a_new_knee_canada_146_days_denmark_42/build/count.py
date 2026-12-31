#!/usr/bin/env python3
"""Middle wait for a new knee: Canada 146 days, Denmark 42. Makes the tables from the saved rows.
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            makes the tables again and compares them, tests the main numbers a second way,
                                            and compares the first three passages and the year table of README.md with the count
  python3 build/count.py --papers FOLDER    FOLDER holds the saved official files under the names in sources.tsv: cuts the rows again and compares
Python 3 alone. Reads only this folder and FOLDER."""
import csv, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
KNEE, HIP, CAT = 'CM8154', 'CM8151_8153', 'CM131_138'
NAME = {'CAN': 'Canada', 'DNK': 'Denmark', 'AUS': 'Australia', 'NOR': 'Norway', 'USA': 'United States'}
read = lambda p: open(p, encoding='utf-8', errors='replace').read()

def rows(p, enc='utf-8-sig'):
    with open(p, encoding=enc, newline='') as f: return list(csv.DictReader(f))

def cut(folder):
    """official OECD files -> the rows used here: table, country, item, measure, year, value, marks"""
    out = []
    for r in rows(f'{folder}/oecd_waiting_times_all.csv'):
        if r['WAITING_TIME'] == 'WTSP' and r['MEDICAL_PROCEDURE'] in (KNEE, HIP, CAT) and r['MEASURE'] in ('WAIT_MEDIAN', 'WAIT'):
            out.append(['waiting', r['REF_AREA'], r['Reference area'], r['MEDICAL_PROCEDURE'], r['MEASURE'], r['TIME_PERIOD'], r['OBS_VALUE'], r['OBS_STATUS'] + r['OBS_STATUS2'] + r['OBS_STATUS3']])
    for r in rows(f'{folder}/oecd_spending.csv'):
        if r['MEASURE'] == 'EXP_HEALTH' and all(r[k] in ('_T', '_Z') for k in ('FINANCING_SCHEME', 'FINANCING_SCHEME_REV', 'FUNCTION', 'MODE_PROVISION', 'PROVIDER', 'FACTOR_PROVISION', 'ASSET_TYPE')):
            if r['UNIT_MEASURE'] == 'PT_B1GQ' or (r['UNIT_MEASURE'] == 'USD_PPP_PS' and r['PRICE_BASE'] == 'V'):
                out.append(['spending', r['REF_AREA'], r['Reference area'], 'health', r['UNIT_MEASURE'], r['TIME_PERIOD'], r['OBS_VALUE'], r['OBS_STATUS']])
    for r in rows(f'{folder}/oecd_surgery.csv'):
        if r['MEDICAL_PROCEDURE'] == KNEE and r['UNIT_MEASURE'] == 'PRC_10P5PS' and r['MODE_PROVISION'] == '_T':
            out.append(['operations', r['REF_AREA'], r['Reference area'], KNEE, 'per_100000', r['TIME_PERIOD'], r['OBS_VALUE'], r['OBS_STATUS']])
    for r in rows(f'{folder}/oecd_coverage.csv'):
        if r['UNIT_MEASURE'] == 'PT_POP' and r['Insurance type'] == 'Government/compulsory health insurance':
            out.append(['coverage', r['REF_AREA'], r['Reference area'], 'public', 'percent', r['TIME_PERIOD'], r['OBS_VALUE'], r['OBS_STATUS']])
    for r in rows(f'{folder}/oecd_life_expectancy.csv'):
        if r['AGE'] == 'Y0' and r['SEX'] == '_T' and r['Measure'] == 'Life expectancy':
            out.append(['life', r['REF_AREA'], r['Reference area'], 'at_birth', 'years', r['TIME_PERIOD'], r['OBS_VALUE'], r['OBS_STATUS']])
    return [['table', 'code', 'country', 'item', 'measure', 'year', 'value', 'marks']] + sorted(out)

tsv = lambda v: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n'

def data():
    d = {}
    for l in read(f'{S}/oecd_rows.tsv').rstrip('\n').split('\n')[1:]:
        t, c, n, i, m, y, v, k = l.split('\t'); d[t, c, i, m, int(y)] = float(v), k, n
    return d

D = data() if os.path.exists(f'{S}/oecd_rows.tsv') else {}
def v(t, c, i, m, y): return D[t, c, i, m, y][0] if (t, c, i, m, y) in D else None
def med(c, y, i=KNEE): return v('waiting', c, i, 'WAIT_MEDIAN', y)
def long(c, y, i=KNEE): return v('waiting', c, i, 'WAIT', y)
g = lambda x: '' if x is None else f'{x:g}'

def tables():
    t = {}
    t['1_knee_canada_denmark_2005_2025.tsv'] = [['year', 'canada_middle_wait_days', 'denmark_middle_wait_days', 'denmark_way_of_counting']] + [
        [y, g(med('CAN', y)), g(med('DNK', y)), 'to 2018' if y < 2019 else 'no number for 2019' if y == 2019 else 'from 2020'] for y in range(2005, 2026)]
    cs = sorted({k[1] for k in D if k[0] == 'waiting' and k[2] == KNEE and k[3] == 'WAIT_MEDIAN' and k[4] in (2024, 2025)})
    nm = {k[1]: D[k][2] for k in D}
    t['2_knee_every_country_2024_2025.tsv'] = [['country', 'days_2024', 'days_2025', 'marks_2024', 'marks_2025']] + sorted(
        [[nm[c], g(med(c, 2024)), g(med(c, 2025)), *(D.get(('waiting', c, KNEE, 'WAIT_MEDIAN', y), (0, ''))[1] for y in (2024, 2025))] for c in cs], key=lambda r: float(r[1] or r[2]))
    t['3_waited_more_than_three_months.tsv'] = [['operation', 'year', 'canada_percent', 'denmark_percent']] + [[n, y, g(long('CAN', y, i)), g(long('DNK', y, i))] for n, i in (('knee', KNEE), ('hip', HIP)) for y in (2024, 2025)]
    t['4_hip_and_cataract_canada_denmark.tsv'] = [['year', 'hip_canada', 'hip_denmark', 'cataract_canada', 'cataract_denmark']] + [[y, g(med('CAN', y, HIP)), g(med('DNK', y, HIP)), g(med('CAN', y, CAT)), g(med('DNK', y, CAT))] for y in range(2005, 2026)]
    t['5_spending_coverage_operations_life.tsv'] = [['country', 'year', 'dollars_per_person', 'percent_of_economy', 'public_coverage_percent', 'knee_operations_per_100000', 'life_expectancy']] + [
        [NAME[c], y, g(v('spending', c, 'health', 'USD_PPP_PS', y)), g(v('spending', c, 'health', 'PT_B1GQ', y)), g(v('coverage', c, 'public', 'percent', y)), g(v('operations', c, KNEE, 'per_100000', y)), g(v('life', c, 'at_birth', 'years', y))]
        for c in ('CAN', 'DNK', 'AUS', 'NOR', 'USA') for y in (2008, 2019, 2024, 2025)]
    return {k: tsv(x) for k, x in t.items()}

def words():
    """the sentences and table rows of README.md that must stand there exactly as counted"""
    m = lambda c, y: f'{med(c, y):.0f}'
    top = [f"# Middle wait for a new knee: Canada {m('CAN', 2025)} days, Denmark {m('DNK', 2025)}",
        f"These are the numbers for 2025. The median is the middle wait. Both countries cover everybody. In 2024 Canada spent ${v('spending', 'CAN', 'health', 'USD_PPP_PS', 2024):,.0f} a person on health care and Denmark ${v('spending', 'DNK', 'health', 'USD_PPP_PS', 2024):,.0f}, in U.S. dollars adjusted for prices.",
        f"Canada's median knee wait was {m('CAN', 2008)} days in 2008, Canada's first year in this OECD series, and it peaked at {m('CAN', 2022)} days in 2022. It has come down since, but 2025 is still longer than every year from 2008 to 2019."]
    tab = [f"| {y} | {m('CAN', y)} | {m('DNK', y)} |" for y in (2008, 2010, 2018, 2020, 2022, 2024, 2025)]
    return top, tab

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    ok('knee: Canada 2008, 2022, 2025; Denmark 2025', [med('CAN', 2008), med('CAN', 2022), med('CAN', 2025), med('DNK', 2025)], [99, 198, 146, 42])
    ok('Canada 2025 is longer than every year 2008 to 2019', med('CAN', 2025) > max(med('CAN', y) for y in range(2008, 2020)))
    ok('Canada was slower in every year that both counted', all(med('CAN', y) > med('DNK', y) for y in range(2008, 2026) if med('DNK', y)))
    ok('hip says the same in every year', all(med('CAN', y, HIP) > med('DNK', y, HIP) for y in range(2008, 2026) if med('DNK', y, HIP)))
    ok('second way, share over three months 2025: knee Canada, Denmark', [long('CAN', 2025), long('DNK', 2025)], [63, 19])
    ok('second way agrees: over 92 days is more than half only in Canada', long('CAN', 2025) > 50 > long('DNK', 2025) and med('CAN', 2025) > 92 > med('DNK', 2025))
    ok('2024: Denmark, Canada, Australia', [med(c, 2024) for c in ('DNK', 'CAN', 'AUS')], [55, 151, 255])
    ok('all three cover everybody in 2024', [v('coverage', c, 'public', 'percent', 2024) for c in ('DNK', 'CAN', 'AUS')], [100, 100, 100])
    ok('dollars a person 2024: Canada, Denmark', [round(v('spending', c, 'health', 'USD_PPP_PS', 2024)) for c in ('CAN', 'DNK')], [7372, 7401])
    q = read(f'{S}/quoted_passages.txt'); flat = ' '.join(q.split())
    for w in ('from referral to treatment start', 'Data for 2018 and earlier years cannot be compared to data for 2020 onwards', 'National Benchmark of 26 weeks (182 days)', '26.7 million people (7.9 percent) were uninsured', 'Only around 1% of knee replacements are performed at a private provider', 'overstiger 30 dage', 'estimation of weighted median', '1 July to 30 June (e.g. 2019-20 is reported as 2019)', 'could wait up to two months for treatment', 'has a different condition that needs to be treated first', 'regionens egne sygehuse eller regionens samarbejdssygehuse', 'a medical doctor certified to practice in a specified field'): ok('passage stands in the saved text: ' + w[:60], w in flat)
    sc = [float(x) for x in re.search(r'^Total((?:\t[\d.]+){6})$', q, re.M).group(1).split()]; ok('specialist: three months or more, percent, 2024', round(sum(sc[2:])), 36); ok('specialist: the six groups add up to 100', abs(sum(sc) - 100) < .11)
    lines = read(f'{ROOT}/README.md').split('\n'); top, tab = words()
    ok('README: the first three passages, word for word', [x for x in lines if x.strip()][:3], top); ok('README: rows of the big table', [x for x in lines if re.match(r'\| 20\d\d \|', x)], tab)
    ok('Canada was longest in 2022', max((med('CAN', y), y) for y in range(2008, 2026)), (198, 2022)); ok('ranks for 2024: Denmark second, Canada eighth of 17', [sorted(k[1] for k in D if k[0] == 'waiting' and k[2:] == (KNEE, 'WAIT_MEDIAN', 2024) and D[k][0] < med(c, 2024)).__len__() + 1 for c in ('DNK', 'CAN')], [2, 8])
    a = read(f'{ROOT}/ALT.txt'); ok('ALT quotes the title of the README', f'titled "{top[0][2:]}"' in a); ok('ALT has the four numbers', all(x in a for x in ('99', '198', '146', '42')))
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--cut' in sys.argv: open(f'{S}/oecd_rows.tsv', 'w', encoding='utf-8').write(tsv(cut(sys.argv[-1]))); print('rows cut'); sys.exit()
    if '--papers' in sys.argv:
        same = tsv(cut(sys.argv[sys.argv.index('--papers') + 1])) == read(f'{S}/oecd_rows.tsv'); print('rows cut again from the official files:', 'SAME' if same else 'DIFFERENT'); sys.exit(check() > 0 or not same)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    print('tables written')
