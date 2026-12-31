#!/usr/bin/env python3
"""New York to Los Angeles, scheduled minutes, 1960 to 2026. Needs only Python.
  python3 build/count.py                  makes tables/*.tsv from sources/*.tsv
  python3 build/count.py --check          makes them again, compares, and looks for the counted numbers in README.md and ALT.txt
  python3 build/count.py --papers FOLDER  counts July again from the federal month files (zip) in FOLDER, and looks for the quoted facts in the saved pages there"""
import csv, glob, hashlib, html, io, math, os, re, statistics, sys, zipfile
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
rows = lambda n: list(csv.DictReader(open(os.path.join(S, n), encoding='utf-8'), delimiter='\t'))
hm = lambda m: '%d h %02d min' % divmod(int(m + .5), 60)
NEW = 2026

def clock(s):
    h, m = map(int, re.match(r'(\d+):(\d\d)', s).groups()); return (h % 12 + (12 if s[-1] == 'p' else 0)) * 60 + m
def minutes(r):
    """printed local times: Los Angeles is three hours behind New York, summer and winter"""
    return (clock(r['arrives_los_angeles']) - clock(r['leaves_new_york']) + 180) % 1440

def printed():
    out = []
    for r in rows('timetable_flights.tsv'): r['minutes'] = minutes(r); r['days'] = int(r['days_a_week']); out.append(r)
    return out
def weighted(v):
    return sum(r['minutes'] * r['days'] for r in v) / sum(r['days'] for r in v)

_b = []
def bts(year, month, o='JFK', d='LAX', airline=None):
    if not _b: _b.extend(rows('bts_flights.tsv'))
    k = f'{year}-{month:02d}'
    return [r for r in _b if r['day'][:7] == k and r['from'] == o and r['to'] == d and (airline is None or r['airline'] == airline)]
def sched(v): return statistics.mean(int(r['scheduled_minutes']) for r in v)

def line():
    """year -> (source, airlines, flights, mean minutes, shortest, longest): the line of the card"""
    out = {}; g = defaultdict(list)
    for r in printed():
        if r['on_the_chart'] == 'yes': g[int(r['took_effect'][:4])].append(r)
    for y, v in g.items():
        a = ', '.join(dict.fromkeys(r['airline'] for r in v)); m = [r['minutes'] for r in v]
        out[y] = 'printed timetable', a, sum(r['days'] for r in v), weighted(v), min(m), max(m)
    for y in range(1988, NEW + 1):
        v = bts(y, 7); m = [int(r['scheduled_minutes']) for r in v]
        out[y] = 'federal data, July', ', '.join(sorted({r['airline'] for r in v})), len(v), statistics.mean(m), min(m), max(m)
    return dict(sorted(out.items()))

def pairs():
    g = defaultdict(list); out = []
    for r in printed(): g[r['took_effect'], r['issue'], r['airline']].append(r)
    for (day, i, a), v in sorted(g.items()):
        m = int(day[5:7]); y = NEW - 1 if m == 12 else NEW; out.append((day, a, len(v), weighted(v), f'{y}-{m:02d}', sched(bts(y, m))))
    return out

def parts():
    out = []
    for y in range(1995, NEW + 1):
        v = [r for r in bts(y, 7) if r['actual_minutes']]; f = lambda c: statistics.mean(int(r[c]) for r in v)
        out.append((y, sched(bts(y, 7)), len(v), f('actual_minutes'), f('taxi_out'), f('in_the_air'), f('taxi_in')))
    return out

def miles(a, b):
    (p, l), (q, k) = [[math.radians(x) for x in v] for v in (a, b)]
    return 3958.8 * 2 * math.asin(math.sqrt(math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin((k - l) / 2) ** 2))
JFK, LAX, LHR = (40.6398, -73.7789), (33.9425, -118.4081), (51.4775, -0.4614)
CONCORDE = [('London', 'New York', '11:15', '10:10', -5), ('London', 'New York', '9:30', '8:25', -5), ('New York', 'London', '12:15', '21:00', 5), ('New York', 'London', '10:15', '19:00', 5)]
def concorde():
    f = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
    return [(o, d, a, b, f(b) - f(a) - 60 * z) for o, d, a, b, z in CONCORDE]

