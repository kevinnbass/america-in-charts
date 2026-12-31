#!/usr/bin/env python3
"""New York City built more homes in the 1920s than since 2000: makes the tables and checks the page.
  python3 build/count.py --check            adds the tables up again and compares them with each other, with README.md above its sources, with ALT.txt and with LIMITS.md
  python3 build/count.py --papers FOLDER    makes every table again from the saved sources in FOLDER and compares it with tables/ (add --write to write them)
Needs only Python 3."""
import csv, html, os, re, sys, zipfile
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
NYC = {'36005', '36047', '36061', '36081', '36085'}
AREAS = {'35620': 'New York', '12420': 'Austin', '19100': 'Dallas', '26420': 'Houston', '38060': 'Phoenix', '39580': 'Raleigh'}

def census(rows):
    d = defaultdict(int)
    for r in rows: d[int(r['census']), r['line']] += int(r['homes'])
    return d

def decades(c, acs, city):
    """decade -> (homes, source, how)"""
    s = lambda y, *k: sum(c[y, x] for x in k)
    return [['1920s', s(1950, '1920 to 1929'), 'census of 1950', 'five counties added'], ['1930s', s(1950, '1930 to 1939'), 'census of 1950', 'five counties added'],
        ['1940s', s(1960, '1940 to 1949'), 'census of 1960', ''], ['1950s', s(1960, '1950 to 1954', '1955 to 1958', '1959 to March 1960'), 'census of 1960', 'to March 1960'],
        ['1960s', s(1970, '1960 to 1964', '1965 to 1968', '1969 to March 1970'), 'census of 1970', 'to March 1970'], ['1970s', s(1990, '1970 to 1979'), 'census of 1990', ''],
        ['1980s', s(1990, '1980 to 1984', '1985 to 1988', '1989 to March 1990'), 'census of 1990', 'to March 1990'],
        ['1990s', acs['1990 to 1999'][0], 'American Community Survey 2025', f"90 percent margin {acs['1990 to 1999'][1]}"], ['2000s', acs['2000 to 2009'][0], 'American Community Survey 2025', f"90 percent margin {acs['2000 to 2009'][1]}"],
        ['2010s', sum(city[y] for y in range(2010, 2020)), 'NYC Housing Database', 'homes in new buildings, by first certificate of occupancy'],
        ['2020 to June 2026', sum(city[y] for y in range(2020, 2027)), 'NYC Housing Database', 'homes in new buildings, by first certificate of occupancy']]

