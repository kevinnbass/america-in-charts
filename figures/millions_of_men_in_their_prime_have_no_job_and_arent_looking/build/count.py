#!/usr/bin/env python3
"""Millions of men in their prime have no job and aren't looking: makes the tables from the saved sources.
  python3 build/count.py                     writes tables/*.tsv
  python3 build/count.py --check             makes them again, compares, tests the main numbers a second way and looks for them in README.md and ALT.txt
  python3 build/count.py --papers FOLDER     counts the raw Census files again. FOLDER holds jan25pub.zip to nov26pub.zip and asecpub26csv.zip (addresses: sources.tsv)
  python3 build/count.py --cut FOLDER        the same count, written to sources/
Reads only this folder and the one named."""
import collections, csv, io, os, re, sys, zipfile
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
tsv = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))
dump = lambda rows: '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
# columns of the monthly file, first column is 1 (sources/census_codebook_lines.txt)
COL = {'month': (16, 17), 'year': (18, 21), 'age': (122, 123), 'sex': (129, 130), 'school': (137, 138), 'person': (161, 162), 'status': (180, 181), 'wants_job': (418, 419), 'situation': (569, 570), 'w2': (613, 622), 'w': (846, 855)}
HEAD = ['year', 'month', 'status', 'situation', 'wants_job', 'school', 'people_weight_x10000', 'people_second_weight_x10000', 'answers']
REASONS = {'0': 'not given', '1': 'ill or disabled', '2': 'retired', '3': 'taking care of home', '4': 'going to school', '5': 'could not find work', '6': 'other'}

def raw_monthly(folder):
    d = collections.defaultdict(lambda: [0, 0, 0]); c = {k: slice(a - 1, b) for k, (a, b) in COL.items()}
    for z in sorted(f for f in os.listdir(folder) if re.fullmatch(r'[a-z]{3}2[56]pub\.zip', f)):
        a = zipfile.ZipFile(f'{folder}/{z}')
        for l in a.open(next(n for n in a.namelist() if n.lower().endswith('.dat'))):
            l = l.decode('latin-1')
            if l[c['person']].strip() != '2' or l[c['sex']].strip() != '1' or not 25 <= int(l[c['age']]) <= 54: continue
            g = lambda k: l[c[k]].strip()
            ed = int(g('school')); ed = 'high school or less' if ed <= 39 else 'some college' if ed <= 42 else 'college degree'
            v = d[int(g('year')), int(g('month')), g('status'), g('situation'), g('wants_job'), ed]; v[0] += int(g('w')); v[1] += int(g('w2')); v[2] += 1
    return dump([HEAD] + [[*k, *v] for k, v in sorted(d.items())])

def raw_march(folder):
    r = csv.reader(io.TextIOWrapper(zipfile.ZipFile(f'{folder}/asecpub26csv.zip').open('pppub26.csv'), 'utf-8')); h = next(r)
    i = {k: h.index(k) for k in ('A_AGE', 'A_SEX', 'PRPERTYP', 'MARSUPWT', 'RSNNOTW', 'WORKYN')}; d = collections.defaultdict(lambda: [0, 0])
    for x in r:
        if x[i['A_SEX']] == '1' and x[i['PRPERTYP']] == '2' and 25 <= int(x[i['A_AGE']]) <= 54 and x[i['WORKYN']] == '2':
            v = d[REASONS[x[i['RSNNOTW']]]]; v[0] += float(x[i['MARSUPWT']]); v[1] += 1
    return dump([['main_reason_no_work_in_all_of_2025', 'men_25_to_54', 'answers']] + [[k, round(a / 100), n] for k, (a, n) in sorted(d.items(), key=lambda q: -q[1][0])])

CUTS = {'census_men_25_54_monthly.tsv': raw_monthly, 'census_men_25_54_no_work_in_2025.tsv': raw_march}

def series():
    """year -> months counted, men, out, looking, in work (thousands, mean of the months)"""
    d = collections.defaultdict(dict)
    for x in csv.DictReader(open(f'{S}/oecd_usa_monthly_men_25_54.csv')): d[x['TIME_PERIOD']][x['MEASURE']] = float(x['OBS_VALUE'])
    out = {}
    for y in sorted({int(m[:4]) for m in d}):
        v = [q for m, q in d.items() if m.startswith(str(y)) and len(q) == 4]; m = lambda k: sum(q[k] for q in v) / len(v)
        out[y] = len(v), m('WAP'), m('WAP') - m('LF'), m('UNE'), m('EMP')
    return out

def printed():
    """the government's own printed table B-25: year -> men 25 to 54 in the labor force, percent"""
    out = {}
    for l in read(f'{S}/erp_2026_table_b25.txt').split('\n'):
        m = re.match(r'^((?:19|20)\d\d) \D+([\d.\s]+)', l)
        if m: out[int(m[1])] = float(m[2].split()[3])
    return out