def tables():
    L = line(); t = {}
    t['1_scheduled_minutes_by_year.tsv'] = [['year', 'source', 'airlines', 'flights_counted', 'mean_scheduled_minutes', 'hours_and_minutes', 'shortest', 'longest', f'minutes_less_than_{NEW}']] + [
        [y, s, a, n, f'{m:.1f}', hm(m), lo, hi, f'{L[NEW][3] - m:.1f}'] for y, (s, a, n, m, lo, hi) in L.items()]
    t['2_same_month_then_and_now.tsv'] = [['timetable_took_effect', 'airline', 'flights', 'mean_scheduled_minutes', 'same_month', 'mean_scheduled_minutes_in_it', 'minutes_longer']] + [
        [d, a, n, f'{m:.1f}', k, f'{q:.1f}', f'{q - m:.1f}'] for d, a, n, m, k, q in pairs()]
    t['3_where_the_minutes_are_july.tsv'] = [['year', 'scheduled', 'flights_flown', 'actual_gate_to_gate', 'taxi_out', 'in_the_air', 'taxi_in', 'both_taxis', 'scheduled_less_actual']] + [
        [y, f'{s:.1f}', n, *(f'{x:.1f}' for x in (a, o, w, i, o + i, s - a))] for y, s, n, a, o, w, i in parts()]
    v = bts(NEW, 7); e = [('aa6708', 'LAX', 'JFK', x) for x in (295, 300, 300, 294, 284, 284)]
    t['4_other_ways_to_count.tsv'] = [['what', 'mean_scheduled_minutes', 'hours_and_minutes', 'flights']] + [[w, f'{m:.1f}', hm(m), n] for w, m, n in (
        ('July 2026, all airlines', sched(v), len(v)), ('July 2026, the middle flight', statistics.median(int(r['scheduled_minutes']) for r in v), len(v)),
        ('July 2026, American only', sched(bts(NEW, 7, airline='AA')), len(bts(NEW, 7, airline='AA'))), ('August 2026, all airlines', sched(bts(NEW, 8)), len(bts(NEW, 8))), ('August 2026, American only', sched(bts(NEW, 8, airline='AA')), len(bts(NEW, 8, airline='AA'))),
        ('Los Angeles to Kennedy, August 1967, American (printed)', statistics.mean(x[3] for x in e), len(e)), ('Los Angeles to Kennedy, July 1988', sched(bts(1988, 7, 'LAX', 'JFK')), len(bts(1988, 7, 'LAX', 'JFK'))), ('Los Angeles to Kennedy, July 2026', sched(bts(NEW, 7, 'LAX', 'JFK')), len(bts(NEW, 7, 'LAX', 'JFK'))),
        ('Newark to Los Angeles, July 1988', sched(bts(1988, 7, 'EWR')), len(bts(1988, 7, 'EWR'))), ('Newark to Los Angeles, July 2026', sched(bts(NEW, 7, 'EWR')), len(bts(NEW, 7, 'EWR'))))]
    d, k = miles(JFK, LHR), miles(JFK, LAX)
    t['5_concorde_january_1980.tsv'] = [['from', 'to', 'leaves', 'arrives', 'scheduled_minutes', 'hours_and_minutes', 'miles', 'miles_an_hour_gate_to_gate', 'minutes_for_new_york_to_los_angeles_at_that_pace']] + [
        [o, q, a, b, m, hm(m), f'{d:.0f}', f'{d / m * 60:.0f}', f'{k / d * m:.0f}'] for o, q, a, b, m in concorde()]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in t.items()}

def said():
    """the lines of README.md and ALT.txt that carry the counted numbers"""
    L = line(); m = lambda y: L[y][3]; n = L[NEW]; P = {p[0]: p for p in parts()}; a, b = P[1995], P[NEW]
    aa = sched(bts(NEW, 8, airline='AA')); v = [r for y in (1995, NEW) for r in bts(y, 7) if r['actual_minutes']]; gap = lambda y: statistics.mean(int(r['scheduled_minutes']) - int(r['actual_minutes']) for r in v if r['day'][:4] == str(y))
    head = [f'In August 1967 American\'s nonstops from New York (Kennedy) to Los Angeles averaged {hm(m(1967))} on the schedule. In July 2026 the average of the three airlines that report the route was {hm(n[3])}. That is {n[3] - m(1967):.0f} minutes longer ({m(1967):.1f} and {n[3]:.1f} minutes).',
            f'The line does not hang on 1967. From April 1960 the difference is {n[3] - m(1960):.0f} minutes, from 1962 it is {n[3] - m(1962):.0f}, from 1972 it is {n[3] - m(1972):.0f}, from 1982 it is {n[3] - m(1982):.0f} and from 1988 it is {n[3] - m(1988):.0f}. The longest July was 2018, at {hm(m(2018))}.',
            f'Month and airline held the same, it is {aa - m(1967):.0f} minutes, too: American in August 1967 against American in August 2026 ({hm(aa)}, {aa:.1f} minutes).']
    tab = [f'| {y} | {L[y][1]} | {L[y][0]} | {L[y][2]} | {hm(m(y))} | {"" if y == NEW else f"{n[3] - m(y):.0f}"} |' for y in (1960, 1961, 1962, 1963, 1965, 1967, 1968, 1972, 1976, 1981, 1982, 1988, 1995, 2005, 2018, NEW)]
    why = [f'| {w} | {x:.1f} | {y:.1f} | {y - x:+.1f} |' for w, x, y in (('Scheduled', a[1], b[1]), ('Flown, gate to gate', a[3], b[3]), ('In the air', a[5], b[5]), ('Taxiing, both ends', a[4] + a[6], b[4] + b[6]), ('Average schedule minus average actual time', a[1] - a[3], b[1] - b[3]))]
    why += [f'The first line counts every scheduled flight, the three under it only the completed ones. On completed flights alone the last line is {gap(1995):.1f} and {gap(NEW):.1f}.']
    sst = concorde()[0][4]; d = n[3] - sst; mi = [round(miles(JFK, x)) for x in (LHR, LAX)]
    fast = [f'The way to New York was scheduled {int(d + .5) // 60} hours {int(d + .5) % 60} minutes shorter than the average from Kennedy to Los Angeles in July 2026.', f'By the same great-circle calculation, Heathrow to Kennedy is {mi[0]:,} miles and Kennedy to Los Angeles is {mi[1]:,}.']
    alt = [f'It starts at {hm(m(1960))} in 1960, drops to {hm(m(1967))} in 1967, reaches {hm(m(2018))} in 2018 and ends at {hm(n[3])} in 2026.']
    return head, tab, why, fast, alt

