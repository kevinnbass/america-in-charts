#!/usr/bin/env python3
"""The pay gap is 3 cents without children and 27 cents with them: every number of this page.
  python3 build/count.py                   writes tables/*.tsv from sources/*.tsv
  python3 build/count.py --check           makes the tables again, compares them and tests the main numbers
  python3 build/count.py --papers FOLDER   counts sources/pay_counts_*.tsv again from the Census files in FOLDER (names: sources.tsv)
Needs nothing but Python. Parent: a child of one's own under 18 lives in the home. Full time: 35 hours a week or more, 50 weeks or more.
Middle pay: the median, found inside steps of $2,500 as the Census Bureau does it."""
import csv, io, os, re, sys, zipfile
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
GROUPS = [(1, 0), (2, 0), (1, 1), (2, 1)]                                 # men and women without, men and women with children
OLD = dict(h=(2, 5), line=(9, 2), par=(11, 2), age=(15, 2), sp=(18, 2), sex=(20, 1), ed=(22, 2), w=(66, 8), ft=(198, 1), pay=(448, 8))
NEW = dict(h=(2, 5), line=(11, 2), par=(13, 2), age=(19, 2), sp=(22, 2), sex=(24, 1), ed=(25, 2), w=(155, 8), ft=(277, 1), pay=(588, 8))
CSV = dict(h='PH_SEQ', line='A_LINENO', p1='PEPAR1', p2='PEPAR2', age='A_AGE', sex='A_SEX', ed='A_HGA', w='MARSUPWT', ft='WEWKRS', pay='PEARNVAL')

def people(path):
    """one survey file -> households, each a list of people"""
    z = zipfile.ZipFile(path); year = int(re.search(r'\d{4}', os.path.basename(path))[0]); home, last = [], None
    if year >= 2019:
        n = next(x for x in z.namelist() if os.path.basename(x).startswith('pppub')); r = csv.reader(io.TextIOWrapper(z.open(n))); head = next(r); ix = [(k, head.index(v)) for k, v in CSV.items()]
        rows = ({k: int(float(q[i])) for k, i in ix} for q in r)
    else:
        n = max(z.infolist(), key=lambda i: i.file_size).filename; L = [(k, a - 1, a - 1 + b) for k, (a, b) in (OLD if year < 2011 else NEW).items()]
        rows = ({k: int(l[a:b]) for k, a, b in L} for l in z.open(n) if l[:1] == b'3')
    for p in rows:
        if p['h'] != last and home: yield home; home = []
        last = p['h']; home.append(p)
    yield home

def survey(path):
    """-> year of the pay, {(sex, parent, age, bachelor, step): [people, answers]}, {(sex, parent): [people, full time]}, {(sex, step): people} for everybody 15 and older"""
    year = int(re.search(r'\d{4}', os.path.basename(path))[0]); c, work, allp = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0]), defaultdict(int)
    for home in people(path):
        by = {p['line']: p for p in home}; parents = set()
        for p in home:
            if p['age'] < 18:                                             # until 2018 the file names one parent; the other is that parent's spouse
                a, b = (p['p1'], p['p2']) if 'p1' in p else (p['par'], by[p['par']]['sp'] if p['par'] in by else 0); parents |= {a, b}
        for p in home:
            k = int(p['line'] in parents); full = p['ft'] == 1 and p['pay'] != 0; step = p['pay'] // 2500
            if full and p['age'] >= 15: allp[p['sex'], step] += p['w']
            if 25 <= p['age'] <= 54:
                if p['age'] <= 44: work[p['sex'], k][0] += p['w']; work[p['sex'], k][1] += p['w'] * full
                if full: q = c[p['sex'], k, p['age'], int(p['ed'] >= 43), step]; q[0] += p['w']; q[1] += 1
    return year - 1, dict(c), dict(work), dict(allp)

def recount(folder):
    from multiprocessing import Pool
    fs = sorted(f'{folder}/{f}' for f in os.listdir(folder) if re.fullmatch(r'(cps|f)\d{4}R?\.zip', f)); A, B, C = (defaultdict(lambda: [0, 0]) for _ in range(3))
    with Pool(6) as pool:
        for y, c, w, a in pool.imap_unordered(survey, fs, 1):             # the two halves of the 2014 survey are added up
            for D, d in ((A, c), (B, w)):
                for k, v in d.items(): D[(y, *k)][0] += v[0]; D[(y, *k)][1] += v[1]
            for k, v in a.items(): C[(y, *k)][0] += v
    tx = lambda head, D, n: '\n'.join(['\t'.join(head)] + ['\t'.join(map(str, [*k, *D[k][:n]])) for k in sorted(D)]) + '\n'
    return {'pay_counts_by_age.tsv': tx(['year', 'sex', 'parent', 'age', 'bachelor', 'step_of_2500', 'people_x100', 'answers'], A, 2),
            'pay_counts_working.tsv': tx(['year', 'sex', 'parent', 'people_x100', 'full_time_x100'], B, 2), 'pay_counts_everybody.tsv': tx(['year', 'sex', 'step_of_2500', 'people_x100'], C, 1)}

read = lambda p: open(p, encoding='utf-8').read()
rows = lambda n: [[int(x) for x in l.split('\t')] for l in read(f'{S}/{n}').split('\n')[1:] if l]
def mid(d):
    """the median from {step: people}"""
    half, s = sum(d.values()) / 2, 0
    for k in sorted(d):
        if s + d[k] >= half: return 2500 * (k + (half - s) / d[k])
        s += d[k]