def census(y, keep=lambda r: True, w='people_weight_x10000'):
    rows = [r for r in tsv('census_men_25_54_monthly.tsv') if int(r['year']) == y]; k = len({r['month'] for r in rows})
    return sum(int(r[w]) for r in rows if keep(r)) / 1e7 / k          # thousands of men, mean month
OUT = lambda r: r['status'] in '567'
def does(r):
    if r['status'] == '6' or r['situation'] in ('1', '2'): return 'ill or disabled'
    if r['status'] == '5': return 'retired'
    return {'3': 'in school', '4': 'taking care of house or family'}.get(r['situation'], 'something else')
ACTS = ('ill or disabled', 'taking care of house or family', 'in school', 'retired', 'something else')

NAMES = dict(AUS='Australia', AUT='Austria', BEL='Belgium', CAN='Canada', CHL='Chile', COL='Colombia', CRI='Costa Rica', CZE='Czechia', DNK='Denmark', EST='Estonia', FIN='Finland', FRA='France', DEU='Germany', GRC='Greece', HUN='Hungary', ISL='Iceland', IRL='Ireland', ISR='Israel', ITA='Italy', JPN='Japan', KOR='South Korea', LVA='Latvia', LTU='Lithuania', LUX='Luxembourg', MEX='Mexico', NLD='Netherlands', NZL='New Zealand', NOR='Norway', POL='Poland', PRT='Portugal', SVK='Slovakia', SVN='Slovenia', ESP='Spain', SWE='Sweden', CHE='Switzerland', TUR='Turkey', GBR='United Kingdom', USA='United States')
def countries(y):
    v = {x['REF_AREA']: 100 - float(x['OBS_VALUE']) for x in csv.DictReader(open(f'{S}/oecd_participation_men_25_54.csv')) if x['TIME_PERIOD'] == str(y) and x['SEX'] == 'M'}
    return sorted(((v[c], NAMES[c]) for c in NAMES if c in v), reverse=True)

