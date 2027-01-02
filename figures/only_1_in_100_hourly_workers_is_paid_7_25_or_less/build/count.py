#!/usr/bin/env python3
"""Of 100 hourly workers in America, how many are paid the federal minimum wage or less.
  python3 build/count.py --check          tests the tables, README.md, ALT.txt, ALT__v2.txt and the numbers on the cards against each other
  python3 build/count.py --papers FOLDER  counts again from the Census Bureau's monthly files (jan26pub.zip or jan26.zip, or the same cut to .npz by --cut) and reads the report of 2006 (RL33401.txt)
  python3 build/count.py --cut IN.zip OUT.npz  takes the columns needed out of one monthly file
The last line is count: PASS or count: FAIL. A count needs numpy, --check only the standard library."""
import csv, glob, os, re, sys, zipfile
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
table = lambda n: list(csv.DictReader(open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8', newline=''), delimiter='\t'))
COLS = dict(mon=(16, 17), yr=(18, 21), st=(93, 94), age=(122, 123), hrs=(218, 219), ft=(397, 398), occ=(476, 477), elig=(498, 499), hrly=(506, 507), wage=(520, 523), w=(603, 612))
MONTHS = 'jan feb mar apr may jun jul aug sep oct nov dec'.split()
bad = 0


def ok(what, a, b=True):
    global bad
    bad += a != b
    print('OK  ' if a == b else 'BAD ', what, '' if a == b else f'{a} wanted {b}')


def floor(y, m):
    k = y*100+m
    return 5.15 if k <= 200707 else 5.85 if k <= 200807 else 6.55 if k <= 200907 else 7.25


def cut(path):
    import numpy as np
    z = zipfile.ZipFile(path)
    b = z.read(max(z.infolist(), key=lambda i: i.file_size))
    n = b.index(b'\n')+1
    a = np.frombuffer(b[:len(b)//n*n], dtype='S1').reshape(-1, n)
    a = a[a[:, 602:612].copy().view('S10').ravel().astype(float) > 0]
    o = {}
    for k, (i, j) in COLS.items():
        s = np.char.strip(a[:, i-1:j].copy().view('S%d' % (j-i+1)).ravel())
        o[k] = np.where(s == b'', b'-1', s).astype(float)
    return o


def month(folder, y, i):
    import numpy as np
    s = f'{MONTHS[i]}{y % 100:02d}'
    for p in (f'{folder}/{s}.npz', f'{folder}/{s}pub.npz'):
        if os.path.exists(p):
            return dict(np.load(p))
    for p in (f'{folder}/{s}.zip', f'{folder}/{s}pub.zip'):
        if os.path.exists(p):
            return cut(p)


def year(folder, y):
    """thousands of hourly workers; paid the federal minimum or less; exactly it; all employees; people asked"""
    import numpy as np
    T = A = E = W = n = k = 0
    for i in range(12):
        d = month(folder, y, i)
        if d is None:
            continue
        assert (d['yr'] == y).mean() > .99 and int(np.median(d['mon'])) == i+1, (y, i)
        w, g, f = d['w']/1e7, d['wage']/100, floor(y, i+1)
        a = (d['elig'] == 1) & (d['age'] >= 16)
        h = a & (d['hrly'] == 1) & (g >= 0)
        low = h & (g <= f+.001)
        T += w[h].sum(); W += w[a].sum(); A += w[low].sum(); E += w[h & (abs(g-f) < .001)].sum(); n += int(low.sum()); k += 1
    return k and dict(months=k, hourly=T/k, low=A/k, exact=E/k, all=W/k, n=n)


def states(folder, y=2026):
    import numpy as np
    L = [d for d in (month(folder, y, i) for i in range(12)) if d]
    d = {k: np.concatenate([x[k] for x in L]) for k in COLS}
    w, g = d['w']/1e7/len(L), d['wage']/100
    h = (d['elig'] == 1) & (d['age'] >= 16) & (d['hrly'] == 1) & (g >= 0)
    law = np.zeros(len(w)); out = {}
    S = table('by_state')
    for r in S:
        law[d['st'] == int(r['census_code'])] = float(r['minimum_2026'])
    law[(d['st'] == 2) & (d['mon'] < 7)] = 13.0      # Alaska's rate went up on July 1
    law[(d['st'] == 12) & (d['mon'] < 10)] = 14.0    # Florida's on September 30
    law[(d['st'] == 41) & (d['mon'] < 7)] = 15.05    # Oregon's on July 1
    law[(d['st'] == 11) & (d['mon'] < 7)] = 17.95    # D.C.'s on July 1
    share = lambda m, c: 100*w[m & c].sum()/w[m].sum()
    for r in S:
        m = h & (d['st'] == int(r['census_code']))
        out[r['state']] = (share(m, g <= 7.251), share(m, g < 9.999), share(m, g <= law+.001), int(m.sum()))
    low = h & (g <= 7.251); s = w[low].sum(); p = lambda c: 100*w[low & c].sum()/s
    own = h & (g <= law+.001); at = law == 7.25
    who = {'under 25': p(d['age'] < 25), 'usually under 35 hours a week': p((d['hrs'] >= 0) & (d['hrs'] < 35)), 'in food preparation and serving': p(d['occ'] == 13)}
    return out, who, dict(own=w[own].sum(), own_in_higher=w[own & ~at].sum(), own_in_725=w[own & at].sum(), share_in_725=100*w[own & at].sum()/w[h & at].sum(), older_full=w[low & (d['age'] >= 25) & (d['hrs'] >= 35)].sum())


def papers(folder):
    t = ' '.join(read(f'{folder}/RL33401.txt').split())
    for q in ('Thus, were Congress to take no action with respect to the minimum wage, allowing its value to continue to decline, the size of the minimum wage workforce could reasonably be expected to decline until it virtually disappears.', 'the minimum wage would have been effectively repealed by attrition', 'not necessarily indicative of improved economic status'):
        ok('report of 2006 says: '+q[:70], q in t)
    Y = {int(r['year']): r for r in table('by_year')}
    s = t[t.find('As a percentage of hourly paid workers 1979*'):][:1500]
    R = {int(y): (n, p) for y, n, p in re.findall(r'\b(19[789]\d|200[0-5])\*? ([\d,]{5}) (\d+\.\d)', s)}
    ok('27 years in Table 4', len(R), 27)
    for y, (n, p) in R.items():
        ok(f'Table 4, {y}', [Y[y]['thousand_at_or_below'], float(Y[y]['of_100_hourly_workers'])], [n.replace(',', ''), float(p)])
    if len(sys.argv) > 3:
        folder = sys.argv[3]
    for y in range(1998, 2027):
        c = year(folder, y)
        if not c:
            print('no files for', y); ok(f'files of {y}', False); continue
        r = Y[y]; pct = 100*c['low']/c['hourly']
        if y >= 2006:
            ok(f'{y} counted again', [r['thousand_at_or_below'], r['of_100_hourly_workers'], r['months'], r['answers']], [f"{c['low']:.0f}", f'{pct:.1f}', str(c['months']), str(c['n'])])
        else:
            ok(f"{y}, our count {c['low']:.0f} against the official {r['thousand_at_or_below']}", abs(c['low']-int(r['thousand_at_or_below'])) <= 25)
        if y == 2026:
            print(f"2026: exactly $7.25 {c['exact']:.0f}, below {c['low']-c['exact']:.0f}, hourly {c['hourly']:.0f}, all employees {c['all']:.0f} thousand")
            ok('2026 parts', [f"{c['exact']:.0f}", f"{c['low']-c['exact']:.0f}", f"{c['hourly']/1e3:.1f}", f"{c['all']/1e3:.1f}"], ['74', '709', '80.9', '146.4'])
    S, who, x = states(folder)
    for r in table('by_state'):
        a = S[r['state']]
        ok(r['state'], [r['of_100_hourly_at_7_25_or_less_2026'], r['of_100_hourly_under_10_dollars_2026'], r['of_100_hourly_at_own_minimum_or_less_2026'], r['answers_2026']], [f'{v:.1f}' for v in a[:3]]+[str(a[3])])
    ok('who they are', [r['of_100'] for r in table('who_they_are')], [f'{v:.0f}' for v in who.values()])
    print({k: round(v, 1) for k, v in x.items()})
    ok('5.2 million at or below a State minimum higher than $7.25', f"{x['own_in_higher']/1e3:.1f}", '5.2')
    ok('1.2 of 100 in the 20 States where $7.25 is the law', f"{x['share_in_725']:.1f}", '1.2')
    ok('212,000 are 25 or older and full time', f"{x['older_full']:.0f}", '212')


def check():
    M, A, L = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'), read(f'{ROOT}/LIMITS.md')
    Y = {int(r['year']): r for r in table('by_year')}; S = table('by_state')
    ok('48 years', sorted(Y), list(range(1979, 2027))); ok('50 States and D.C.', len(S), 51)
    for y, v in ((1980, '15.1'), (2005, '2.5'), (2010, '6.0'), (2026, '1.0')):
        ok(f'the card and ALT.txt, {y}', [Y[y]['of_100_hourly_workers'], f'{v} in {y}' in A], [v, True])
    five = [*range(1980, 2026, 5), 2026]; A2 = read(f'{ROOT}/ALT__v2.txt')
    ok('ALT__v2.txt, eleven bars', re.findall(r'^(\d{4})[^:\n]*: (\d+\.\d)$', A2, re.M), [(str(y), Y[y]['of_100_hourly_workers']) for y in five])
    ok('README, the bars in words', all(f"{Y[y]['of_100_hourly_workers']} in {y}" in M.split('](CARD__v2.png)')[0].split('![Bars')[1] for y in five))
    ok('the rises of 1991, 1997 and 2010', [Y[y]['of_100_hourly_workers'] for y in (1991, 1997, 2010)] + ['8.4 in 1991, 6.7 in 1997 and 6.0 in 2010' in M], ['8.4', '6.7', '6.0', True])
    ok('30 States have a higher minimum, and D.C.', [len([r for r in S if float(r['minimum_2026']) > 7.25 and r['state'] != 'District of Columbia']), [r['minimum_2026'] for r in S if r['state'] == 'District of Columbia']], [30, ['18.40']])
    ok('no year before is as low as 2026', min(Y.values(), key=lambda r: int(r['thousand_at_or_below']))['year'], '2026')
    for r in Y.values():
        ok(f"README, {r['year']}", f"| {r['year']} | {int(r['thousand_at_or_below']):,} | {r['of_100_hourly_workers']} |" in M)
    ok('in every State under 10 of 100 make less than $10', [r['state'] for r in S if float(r['of_100_hourly_under_10_dollars_2026']) >= 10], [])
    for r in S:
        ok('README, '+r['state'], '| '+' | '.join([r['state'], '$'+r['minimum_2026'], r['of_100_hourly_at_7_25_or_less_2026'], r['of_100_hourly_under_10_dollars_2026'], r['of_100_hourly_at_own_minimum_or_less_2026'], '$'+r['lowest_tenth_of_pay_May_2024']])+' |' in M)
    low = [r for r in S if r['minimum_2026'] == '7.25']
    ok('20 States where $7.25 is the law', len(low), 20)
    ok('lowest tenth of pay, May 2024: Louisiana, $10.59', min((float(r['lowest_tenth_of_pay_May_2024']), r['state']) for r in S), (10.59, 'Louisiana'))
    for s in ('784,000', '5.2 million', '18.6 million', '$10.59', '4.7'):
        ok('README or LIMITS says '+s, s in M+L)
    for r in csv.reader(open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8'), delimiter=' ', skipinitialspace=True) if os.path.exists(f'{ROOT}/MANIFEST.sha256') else ():
        import hashlib
        ok('file '+r[1], hashlib.sha256(open(f'{ROOT}/{r[1]}', 'rb').read()).hexdigest() == r[0])


if __name__ == '__main__':
    if sys.argv[1:2] == ['--cut']:
        import numpy as np
        np.savez(sys.argv[3], **cut(sys.argv[2])); sys.exit()
    if sys.argv[1:2] == ['--papers']:
        papers(sys.argv[2])
    check()
    print('count: FAIL' if bad else 'count: PASS')
    sys.exit(bool(bad))
