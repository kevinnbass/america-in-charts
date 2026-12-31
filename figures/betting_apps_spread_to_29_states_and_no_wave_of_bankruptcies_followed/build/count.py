#!/usr/bin/env python3
"""Personal bankruptcies in States with and without sports betting on the phone: makes the tables from the saved official files.
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           makes the tables again, compares them, tests the main numbers a second way and compares the counted lines of README.md and LIMITS.md and all of ALT.txt
  python3 build/count.py --papers FOLDER   compares FOLDER's saved files with the checksums in sources.tsv and adds the court cases up again from the federal case files
Needs only Python 3. Reads only this folder (and FOLDER)."""
import csv, glob, hashlib, math, os, random, re, sys, zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8').read()
tsv = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))
NAMES = dict(x.split('=') for x in 'AL=Alabama|AK=Alaska|AZ=Arizona|AR=Arkansas|CA=California|CO=Colorado|CT=Connecticut|DE=Delaware|FL=Florida|GA=Georgia|HI=Hawaii|ID=Idaho|IL=Illinois|IN=Indiana|IA=Iowa|KS=Kansas|KY=Kentucky|LA=Louisiana|ME=Maine|MD=Maryland|MA=Massachusetts|MI=Michigan|MN=Minnesota|MS=Mississippi|MO=Missouri|MT=Montana|NE=Nebraska|NV=Nevada|NH=New Hampshire|NJ=New Jersey|NM=New Mexico|NY=New York|NC=North Carolina|ND=North Dakota|OH=Ohio|OK=Oklahoma|OR=Oregon|PA=Pennsylvania|RI=Rhode Island|SC=South Carolina|SD=South Dakota|TN=Tennessee|TX=Texas|UT=Utah|VT=Vermont|VA=Virginia|WA=Washington|WV=West Virginia|WI=Wisconsin|WY=Wyoming'.split('|'))
CASINO = 'NJ PA MI WV CT DE RI'.split()                          # States that also allow online casinos
Q = [(y, q) for y in range(2008, 2027) for q in (1, 2, 3, 4) if (y, q) <= (2026, 3)]
AT = {k: i for i, k in enumerate(Q)}
BEFORE, NOW, LOW = AT[2018, 2], AT[2026, 3], AT[2022, 2]         # last quarter of each twelve months
NEW = {(2025, 4): '1231.2025', (2026, 1): '0331.2026', (2026, 2): '0630.2026', (2026, 3): '0930.2026'}

def sheet(path):
    n = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z = zipfile.ZipFile(path)
    ss = [''.join(t.text or '' for t in si.iter(n + 't')) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]; out = []
    for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(n + 'row'):
        d = {}
        for c in r.iter(n + 'c'):
            v = c.find(n + 'v')
            if v is not None: d[re.match('[A-Z]+', c.get('r')).group()] = ss[int(v.text)] if c.get('t') == 's' else v.text
        out.append(d)
    return out

def court(period, three=True):
    """table F-2: district -> nonbusiness cases, all chapters (column L)"""
    out = {}
    for r in sheet(f"{S}/bf_f2{'.3' if three else ''}_{period}.xlsx"):
        k = r.get('A', '').strip().rstrip(' ²')
        if (k == 'Total' or re.fullmatch(r'[A-Z]{2,3}(,[A-Z])?', k)) and re.fullmatch(r'\d+', r.get('L', '')): out[k] = int(r['L'])
    return out

def load():
    f = defaultdict(int)
    for r in tsv('fjc_nonbusiness_filings_by_district.tsv'): f[r['district'].split(',')[0], int(r['year']), int(r['quarter'])] += int(r['nonbusiness_cases_filed'])
    for k, p in NEW.items():
        for d, n in court(p).items():
            if d != 'Total': f[d.split(',')[0], *k] += n
    pop = {}
    for fn, ys in (('nst-est2020-alldata.csv', range(2010, 2020)), ('NST-EST2026-ALLDATA.csv', range(2020, 2027))):
        for r in csv.DictReader(open(f'{S}/{fn}', encoding='latin-1')):
            for y in ys: pop[r['NAME'], y] = int(r[f'POPESTIMATE{y}'])
    return {s: [f[s, *k] for k in Q] for s in NAMES}, {s: [pop[NAMES[s], max(y, 2010)] for y, _ in Q] for s in NAMES}