def check():
    bad = 0
    def ok(what, good):
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what)
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    R, A = read(f'{ROOT}/README.md').split('\n'), read(f'{ROOT}/ALT.txt'); head, tab, why, fast, alt = said()
    for i, s in enumerate(head): ok(f'README, first lines, sentence {i + 1}', s in R[:9])
    ok('README, table of years', [l for l in R if re.match(r'\| (19|20)\d\d \|', l)] == tab); ok('README, table of parts', all(s in R for s in why)); ok('README, Concorde, two sentences', all(any(s in l for l in R) for s in fast)); ok('ALT.txt', alt[0] in A)
    L = line(); ok('every printed April to August timetable on the card is shorter than July 2026', all(v[3] < L[NEW][3] for y, v in L.items() if y < 1988)); ok('every old timetable is shorter than the same month now', all(q > m for _, _, _, m, _, q in pairs()))
    ok('all 39 Julys from 1988 to 2026 are there', all(y in L and L[y][2] > 300 for y in range(1988, NEW + 1)))
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

FACTS = [('fr19730328.txt', 'effective April 27, 1973'), ('ecfr_91_817.htm', 'true flight Mach number greater than 1 except in compliance'), ('faa_proposal_2026-13440.htm', 'does not exceed 0.11 pound per square foot'),
    ('s1759_enrolled.txt', 'Not later than 2 years after the date of enactment'), ('white_house_list_20261230.htm', 'Supersonic Aviation Modernization Act'), ('inspector_general_1999.txt', '1,544 of 2,115 domestic routes'),
    ('fuel_study_2023.txt', "a high cost per seat-mile reduces an aircraft\u2019s flying speed"), ('guinness.htm', '2 hrs 52 mins 59 secs')]
def papers(folder):
    bad = 0; L = line(); seen = 0
    for z in sorted(glob.glob(os.path.join(folder, '**', '*.zip'), recursive=True)):
        q = re.search(r'(\d{4})_7\.zip$', z)
        if not q: continue
        y = int(q[1]); n = s = 0
        with zipfile.ZipFile(z) as f, f.open(next(x for x in f.namelist() if x.lower().endswith('.csv'))) as h:
            c = csv.reader(io.TextIOWrapper(h, encoding='latin-1')); k = {re.sub('[^a-z]', '', x.lower()): i for i, x in enumerate(next(c))}; o, d, e = k['origin'], k['dest'], k['crselapsedtime']
            for r in c:
                if len(r) > e and r[o] == 'JFK' and r[d] == 'LAX' and r[e]: n += 1; s += float(r[e])
        good = n == L[y][2] and abs(s / n - L[y][3]) < 1e-9; bad += not good; seen += 1; print('OK  ' if good else 'BAD ', os.path.basename(z), n, 'flights', f'{s / n:.1f}', 'minutes')
    squeeze = lambda s: ' '.join(html.unescape(re.sub('<[^>]+>', ' ', s)).replace('\xad\n', '').split())
    for f, w in FACTS:
        p = glob.glob(os.path.join(folder, '**', f), recursive=True); good = bool(p) and w in squeeze(read(p[0])); bad += not good; print('OK  ' if good else 'BAD ', f, '|', w)
    if not seen: bad += 1; print('BAD  no month file in the folder')
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    for block in said(): print('\n'.join(block) + '\n')