def cut(R, year, lo=25, hi=44, ed=(0, 1), same=False):
    """middle pay of the four groups; same=True gives each group the same mix of ages"""
    g, n = {k: defaultdict(lambda: defaultdict(float)) for k in GROUPS}, defaultdict(int)
    for y, s, k, a, e, st, w, m in R:
        if y == year and lo <= a <= hi and e in ed: g[s, k][a][st] += w; n[s, k] += m
    tot = {a: sum(sum(g[k][a].values()) for k in GROUPS) for a in range(lo, hi + 1)}; out = []
    for k in GROUPS:
        d = defaultdict(float)
        for a, h in g[k].items():
            f = tot[a] / sum(h.values()) if same else 1
            for st, w in h.items(): d[st] += w * f
        out.append(mid(d))
    return out, [n[k] for k in GROUPS]
pc = lambda a, b: 100 * a / b
R_ = None
def R():
    global R_
    if R_ is None: R_ = defaultdict(list); [R_[r[0]].append(r) for r in rows('pay_counts_by_age.tsv')]
    return R_
YEARS = range(1997, 2026)

def acs(n):
    """counts from the American Community Survey -> {state or 0: {(sex, parent): {step: people}}}, answers, the same for bachelor's degrees"""
    d, m = defaultdict(lambda: defaultdict(lambda: defaultdict(int))), defaultdict(int)
    for st, s, k, e, b, w, a in rows(n):
        for q in (st, 0): d[q][s, k][b] += w; m[q, s, k] += a
    return d, m

def tables():
    t = {}; head = ['men_no_children', 'women_no_children', 'fathers', 'mothers', 'women_per_100_of_men_no_children', 'mothers_per_100_of_fathers']
    line = lambda v: [*(f'{x:.0f}' for x in v), f'{pc(v[1], v[0]):.1f}', f'{pc(v[3], v[2]):.1f}']
    e = defaultdict(lambda: defaultdict(int)); [e[y, s].__setitem__(b, w) for y, s, b, w in rows('pay_counts_everybody.tsv')]
    p40 = {int(l.split('\t')[0]): l.split('\t')[1] for l in read(f'{S}/census_table_p40.tsv').split('\n')[1:] if l}
    t['1_pay_by_children_1997_2025.tsv'] = [['year', *head, *('answers_' + h for h in head[:4]), 'everybody_our_count', 'everybody_census_table_p40']]
    for y in YEARS: v, n = cut(R()[y], y); t['1_pay_by_children_1997_2025.tsv'].append([y, *line(v), *n, f'{pc(mid(e[y, 2]), mid(e[y, 1])):.1f}', p40[y]])
    t['2_other_ways_to_cut_it.tsv'] = [['year', 'who', *head]]
    for y in range(2021, 2026):
        for n, a in (('25 to 44', {}), ('25 to 44, same mix of ages in each group', dict(same=True)), ("25 to 44, bachelor's degree or more", dict(ed=(1,))), ("25 to 44, no bachelor's degree", dict(ed=(0,))), ('25 to 34', dict(hi=34)), ('35 to 44', dict(lo=35)), ('45 to 54', dict(lo=45, hi=54))):
            t['2_other_ways_to_cut_it.tsv'].append([y, n, *line(cut(R()[y], y, **a)[0])])
    t['3_who_works_full_time_all_year.tsv'] = [['year', *(h + '_percent' for h in head[:4])]]
    w = {(y, s, k): pc(b, a) for y, s, k, a, b in rows('pay_counts_working.tsv')}
    for y in YEARS: t['3_who_works_full_time_all_year.tsv'].append([y, *(f'{w[y, s, k]:.1f}' for s, k in GROUPS)])
    d, m = acs('acs_2020_2024_counts_by_state.tsv'); q = []
    names = dict(l.split('\t') for l in read(f'{S}/states.tsv').split('\n')[1:] if l)
    for st in d:
        v = [mid(d[st][k]) for k in GROUPS]; q.append([names[str(st)], *line(v), *(m[(st, *k)] for k in GROUPS)])
    t['4_every_state_2020_2024.tsv'] = [['state', *head, *('answers_' + h for h in head[:4])]] + sorted(q, key=lambda r: -float(r[5]))
    d, m = acs('acs_2024_counts.tsv'); v = [mid(d[0][k]) for k in GROUPS]; t['5_larger_survey_2024.tsv'] = [['who', *head, *('answers_' + h for h in head[:4])], ['25 to 44', *line(v), *(m[(0, *k)] for k in GROUPS)]]
    q = defaultdict(lambda: [0, 0, 0])
    for y, s, k, a, e_, st_, w_, n in (r for y in YEARS for r in R()[y]):
        if a <= 44: c = q[y, s, k]; c[0] += w_; c[1] += w_ * e_; c[2] += w_ * a
    t['6_degrees_and_age.tsv'] = [['year', *('bachelor_percent_' + h for h in head[:4]), *('mean_age_' + h for h in head[:4])]] + [[y, *(f'{pc(q[y, s, k][1], q[y, s, k][0]):.1f}' for s, k in GROUPS), *(f'{q[y, s, k][2] / q[y, s, k][0]:.1f}' for s, k in GROUPS)] for y in YEARS]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

if __name__ == '__main__':
    if '--papers' in sys.argv:
        new = recount(sys.argv[sys.argv.index('--papers') + 1]); bad = 0
        for n, x in new.items():
            if '--write' in sys.argv: open(f'{S}/{n}', 'w', encoding='utf-8').write(x)
            same = read(f'{S}/{n}') == x; bad += not same; print('SAME ' if same else 'DIFFERENT', n, x.count('\n') - 1, 'rows')
        sys.exit(bad > 0)
    if '--check' in sys.argv: sys.path.insert(0, f'{ROOT}/build'); import checks; sys.exit(checks.run(tables, cut, R, read, ROOT))
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print(n, x.count('\n') - 1, 'rows')