F, P = load(); START = {r['state']: r['first_month_of_phone_betting'] for r in tsv('launch_dates.tsv')}
ON = {s: AT[int(d[:4]), (int(d[5:]) + 2) // 3] for s, d in START.items() if s in NAMES}
WITH = sorted(s for s in ON if s not in ('NV', 'MO')); WITHOUT = sorted(s for s in NAMES if s not in ON)
EARLY = [s for s in WITH if START[s] < '2022']; LATER = [s for s in WITH if START[s] >= '2022']
def cases(g, i): return sum(sum(F[s][i - 3:i + 1]) for s in g)              # twelve months that end with quarter i
def people(g, i): return sum(sum(P[s][i - 3:i + 1]) for s in g) / 4
def rate(g, i): return 1e5 * cases(g, i) / people(g, i)
def change(g, a=BEFORE, b=NOW): return 100 * (rate(g, b) / rate(g, a) - 1)
def median(x): x = sorted(x); n = len(x); return (x[(n - 1) // 2] + x[n // 2]) / 2

# ---- around the start: each State against its own last year before phone betting, minus the same years in the States without it
LOG = {s: [math.log(1e5 * F[s][i] / P[s][i]) for i in range(len(Q))] for s in NAMES}
def step(s, start, k): return sum(LOG[s][start + 4 * k:start + 4 * k + 4]) / 4 - sum(LOG[s][start - 4:start]) / 4
def around(ks, treated=WITH, control=WITHOUT, weighted=False, end=NOW, draws=1000, shift=0):
    size = {s: P[s][BEFORE] if weighted else 1 for s in NAMES}; own, ctl, n = {}, {}, {}
    for s in treated:
        a = ON[s] - shift; kk = [k for k in ks if a + 4 * k >= 0 and a + 4 * k + 3 <= end]
        if kk: n[s] = len(kk); own[s] = sum(step(s, a, k) for k in kk); ctl[s] = {c: sum(step(c, a, k) for k in kk) for c in control}
    def est(ts, cs):
        w = sum(size[c] for c in cs); num = sum(size[s] * (own[s] - sum(size[c] * ctl[s][c] for c in cs) / w) for s in ts); return num / sum(size[s] * n[s] for s in ts)
    R = random.Random(20261230); ts = sorted(own); b = sorted(est(R.choices(ts, k=len(ts)), R.choices(control, k=len(control))) for _ in range(draws)); p = lambda v: 100 * (math.exp(v) - 1)
    return p(est(ts, control)), p(b[int(.025 * draws)]), p(b[int(.975 * draws) - 1]), len(ts)

def tables():
    t = {}; f1 = lambda v: f'{v:.1f}'
    t['1_bankruptcies_with_and_without_2008_2026.tsv'] = [['twelve_months_to', 'cases_29_states_with', 'people_with', 'per_100000_with', 'cases_19_states_without', 'people_without', 'per_100000_without', 'per_100000_16_early_states', 'per_100000_13_later_states']] + [
        [f'{Q[i][0]}-{3 * Q[i][1]:02d}', cases(WITH, i), round(people(WITH, i)), f1(rate(WITH, i)), cases(WITHOUT, i), round(people(WITHOUT, i)), f1(rate(WITHOUT, i)), f1(rate(EARLY, i)), f1(rate(LATER, i))] for i in range(3, len(Q))]
    t['2_by_state.tsv'] = [['state', 'phone_betting_since', 'group', 'cases_year_to_june_2018', 'cases_year_to_sept_2026', 'per_100000_2018', 'per_100000_2026', 'change_percent']] + [
        [NAMES[s], START.get(s, ''), 'with' if s in WITH else 'without' if s in WITHOUT else 'left out', cases([s], BEFORE), cases([s], NOW), f1(rate([s], BEFORE)), f1(rate([s], NOW)), f1(change([s]))] for s in sorted(NAMES)]
    e = [['year_counted_from_the_start', 'states', 'difference_percent_each_state_alike', 'low_95', 'high_95', 'difference_percent_by_people', 'low_95', 'high_95']]
    for n, ks in [(str(k), [k]) for k in (-6, -5, -4, -3, -2, 0, 1, 2, 3, 4, 5, 6)] + [('all years after', range(0, 8)), ('fourth year and later', range(3, 8))]:
        a, b = around(ks), around(ks, weighted=True); e.append([n, a[3], *map(f1, a[:3]), *map(f1, b[:3])])
    t['3_around_the_start.tsv'] = e
    no = lambda *x: [s for s in WITHOUT if s not in x]; w2 = [s for s in WITH if s not in CASINO]; d24 = AT[2024, 4]; b19 = AT[2019, 4]
    o = [['way_of_counting', 'change_with_percent', 'change_without_percent']]
    for n, a, b, i, j in (('the card', WITH, WITHOUT, BEFORE, NOW), ('from the low of 2022', WITH, WITHOUT, LOW, NOW), ('without Texas', WITH, no('TX'), BEFORE, NOW), ('without Texas and California', WITH, no('TX', 'CA'), BEFORE, NOW),
        ('without States that have online casinos', w2, WITHOUT, BEFORE, NOW), ('16 States that began 2018 to 2021', EARLY, WITHOUT, BEFORE, NOW), ('13 States that began 2022 to 2024', LATER, WITHOUT, BEFORE, NOW), ('13 later States, from the low of 2022', LATER, WITHOUT, LOW, NOW),
        ('16 early States, from the low of 2022', EARLY, WITHOUT, LOW, NOW), ('from the low of 2022, without Texas and California', WITH, no('TX', 'CA'), LOW, NOW), ('only to December 2024', WITH, WITHOUT, BEFORE, d24), ('from 2019', WITH, WITHOUT, b19, NOW)):
        o.append([n, f1(change(a, i, j)), f1(change(b, i, j))])
    o.append(['the State in the middle (median)', f1(median([change([s]) for s in WITH])), f1(median([change([s]) for s in WITHOUT]))])
    for y in range(2012, 2023): i = AT[y, 4]; o.append([f'from the year {y}', f1(change(WITH, i)), f1(change(WITHOUT, i))])
    t['4_other_ways_of_counting.tsv'] = o
    v = [['test', 'states', 'difference_percent', 'low_95', 'high_95']]; post, late = range(0, 8), range(3, 8)
    for n, ks, kw in (('16 early States, all years after', post, dict(treated=EARLY)), ('13 later States, all years after', post, dict(treated=LATER)), ('13 later States, fourth year', late, dict(treated=LATER)), ('without online-casino States, all years after', post, dict(treated=w2)), ('without online-casino States, fourth year and later', late, dict(treated=w2)),
        ('only to December 2024, all years after', post, dict(end=d24)), ('compared only with States that have no legal sports betting at all', post, dict(control='AL AK CA GA HI ID MN OK SC TX UT'.split())), ('a false start four years early', range(0, 4), dict(shift=16))):
        r = around(ks, **kw); v.append([n, r[3], *map(f1, r[:3])])
    t['5_harder_tests.tsv'] = v
    tx = [r for r in tsv('census_sports_betting_tax.tsv') if r['state'] == 'United States']
    t['6_betting_tax_2021_2026.tsv'] = [['year', 'quarter', 'million_dollars_all_states']] + [[r['year'], r['quarter'], f"{int(r['thousand_dollars']) / 1000:.1f}"] for r in tx]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in x) + '\n' for k, x in t.items()}

HEAD_NOTE = 'Twelve months to June 2018, the last quarter before the first State started, against twelve months to September 2026.'
def head():
    """the first lines of README.md: every number in them comes from the count"""
    n = lambda v: f'{v:,.0f}'; row = lambda s, g: f'| {s} | {n(cases(g, BEFORE))} | {n(rate(g, BEFORE))} | {n(cases(g, NOW))} | {n(rate(g, NOW))} | {n(change(g))}% |'
    a = around(range(0, 8))
    return f"""# Betting apps spread to {len(WITH)} States and no wave of bankruptcies followed

Personal bankruptcy filings per person are down {-change(WITH):.0f}% since 2018 in the {len(WITH)} States that let in sports betting apps. In the {len(WITHOUT)} States without the apps they are down {-change(WITHOUT):.0f}%.

From the low of June 2022 they climbed {change(WITH, LOW):.0f}% with the apps and {change(WITHOUT, LOW):.0f}% without. Without Texas and California the two groups moved alike: down {-change(WITH):.0f}% and {-change([s for s in WITHOUT if s not in ('TX', 'CA')]):.0f}% since 2018.

![Personal bankruptcy filings per 100,000 people, 2008 to September 2026, in States with and without betting apps](CARD.png)

| States | Filings, year to June 2018 | Per 100,000 people | Filings, year to Sept. 2026 | Per 100,000 people | Change per person |
|---|---:|---:|---:|---:|---:|
{row(f'{len(WITH)} with betting apps', WITH)}
{row(f'{len(WITHOUT)} without', WITHOUT)}

{HEAD_NOTE}

Counted from each State's own start and against the States without apps, filings were {-a[0]:.1f}% lower in the years after (95% range {a[1]:.0f}% to {a[2]:+.0f}%). That range includes zero and leaves out a rise of 25%.
"""
def said():
    """sentences further down in README.md and in LIMITS.md, with the numbers of the count"""
    pc = lambda v: f'{v:+.0f}%'; no = [s for s in WITHOUT if s not in ('TX', 'CA')]; l = around(range(3, 8), treated=LATER); la = around(range(0, 8), treated=LATER)
    hand = sum(n for p in NEW.values() for d, n in court(p).items() if d.split(',')[0] in WITH); a, a4 = around(range(0, 8)), around(range(3, 8)); aw = around(range(0, 8), weighted=True)
    nc = around(range(0, 8), treated=[s for s in WITH if s not in CASINO]); f = around(range(0, 4), shift=16); d24 = AT[2024, 4]
    tx = {(r['year'], r['quarter']): int(r['thousand_dollars']) / 1000 for r in tsv('census_sports_betting_tax.tsv') if r['state'] == 'United States'}
    rg = lambda x: f'range {pc(x[1])} to {pc(x[2])}'; r2 = lambda x: f'({pc(x[1])} to {pc(x[2])})'
    return {'README.md': [f'They total {hand:,}.', f'Five of them have a full fourth year. Their change relative to the comparison group was {l[0]:+.1f}% ({rg(l)}).',
        f'Without Texas and California it is {-change(WITH):.0f}% and {-change(no):.0f}%, and from the low of June 2022 the States with the apps rose {change(WITH, LOW):.0f}%, the others {change(no, LOW):.0f}%.',
        f"The Census Bureau's count of sports betting taxes starts with July to September 2021: ${tx['2021', '3']:.0f} million, racing pools included. For the same months of 2026 it was ${tx['2026', '3']:.0f} million.", f'October to December 2025, ${tx["2025", "4"]:,.0f} million',
        f'| {-a[0]:.1f}% lower with the apps ({rg(a)}) |'],
     'LIMITS.md': [f'All years after the start: {a[0]:.1f}% {r2(a)}. Fourth year and later: {a4[0]:.1f}% {r2(a4)}, on {a4[3]} States. By people instead of States: {aw[0]:.1f}% {r2(aw)}. Without the seven States that also have online casinos: {nc[0]:.1f}% {r2(nc)}.',
        f'false start four years early gives {f[0]:.1f}% ({rg(f)})', f'{la[0]:+.1f}% {r2(la)} for all years after, {l[0]:+.1f}% {r2(l)} in the fourth year, on five States',
        f"Without Texas the others are down {-change([s for s in WITHOUT if s != 'TX']):.0f}%, without both {-change(no):.0f}%.", f'down {-change(WITH, BEFORE, d24):.0f}% with the apps, {-change(WITHOUT, BEFORE, d24):.0f}% without',
        f"add up to {sum(court(p)['Total'] for p in NEW.values()):,}, the twelve-month table says {court('0930.2026', False)['Total']:,}"]}
def alt():
    r = lambda g, i: f'{rate(g, i):.0f}'; top = lambda g: max(rate(g, i) for i in range(3, len(Q)))
    return f"""Line chart titled "Betting apps spread to {len(WITH)} States. No wave of bankruptcies followed." It shows personal bankruptcy filings a year per 100,000 people from 2008 to September 2026, in {len(WITH)} States with sports betting apps and {len(WITHOUT)} States without them. Both lines peak in 2010 at {top(WITH):.0f} and {top(WITHOUT):.0f}, marked "The wave after the 2008 crash", and fall for years. A vertical line marks August 2018, when the apps start to spread. In the year to June 2018 the States with the apps stand at {r(WITH, BEFORE)}, the others at {r(WITHOUT, BEFORE)}. Both drop in 2020, reach a low in 2022 and rise again, to {r(WITH, NOW)} with the apps and {r(WITHOUT, NOW)} without them. Under the chart: down {-change(WITH):.0f}% with the apps, down {-change(WITHOUT):.0f}% without them. Sources: Federal Judicial Center, U.S. Courts table F-2, Census Bureau, New York Fed.
"""

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    ok('README.md begins with the counted lines', read(f'{ROOT}/README.md').startswith(head())); ok('ALT.txt is the counted text', read(f'{ROOT}/ALT.txt') == alt())
    for n, x in said().items(): ok(f'{n}: {len(x)} counted sentences stand in it', [s for s in x if s not in ' '.join(read(f'{ROOT}/{n}').split())], [])
    seen = {r['district'].split(',')[0] for r in tsv('fjc_nonbusiness_filings_by_district.tsv')} | {d.split(',')[0] for p in NEW.values() for d in court(p)}; ok('courts outside the 50 States stand apart', sorted(seen - set(NAMES)), ['DC', 'GU', 'NMI', 'PR', 'Total', 'VI'])
    ok('States with, without, left out', (len(WITH), len(WITHOUT), sorted(set(NAMES) - set(WITH) - set(WITHOUT))), (29, 19, ['MO', 'NV'])); ok('16 early and 13 later', (len(EARLY), len(LATER)), (16, 13))
    # a second way: the courts' own printed tables
    q = court('0930.2025'); mine = defaultdict(int)
    for r in tsv('fjc_nonbusiness_filings_by_district.tsv'):
        if (r['year'], r['quarter']) == ('2025', '3'): mine[r['district'].split(',')[0]] += int(r['nonbusiness_cases_filed'])
    theirs = defaultdict(int)
    for d, n in q.items():
        if d != 'Total': theirs[d.split(',')[0]] += n
    ok('summer 2025: case files and table F-2 within 1.5% for every State', max(abs(mine[s] / theirs[s] - 1) for s in NAMES) < .015); ok('summer 2025: whole country within 0.3%', abs(sum(mine.values()) / q['Total'] - 1) < .003)
    y = court('0930.2026', False); four = sum(court(p)['Total'] for p in NEW.values()); ok('the four quarters to September 2026 within 0.5% of the twelve-month table', abs(four / y['Total'] - 1) < .005)
    y12 = defaultdict(int)
    for d, n in y.items():
        if d != 'Total': y12[d.split(',')[0]] += n
    g = lambda gg: 1e5 * sum(y12[s] for s in gg) / people(gg, NOW); ok('2026 rates again from the twelve-month table, within 0.5', abs(g(WITH) - rate(WITH, NOW)) < .5 and abs(g(WITHOUT) - rate(WITHOUT, NOW)) < .5)
    old = defaultdict(int)
    for r in sheet(f'{S}/bf_f2_0630.2018.xlsx'):
        k = re.sub(r'[^A-Z,]', '', r.get('A', ''))
        if re.fullmatch(r'[A-Z]{2,3}(,[A-Z])?', k) and r.get('L', '').isdigit(): old[k.split(',')[0]] += int(r['L'])
    h = lambda gg: 1e5 * sum(old[s] for s in gg) / people(gg, BEFORE); ok('2018 rates again from the printed table of June 30, 2018, within 1', abs(h(WITH) - rate(WITH, BEFORE)) < 1 and abs(h(WITHOUT) - rate(WITHOUT, BEFORE)) < 1)
    two = [100 * (g(x) / h(x) - 1) for x in (WITH, WITHOUT)]; ok('the same two changes stand in LIMITS.md', f'the changes are {two[0]:.1f}% and {two[1]:.1f}%; the card\'s count gives {change(WITH):.1f}% and {change(WITHOUT):.1f}%' in read(f'{ROOT}/LIMITS.md')); ok(f'the two changes again from printed tables only, within 0.3 points: {two[0]:.2f} {two[1]:.2f}', abs(two[0] - change(WITH)) < .3 and abs(two[1] - change(WITHOUT)) < .3)
    ok('districts add up to the printed total', all(sum(n for d, n in court(p).items() if d != 'Total') == court(p)['Total'] for p in NEW.values()))
    fed = read(f'{S}/excerpt_new_york_fed.txt'); mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    miss = [s for s, d in START.items() if s != 'DC' and not re.search(rf"(?<!West ){NAMES[s]}\S*\s+{mon[int(d[5:]) - 1]} {d[:4]}", fed)]; ok('start months stand in the New York Fed table', miss, [])
    j = read(f'{S}/excerpt_jpmorgan_studies.txt'); ok('J.P. Morgan lines', all(re.search(x, j) for x in (r'0\.04% +0\.05% +\+25%', r'\$153 +\$7 +-96%', r'\$393 +\$313 +-21%', r'\$4,895 +\$5,077 +\+4%', 'top decile of accounts', 'without the online-casino states', 'bankruptcy and collections are no longer significant')))
    ok('New York Fed lines', all(x in ' '.join(fed.split()) for x in ('Bankruptcy and foreclosure do not rise in any age group', '0.36***', '0.74***', '10.34', '13.91', 'Direct effect –0.06 –0.13 –0.07 0.07')))
    tx = {(r['year'], r['quarter']): int(r['thousand_dollars']) for r in tsv('census_sports_betting_tax.tsv') if r['state'] == 'United States'}; ok('betting tax, summer 2021 and summer 2026, million dollars', (round(tx['2021', '3'] / 1000), round(tx['2026', '3'] / 1000)), (188, 893))
    st = defaultdict(int)
    for r in tsv('census_sports_betting_tax.tsv'):
        if r['state'] in NAMES.values() and r['thousand_dollars'].isdigit(): st[r['year'], r['quarter']] += int(r['thousand_dollars'])
    ok('the States add up to the national betting tax, every quarter', max(abs(st[k] - tx[k]) for k in tx) <= 60)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(folder):
    bad = n = 0
    for r in tsv('../sources.tsv'):
        p = os.path.join(folder, r['file_in_papers'])
        if r['file_in_papers']: n += 1; good = os.path.exists(p) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == r['sha256']; bad += not good; (good or print('BAD  not the saved file:', r['file_in_papers']))
    print(n, 'saved files compared,', bad, 'differ'); s = defaultdict(int); fl = glob.glob(os.path.join(folder, 'fjc_idb', '*.tsv')); code = {}
    for f in fl:
        for r in csv.reader(open(f), delimiter='\t'):                     # file, snapshot, month, district code, county state, kind of debt, chapter, cases, different case keys
            if r[5] == 'c' and r[2] and r[1].endswith('-09-30') and int(r[1][:4]) == int(r[2][:4]) + (int(r[2][5:]) >= 10): s[int(r[2][:4]), (int(r[2][5:]) + 2) // 3] += int(r[7])
    m = defaultdict(int)
    for r in tsv('fjc_nonbusiness_filings_by_district.tsv'): m[int(r['year']), int(r['quarter'])] += int(r['nonbusiness_cases_filed'])
    d = [k for k in m if s[k] != m[k]]; print('federal case files added up again, quarters that differ:', d); return bad + len(d) + (not fl)

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    open(f'{ROOT}/ALT.txt', 'w', encoding='utf-8').write(alt()); print(head())