def tables():
    s, p, t = series(), printed(), {}
    t['1_men_25_to_54_1955_2026.tsv'] = [['year', 'months', 'men_thousands', 'no_job_not_looking_thousands', 'no_job_looking_thousands', 'no_job_not_looking_percent', 'no_job_looking_percent', 'unemployment_rate_percent', 'not_looking_percent_in_printed_table']] + [
        [y, n, f'{a:.0f}', f'{o:.0f}', f'{u:.0f}', f'{100*o/a:.2f}', f'{100*u/a:.2f}', f'{100*u/(a-o):.2f}', f'{100-p[y]:.1f}' if y in p else ''] for y, (n, a, o, u, e) in s.items()]
    rows = []
    for y in (2025, 2026):
        tot = census(y, OUT); rows += [[y, a, f'{census(y, lambda r: OUT(r) and does(r) == a):.0f}', f'{100*census(y, lambda r: OUT(r) and does(r) == a)/tot:.1f}'] for a in ACTS]
        w = census(y, lambda r: OUT(r) and r['wants_job'] == '1'); rows += [[y, 'all', f'{tot:.0f}', '100.0'], [y, 'wants a job (yes, maybe or it depends)', f'{w:.0f}', f'{100*w/tot:.1f}']]
    t['2_what_they_do.tsv'] = [['year', 'answer', 'men_thousands', 'percent_of_men_not_looking']] + rows
    t['3_by_schooling_2026.tsv'] = [['schooling', 'men_thousands', 'no_job_not_looking_thousands', 'percent']] + [[e, f'{a:.0f}', f'{o:.0f}', f'{100*o/a:.1f}'] for e in ('high school or less', 'some college', 'college degree')
        for a, o in [(census(2026, lambda r: r['school'] == e), census(2026, lambda r: OUT(r) and r['school'] == e))]]
    t['4_countries_2025.tsv'] = [['rank', 'country', 'no_job_not_looking_percent_of_men_25_to_54']] + [[k + 1, n, f'{v:.1f}'] for k, (v, n) in enumerate(countries(2025))]
    m = tsv('census_men_25_54_no_work_in_2025.tsv'); tot = sum(int(r['men_25_to_54']) for r in m)
    t['5_no_work_in_all_of_2025.tsv'] = [['main_reason', 'men', 'percent', 'answers']] + [[r['main_reason_no_work_in_all_of_2025'], r['men_25_to_54'], f"{100*int(r['men_25_to_54'])/tot:.1f}", r['answers']] for r in m]
    return {k: dump(v) for k, v in t.items()}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    s, p = series(), printed(); out = lambda y: 100 * s[y][2] / s[y][1]; look = lambda y: 100 * s[y][3] / s[y][1]
    ok('first and newest year', [min(s), max(s), s[2026][0]], [1955, 2026, 11])
    ok('share not looking 1955, 1983, 2014, 2020, 2026', [round(out(y), 1) for y in (1955, 1983, 2014, 2020, 2026)], [2.6, 6.2, 11.8, 12.1, 10.5])
    ok('share looking 1955, 1983, 2026', [round(look(y), 1) for y in (1955, 1983, 2026)], [3.1, 7.7, 3.3])
    ok('one man in how many, 1955 and 2026', [round(s[y][1] / s[y][2], 1) for y in (1955, 2026)], [38.9, 9.6])
    ok('last year with more men looking than not', max(y for y in s if s[y][3] > s[y][2]), 1983)
    ok('highest year', max(s, key=out), 2020)
    ok('every start year before 2010 gives a rise to 2026, no year from 2010 to 2025 does', [y for y in s if out(y) < out(2026)] == list(range(1955, 2010)))
    ok('in work, looking and not looking add up to all men, within 1 in 10,000', all(abs(e + u + o - a) < a / 10000 for n, a, o, u, e in s.values()))
    ok('printed government table 1980 to 2025 within 0.06 points', max(abs(out(y) - (100 - p[y])) for y in p) < .06 and len(p) == 46)
    for y in (2025, 2026):
        ok(f'{y}: raw Census files against the OECD file, men not looking, within 1 in 1,000 (the public file changes some ages for privacy)', abs(census(y, OUT) - s[y][2]) < s[y][2] / 1000); ok(f'{y}: the same with the other survey weight, within 0.15 points', abs(100 * census(y, OUT, 'people_second_weight_x10000') / census(y, w='people_second_weight_x10000') - out(y)) < .15)
    ok('not looking 2026, thousands; looking', [round(s[2026][2]), round(s[2026][3])], [6685, 2107]); ok('of 100 men with no job, not looking 2026', round(100 * s[2026][2] / (s[2026][2] + s[2026][3])), 76); ok('unemployment rate 2026', round(100 * s[2026][3] / (s[2026][1] - s[2026][2]), 1), 3.7)
    tot = census(2026, OUT); ok('what they do 2026, percent', [round(100 * census(2026, lambda r: OUT(r) and does(r) == a) / tot) for a in ACTS], [44, 17, 12, 11, 16]); ok('want a job 2026, percent', round(100 * census(2026, lambda r: OUT(r) and r['wants_job'] == '1') / tot), 16)
    e = lambda q: round(100 * census(2026, lambda r: OUT(r) and r['school'] == q) / census(2026, lambda r: r['school'] == q)); ok('high school or less, college degree 2026', [e('high school or less'), e('college degree')], [16, 5])
    c = countries(2025); ok('countries and the American rank 2025', [len(c), [n for v, n in c].index('United States') + 1], [38, 6]); d = {n: round(v) for v, n in c}; ok('Japan, Germany, Italy 2025', [d['Japan'], d['Germany'], d['Italy']], [5, 8, 11])
    flat = lambda n: ' '.join(read(f'{S}/{n}').split())
    ok('White House 2016: its sentence', 'explain relatively little of the long-run trend' in flat('white_house_2016_pages_2_to_4.txt') and '97 percent of men with a high school degree or less' in flat('white_house_2016_pages_2_to_4.txt'))
    ok('Krueger: 571 men, 47 percent', 'online panel survey of 571' in flat('krueger_2017_pain_survey.txt') and 'Fully 47 percent of NLF prime age men responded that they took pain medication on the previous day' in flat('krueger_2017_pain_survey.txt'))
    ok('Congress 2021: its words', 'has been mostly voluntary, as told by the men themselves' in flat('congress_2021_mostly_voluntary.txt'))
    if os.path.exists(f'{ROOT}/README.md'):
        for f, want in (('README.md', ('6,685,000', '10.5%', '2.6%', '798,000', '1983', '12.1%', '11.8%', '44%', '16%', '3.7%', '4.7%')), ('ALT.txt', ('10.5%', '2.6%', '3.3%', '3.1%', '1983', '6.7 million'))): ok(f + ' holds the numbers', [w for w in want if w not in read(f'{ROOT}/{f}')], [])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--check']: sys.exit(1 if check() else 0)
    if a[:1] in (['--papers'], ['--cut']) and len(a) == 2:
        bad = 0
        for n, f in CUTS.items():
            x = f(a[1])
            if a[0] == '--cut': open(f'{S}/{n}', 'w', encoding='utf-8').write(x)
            same = read(f'{S}/{n}') == x; bad += not same; print('SAME     ' if same else 'DIFFERENT', n, len(x.split('\n')) - 2, 'rows')
        sys.exit(1 if bad else 0)
    if a: sys.exit(__doc__)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
