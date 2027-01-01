#!/usr/bin/env python3
"""Who works in construction and in computer jobs, by place of birth: makes the tables from the survey rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py                 writes tables/*.tsv
  python3 build/count.py --check         counts again, compares with the tables and with the printed numbers; exit 1 on any difference
  python3 build/count.py --raw FOLDER    takes the rows out of the Census Bureau's own 33 November files (addresses in sources.tsv) and compares them with sources/
Needs Python 3 and nothing else."""
import csv, gzip, os, sys, zipfile
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROWS, ALLF = f'{ROOT}/sources/workers_november_1994_2026.tsv.gz', f'{ROOT}/sources/all_employed_november_1994_2026.tsv'
HEAD = ['year', 'group', 'citizenship', 'age', 'weight', 'self_employed', 'office_job']
YEARS = range(1994, 2027)
def raw(folder):
    """a worker: civilian adult record (161-162 = 2), employed (180-181 = 1 or 2), 16 or older (122-123), weight above zero (613-622)"""
    rows, tot = [], {}
    for y in YEARS:
        names = [n for n in (f'nov{y % 100:02d}pub.zip', f'nov{y}.zip') if os.path.exists(f'{folder}/{n}')]
        with zipfile.ZipFile(f'{folder}/{names[0]}') as z: lines = z.read(z.namelist()[0]).split(b'\n')
        t = tot[y] = Counter()
        for b in lines:
            if b[179:181] not in (b' 1', b' 2', b'01', b'02'): continue
            w = int(b[612:622])
            if int(b[160:162]) != 2 or int(b[121:123]) < 16 or w <= 0: continue
            c = int(b[171:173]); t[c] += w; t['n'] += 1
            con, job = int(b[481:483]) == 3, int(b[475:477])
            com = y >= 2003 and job == 3
            if con or com: rows.append([y, 'B' if con and com else 'C' if con else 'M', c, int(b[121:123]), w, int(int(b[431:433]) in (6, 7)), int(y >= 2003 and job == 17)])
    return rows, [[y, *(tot[y][c] for c in range(1, 6)), tot[y]['n']] for y in YEARS]
def load():
    with gzip.open(ROWS, 'rt', encoding='utf-8') as f: r = list(csv.reader(f, delimiter='\t'))
    assert r[0] == HEAD
    with open(ALLF, encoding='utf-8') as f: a = list(csv.reader(f, delimiter='\t'))
    return [[int(q[0]), q[1], *map(int, q[2:])] for q in r[1:]], [list(map(int, q)) for q in a[1:]]
def add(rows):
    S = {}
    for y, g, c, age, w, own, office in rows:
        for k in 'CM':
            if g not in (k, 'B'): continue
            t = S.setdefault((k, y), Counter()); t['all'] += w; t['sq'] += w * w; t['n'] += 1; t[c] += w; t['own'] += own * w; t['office'] += office * w
            if c > 3: t['f'] += w; t['fn'] += 1
            if 25 <= age <= 54: t['p'] += w; t['pf'] += w * (c > 3)
    return S