def make(F):
    p = lambda n: os.path.join(F, n); t = {}
    hand = list(csv.DictReader(open(p('census_pages_copied_by_hand.tsv'), encoding='utf-8'), delimiter='\t')); c = census(hand)
    t['6_census_pages.tsv'] = [list(hand[0])] + [list(r.values()) for r in hand]
    a = read(p('acsdt1y2025-b25034.dat')).split('\n'); r = dict(zip(a[0].split('|'), next(x for x in a if x.startswith('1600000US3651000|')).split('|')))
    L = ['all homes', '2020 or later', '2010 to 2019', '2000 to 2009', '1990 to 1999', '1980 to 1989', '1970 to 1979', '1960 to 1969', '1950 to 1959', '1940 to 1949', '1939 or earlier']
    acs = {k: (int(r[f'B25034_E{i:03d}']), int(r[f'B25034_M{i:03d}'])) for i, k in enumerate(L, 1)}
    t['5_survey_2025_year_built.tsv'] = [['built', 'homes', 'margin_90_percent']] + [[k, *v] for k, v in acs.items()]
    city, alt, gone = {}, {}, {}
    for r in csv.DictReader(open(p('dcp_homes_finished_by_year_and_job.csv'), encoding='utf-8')):
        if r['compltyear']: {'New Building': city, 'Alteration': alt, 'Demolition': gone}[r['job_type']][int(r['compltyear'])] = int(float(r['net']))
    t['8_homes_finished_rent_guidelines_board.tsv'] = [l.split('\t') for l in read(p('rgb_homes_finished_copied_from_appendix_4.tsv')).rstrip('\n').split('\n')]
    # county permits and population
    per, pop = defaultdict(int), {}
    def bps(f, only=None):
        for r in csv.reader(open(f, encoding='latin-1')):
            if len(r) > 17 and r[1].strip().isdigit(): yield r[1].strip().zfill(2) + r[2].strip().zfill(3), sum(int(r[k]) for k in (7, 10, 13, 16))
    for y in range(1990, 2026):
        for f, u in bps(p(f'permits_by_county/co{y}a.txt')): per[f, y] += u
    for l in open(p('99c8_00.txt'), encoding='latin-1'):
        if l.startswith('Block 2'): break
        m = re.match(r'1\s+(\d{5})\s+([\d,\s]+)', l)
        if m:
            for y, x in zip(range(1999, 1989, -1), m[2].split()): pop[m[1], y] = int(x.replace(',', ''))
    for n, ys in (('co-est00int.csv', range(2000, 2010)), ('co-est2020.csv', range(2010, 2020)), ('co-est2025.csv', range(2020, 2026))):
        for r in csv.DictReader(open(p(n), encoding='latin-1')):
            for y in ys: pop[f"{int(r['STATE']):02d}{int(r['COUNTY']):03d}", y] = int(r[f'POPESTIMATE{y}'])
    t['2_city_by_year.tsv'] = [['year', 'homes_permitted_census', 'homes_finished_in_new_buildings_city', 'homes_added_by_alterations_city', 'homes_demolished_city', 'people_july_1']] + [
        [y, sum(per[f, y] for f in NYC) if y < 2026 else '', city.get(y, ''), alt.get(y, ''), gone.get(y, ''), sum(pop[f, y] for f in NYC) if y < 2026 else ''] for y in range(1990, 2027)]
    d = decades(c, acs, city); t['1_homes_by_decade.tsv'] = [['decade', 'homes', 'source', 'note']] + d
    z = zipfile.ZipFile(p('list1_2023.xlsx')); ss = [html.unescape(''.join(re.findall(r'<t[^>]*>([^<]*)</t>', x))) for x in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode(), re.S)]
    where = defaultdict(set)
    for r in re.findall(r'<row.*?</row>', z.read('xl/worksheets/sheet1.xml').decode(), re.S):
        v = {a: ss[int(x)] if 't="s"' in k and x else x for a, k, x in re.findall(r'<c r="([A-Z]+)\d+"([^>]*)>(?:<v>([^<]*)</v>)?', r)}
        if v.get('A') in AREAS: where[v['A']].add(f"{int(v['J']):02d}{int(v['K']):03d}")
    rows = [['year'] + [f'{n}_{k}' for n in AREAS.values() for k in ('homes_permitted', 'people', 'per_1000')]]
    for y in range(1990, 2026):
        q = [y]
        for a in AREAS:
            u, n = sum(per[f, y] for f in where[a]), sum(pop[f, y] for f in where[a]); q += [u, n, f'{1000 * u / n:.2f}']
        rows.append(q)
    t['3_permits_by_area_1990_2025.tsv'] = rows
    g = read(p('acsdt1y2025-b25064.dat')); R = list(csv.reader(open(p('Metro_zori_uc_sfrcondomfr_sm_month.csv'), encoding='utf-8'))); h = R[0]
    rows = [['area', 'asking_rent_aug_2022', 'asking_rent_nov_2025', 'asking_rent_nov_2026', 'change_percent_aug_2022_to_nov_2026', 'highest_month', 'median_gross_rent_2025_census', 'margin_90_percent']]
    for a, n in AREAS.items():
        r = next(x for x in R if x[2].startswith(n + ',')); v = dict(zip(h, r)); f = lambda k: float(v[k]); m = re.search(rf'US{a}\|(\d+)\|(\d+)', g)
        top = max((float(x), k) for k, x in zip(h[5:], r[5:]) if x)[1]
        rows.append([n, f"{f('2022-08-31'):.0f}", f"{f('2025-11-30'):.0f}", f"{f('2026-11-30'):.0f}", f"{100 * (f('2026-11-30') / f('2022-08-31') - 1):.1f}", top[:7], m[1], m[2]])
    t['4_rents_by_area.tsv'] = rows
    # second way: the area files of the same bureau
    for l in open(p('cbsa2025a.txt'), encoding='latin-1'):
        r = l.split(',')
        if len(r) > 15 and r[2].strip() in AREAS: assert sum(int(r[k]) for k in (6, 9, 12, 15)) == sum(per[f, 2025] for f in where[r[2].strip()]), l
    for r in csv.DictReader(open(p('cbsa-est2025-alldata.csv'), encoding='latin-1')):
        if r['CBSA'] in AREAS and r['LSAD'].startswith('Metropolitan S'): assert int(r['POPESTIMATE2025']) == sum(pop[f, 2025] for f in where[r['CBSA']]), r['NAME']
    big = lambda n: int(re.search(r'New York city, NY \*\.+\s+([\d,]+)', read(p(n)))[1].replace(',', ''))
    t['7_people.tsv'] = [['year', 'people_in_the_city', 'source']] + [[y, big(f'largest_cities_{y}.txt'), f'census of {y}'] for y in (1920, 1930, 1960)] + [
        [2025, next(int(r['POPESTIMATE2025']) for r in csv.DictReader(open(p('sub-est2025_36.csv'), encoding='latin-1')) if r['SUMLEV'] == '162' and r['NAME'] == 'New York city'), 'estimate for July 1, 2025']]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    tab = lambda n: list(csv.DictReader(open(f'{T}/{n}', encoding='utf-8'), delimiter='\t'))
    hand, D, Y, A, R, S, N, G = (tab(n) for n in ('6_census_pages.tsv', '1_homes_by_decade.tsv', '2_city_by_year.tsv', '3_permits_by_area_1990_2025.tsv', '4_rents_by_area.tsv', '5_survey_2025_year_built.tsv', '7_people.tsv', '8_homes_finished_rent_guidelines_board.tsv'))
    # every printed column adds up to its printed total
    s, tot = defaultdict(int), {}
    for r in hand:
        k = r['census'], r['area']
        if r['line'] in ('all homes', 'year reported', 'year not reported'): tot[(*k, r['line'])] = int(r['homes'])
        else: s[k] += int(r['homes'])
    for k in s: ok(f'census of {k[0]}, {k[1]}: the lines add up to the printed total', s[k], tot.get((*k, 'year reported'), tot[(*k, 'all homes')]))
    ok('census of 1940: reported and not reported make all homes', tot['1940', 'New York city', 'year reported'] + tot['1940', 'New York city', 'year not reported'], tot['1940', 'New York city', 'all homes'])
    acs = {r['built']: (int(r['homes']), int(r['margin_90_percent'])) for r in S}; ok('survey of 2025: the lines add up', sum(v[0] for k, v in acs.items() if k != 'all homes'), acs['all homes'][0])
    city = {int(r['year']): int(r['homes_finished_in_new_buildings_city']) for r in Y if r['homes_finished_in_new_buildings_city']}; c = census(hand)
    ok('table 1 made again from tables 2, 5 and 6', [[r['decade'], int(r['homes'])] for r in D], [x[:2] for x in decades(c, acs, city)])
    d = {r['decade']: int(r['homes']) for r in D}; new = d['2000s'] + d['2010s'] + d['2020 to June 2026']; twenties = d['1920s']
    low40 = c[1940, '1920 to 1924'] + c[1940, '1925 to 1929']; permits = sum(int(r['homes_permitted_census']) for r in Y if r['year'] < '2026' and int(r['year']) >= 2000); survey = sum(acs[k][0] for k in ('2020 or later', '2010 to 2019', '2000 to 2009'))
    rgb = {int(r['year']): int(r['homes_finished_city']) for r in G}; g = lambda a, b: sum(rgb[y] for y in range(a, b))
    ok('homes finished: the five boroughs add up in every year', [r['year'] for r in G if sum(int(r[k]) for k in ('bronx', 'brooklyn', 'manhattan', 'queens', 'staten_island')) != int(r['homes_finished_city'])], []); ok('homes finished: every year from 1960 to 2025', list(rgb), list(range(1960, 2026)))
    alt = {int(r['year']): int(r['homes_added_by_alterations_city']) for r in Y if r['homes_added_by_alterations_city']}; alt10, alt20 = sum(alt.values()), sum(v for y, v in alt.items() if y >= 2020)
    high = d['2000s'] + max(d['2010s'], acs['2010 to 2019'][0]) + max(d['2020 to June 2026'], acs['2020 or later'][0]); done00 = g(2000, 2010) + d['2010s'] + d['2020 to June 2026']; done90 = g(1990, 2000) + done00
    ok('the 1920s stay ahead of the higher figure for each period, with the alterations since 2020 too', twenties > high + alt20); ok('by homes finished the 1920s stay ahead of 1990 to June 2026, with the alterations since 2010 too', twenties > done90 + alt10)
    ok('homes finished: no whole decade after the 1960s reaches them', max(g(y, y + 10) for y in (1970, 1980, 1990, 2000, 2010)) < g(1960, 1970))
    ok('the 1920s are ahead of 2000 to June 2026 by every count', min(twenties, low40) > max(new, permits, survey, done00)); ok('from 1990 to 2025 below, to June 2026 above the 1920s', d['1990s'] + new - city[2026] < twenties < d['1990s'] + new)
    ok('no decade after the 1960s had more than two thirds of its homes', max(v for k, v in d.items() if k[:3] in ('197', '198', '199', '200', '201', '202')) / d['1960s'] < 2 / 3)
    for r in A:
        for n in AREAS.values():
            if f"{1000 * int(r[n + '_homes_permitted']) / int(r[n + '_people']):.2f}" != r[n + '_per_1000']: ok(f"per 1,000, {n} {r['year']}", False)
    ok('New York is the lowest of the six areas in every year', all(float(r['New York_per_1000']) == min(float(r[n + '_per_1000']) for n in AREAS.values()) for r in A))
    rent = {r['area']: r for r in R}; last = A[-1]; ppl = {r['year']: int(r['people_in_the_city']) for r in N}
    ok('people 2025: city file and county sum', ppl['2025'], int(Y[-2]['people_july_1']))
    for r in R: ok(f"rent change {r['area']}", abs(100 * (int(r['asking_rent_nov_2026']) / int(r['asking_rent_aug_2022']) - 1) - float(r['change_percent_aug_2022_to_nov_2026'])) < .1)
    want = {f'{twenties:,}': 'homes of the 1920s', f'{new:,}': 'homes 2000 to June 2026', f"{d['1960s']:,}": 'homes of the 1960s', f"{d['1990s'] + new:,}": 'homes 1990 to June 2026', f'{low40:,}': 'the census of 1940', f'{permits:,}': 'permits 2000 to 2025', f'{survey:,}': 'the survey of 2025',
        f"{float(last['New York_per_1000']):.1f}": 'permits per 1,000, New York', f"{float(last['Austin_per_1000']):.1f}": 'permits per 1,000, Austin', f"{-float(rent['Austin']['change_percent_aug_2022_to_nov_2026']):.0f}%": 'rent in Austin', f"{float(rent['New York']['change_percent_aug_2022_to_nov_2026']):.0f}%": 'rent in New York',
        f"{ppl['1920']:,}": 'people 1920', f"{ppl['2025']:,}": 'people 2025', f"{d['1990s'] + new - city[2026]:,}": 'homes 1990 to 2025', f"{tot['1940', 'New York city', 'year not reported']:,}": 'no year reported in 1940',
        f'{high:,}': 'the higher figure for each period', f'{high + alt20:,}': 'the same with alterations since 2020', f'{alt20:,}': 'alterations since 2020', f'{g(2000, 2010):,}': 'homes finished 2000 to 2009', f'{g(1990, 2000):,}': 'homes finished in the 1990s', f'{done00:,}': 'homes finished since 2000', f'{done90:,}': 'homes finished since 1990'}
    top = read(f'{ROOT}/README.md').split('## Sources')[0]; alttext, lim = read(f'{ROOT}/ALT.txt'), read(f'{ROOT}/LIMITS.md'); nums = lambda x: re.findall(r'(?<![\d.,])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?%?(?!\d)', x)
    for n, w in want.items(): ok(f'README, before the sources: {w}', n in nums(top))
    for i, r in enumerate(D):
        row = next((l for l in top.split('\n') if l.startswith(f"| {r['decade']} |")), ''); ok(f"README row {r['decade']}", f"{int(r['homes']):,}" in nums(row))
    head = top.split('![')[0]; allowed = set(want) | {f'{round(int(x["homes"]), -3):,}' for x in D} | {f'{round(new, -3):,}'}
    ok('first lines of the README: no number that the tables do not have', [x for x in (y.rstrip(',') for y in nums(head)) if x not in allowed and not re.fullmatch(r'(19|20)\d\d', x)], [])
    for n in AREAS.values():
        q = [float(r[n + '_per_1000']) for r in A]; x = rent[n]; c1 = round(float(x['change_percent_aug_2022_to_nov_2026']))
        ok(f'README row {n}', f"| {n} | {q[-1]:.1f} | {min(q):.1f} to {max(q):.1f} | ${int(x['asking_rent_nov_2026']):,} | {c1:+d}% | ${int(x['median_gross_rent_2025_census']):,} |" in top.split('\n'))
    for r in D: ok(f"ALT {r['decade']}", f"{round(int(r['homes']), -3):,}" in nums(alttext))
    ok('ALT total since 2000', f'{round(new, -3):,}' in nums(alttext))
    for n, w in {twenties: 'homes of the 1920s', high: 'the higher figure for each period', high + alt20: 'the same with alterations since 2020', alt20: 'alterations since 2020', alt10: 'alterations since 2010', new + alt10: 'the total with them', g(2000, 2010): 'homes finished 2000 to 2009', g(1990, 2000): 'homes finished in the 1990s',
        done00: 'homes finished since 2000', done90: 'homes finished since 1990', done90 + alt10: 'the same with alterations since 2010', g(1960, 1970): 'homes finished in the 1960s', d['1990s'] + new: 'homes 1990 to June 2026', d['1990s'] + new - city[2026]: 'homes 1990 to 2025', twenties - (d['1990s'] + new - city[2026]): 'the gap at the end of 2025', survey: 'the survey of 2025'}.items(): ok(f'LIMITS: {w}', f'{n:,}' in nums(lim))
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    a = sys.argv[1:]; bad = 0
    if '--papers' in a:
        os.makedirs(T, exist_ok=True)
        for n, x in make(a[a.index('--papers') + 1]).items():
            if '--write' in a: open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
            same = os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x; bad += not same; print('SAME     ' if same else 'DIFFERENT', n)
    if '--check' in a: bad += check()
    if not a: print(__doc__)
    sys.exit(1 if bad else 0)