R, A = load(); S = add(R); E = {a[0]: a for a in A}
def pct(a, b, d=4): return f'{100 * a / b:.{d}f}'
def share(k, y): return 100 * S[k, y]['f'] / S[k, y]['all']
def everybody(y): return 100 * (E[y][4] + E[y][5]) / sum(E[y][1:6])
def ppl(w): return int(w / 1e4 + .5)
def tables():
    h = ['november_of', 'workers', 'born_abroad', 'not_born_abroad', 'percent_born_abroad', 'percent_of_those_born_abroad_who_are_naturalized_citizens', 'percent_born_abroad_ages_25_to_54', 'people_in_the_sample', 'of_them_born_abroad']
    def one(k): return [h] + [[y, ppl(t['all']), ppl(t['f']), ppl(t['all'] - t['f']), pct(t['f'], t['all']), pct(t[4], t['f'], 1), pct(t['pf'], t['p'], 1), t['n'], t['fn']] for (g, y), t in sorted(S.items()) if g == k]
    T = {'1_construction_1994_2026.tsv': one('C'), '2_computer_and_math_jobs_2003_2026.tsv': one('M'),
         '3_all_employed_people_1994_2026.tsv': [['november_of', 'workers', 'born_abroad', 'percent_born_abroad', 'percent_of_those_born_abroad_who_are_naturalized_citizens', 'people_in_the_sample']] + [[y, ppl(sum(a[1:6])), ppl(a[4] + a[5]), pct(a[4] + a[5], sum(a[1:6])), pct(a[4], a[4] + a[5], 1), a[6]] for y, a in sorted(E.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every November is there', [sorted(y for g, y in S if g == k) for k in 'CM'] + [sorted(E)], [list(YEARS), list(range(2003, 2027)), list(YEARS)])
    ok('construction, percent, every November', [f"{share('C', y):.1f}" for y in YEARS], '10.4 9.6 10.6 12.7 12.6 13.6 15.8 16.8 16.9 20.2 21.2 22.8 24.7 24.7 22.7 23.1 22.9 23.3 23.7 22.7 25.2 26.4 25.7 24.4 26.1 25.6 27.4 27.5 29.9 29.5 30.1 28.7 27.2'.split())
    ok('computer and math jobs, percent, every November', [f"{share('M', y):.1f}" for y in range(2003, 2027)], '19.3 20.3 22.2 20.5 22.0 21.1 20.6 22.6 22.3 22.7 26.0 26.8 24.3 25.2 24.0 27.2 28.2 27.4 26.2 25.3 25.8 27.8 28.8 30.4'.split())
    ok('all employed, percent, 1994, 2003, 2024, 2026', [f'{everybody(y):.1f}' for y in (1994, 2003, 2024, 2026)], ['9.6', '14.6', '19.1', '19.4'])
    C, D, M, N = S['C', 1994], S['C', 2026], S['M', 2003], S['M', 2026]; nat = lambda t: t['all'] - t['f']
    ok('construction, people', [ppl(x) for x in (C['f'], C['all'], D['f'], D['all'], nat(C), nat(D))], [824722, 7927003, 3222201, 11835059, 7102281, 8612858])
    ok('times as many born abroad, more native-born in percent', [f"{D['f'] / C['f']:.1f}", f'{100 * nat(D) / nat(C) - 100:.0f}'], ['3.9', '21'])
    ok('computer and math, people', [ppl(x) for x in (M['f'], M['all'], N['f'], N['all'], nat(M), nat(N))], [619732, 3217351, 2165735, 7129821, 2597618, 4964085])
    ok('times as many born abroad, more native-born in percent, computer and math', [f"{N['f'] / M['f']:.1f}", f'{100 * nat(N) / nat(M) - 100:.0f}'], ['3.5', '91'])
    ok('naturalized citizens, 2026, percent', [pct(t[4], t['f'], 1) for t in (D, N)], ['36.7', '43.3'])
    ok('ages 25 to 54, construction, 1994 and 2026', [pct(t['pf'], t['p'], 1) for t in (C, D)], ['10.5', '29.8'])
    ok('office jobs and self-employed in construction, 2026, percent', [pct(D['office'], D['all'], 1), pct(D['own'], D['all'], 1)], ['5.0', '21.4'])
    ok('people in the sample, 2026', [D['n'], D['fn'], N['n'], N['fn']], [3164, 705, 1676, 442])
    ok('margin with simple sampling, 95%, points, 2026', [f"{196 * (t['f'] / t['all'] * (1 - t['f'] / t['all']) * t['sq']) ** .5 / t['all']:.1f}" for t in (D, N)], ['1.8', '2.5'])
    ok('highest November', [max(YEARS, key=lambda y: share('C', y)), max(range(2003, 2027), key=lambda y: share('M', y))], [2024, 2026])
    ok('Novembers below the one before', [sum(share(k, y) < share(k, y - 1) for y in range(a + 1, 2027)) for k, a in (('C', 1994), ('M', 2003))], [12, 9])
    ok('construction above all employed in every November but two', [y for y in YEARS if share('C', y) < everybody(y)], [1995, 1996])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--raw' in sys.argv:
        r, a = raw(sys.argv[sys.argv.index('--raw') + 1]); same = r == R and a == A
        print(len(r), 'rows, the same as in sources/' if same else 'rows, NOT the same as in sources/'); sys.exit(not same)
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
