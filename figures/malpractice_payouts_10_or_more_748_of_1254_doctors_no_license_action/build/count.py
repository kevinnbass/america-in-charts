#!/usr/bin/env python3
"""Doctors with many malpractice payouts and no state license action, out of the NPDB Public Use Data File.
  python3 build/count.py                  writes tables/*.tsv from the counts in sources/
  python3 build/count.py --check          counts again, compares with the tables and with the printed numbers; exit 1 on any difference
  python3 build/count.py --from FILE.csv  counts everything anew out of HRSA's own CSV file and compares with sources/; exit 1 on any difference
  python3 build/count.py --from FILE.csv --write   the same, and writes sources/ (for a newer edition)
Needs Python 3 and nothing else."""
import csv, os, sys
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCTOR = {'10', '15', '20', '25'}          # LICNFELD: MD, MD resident, DO, DO resident
PAYOUT = {'M', 'P'}                        # RECTYPE: malpractice payment, old and new form
LICENSE = {'301', '302'}                   # REPTYPE: state licensure or certification action, individuals
SAME = ('workstat', 'malyear1', 'malyear2', 'algnnatr', 'alegatn1', 'ptage', 'ptsex')   # reports of one doctor equal in all of these count as one case
TOP = 30                                   # doctors with this many payouts or more stand in one line, so that no line is a single doctor
LEAST = 20                                 # a state is shown by itself from this many doctors on
def raw(path):
    """counts out of HRSA's file: {name of the file in sources/: text}"""
    pay, lic, adverse = defaultdict(list), set(), set()
    with open(path, encoding='utf-8-sig', errors='replace', newline='') as f:
        rd = csv.reader(f); col = {n.strip().lower(): i for i, n in enumerate(next(rd))}
        need = ['practnum', 'rectype', 'reptype', 'licnfeld', 'fundpymt', 'origyear', 'homestat', *SAME]; ix = [col[n] for n in need]
        for r in rd:
            v = dict(zip(need, (r[i].strip() for i in ix))); p = v['practnum']
            if v['rectype'] not in PAYOUT: adverse.add(p)
            if v['reptype'] in LICENSE: lic.add(p)
            if v['rectype'] in PAYOUT and v['licnfeld'] in DOCTOR: pay[p].append((tuple(v[k] for k in SAME), v['fundpymt'] == '1', v['origyear'], v['workstat'] or v['homestat']))   # state: work state, else home state, as HRSA's manual describes
    n = Counter((min(len(v), TOP), p in lic) for p, v in pay.items())
    a = [['payouts', 'doctors', 'doctors_without_a_state_license_action']] + [[f'{k}' if k < TOP else f'{TOP} or more', n[k, True] + n[k, False], n[k, False]] for k in range(1, TOP + 1)]
    ways = {'every payout report': lambda v: len(v), 'reports that look like the same case counted once': lambda v: len({e for e, *_ in v}), 'without payouts by state funds': lambda v: sum(not s for _, s, *_ in v), 'both: same case once, without state funds': lambda v: len({e for e, s, *_ in v if not s}), 'only doctors whose first payout was reported in 2000 or later': lambda v: len(v) if min(y for _, _, y, _ in v) >= '2000' else 0, 'without the doctors who have 50 or more': lambda v: len(v) if len(v) < 50 else 0, 'different years of the alleged malpractice': lambda v: len({e[1] for e, *_ in v if e[1]})}
    b = [['way_of_counting', 'doctors_with_10_or_more', 'doctors_without_a_state_license_action']]
    for k, f in ways.items(): s = [p for p, v in pay.items() if f(v) >= 10]; b.append([k, len(s), sum(p not in lic for p in s)])
    s = [p for p, v in pay.items() if len(v) >= 10]; b.append(['every payout report, and no adverse report of any kind', len(s), sum(p not in adverse for p in s)])
    def state(v):
        c = Counter(q for *_, q in v if q); return min(c, key=lambda k: (-c[k], k)) if c else 'no state given'
    q = [p for p, v in pay.items() if sum(not s for _, s, *_ in v) >= 10 and state([e for e in v if not e[1]]) == 'PA']; b.append(['Pennsylvania only, without payouts by state funds', len(q), sum(p not in lic for p in q)])
    N, Z = Counter(), Counter()
    for p in s: q = state(pay[p]); N[q] += 1; Z[q] += p not in lic
    big = sorted((q for q in N if N[q] >= LEAST and len(q) == 2), key=lambda q: (-N[q], q)); rest = [q for q in N if q not in big]
    c = [['state', 'doctors_with_10_or_more', 'doctors_without_a_state_license_action']] + [[q, N[q], Z[q]] for q in big] + [['all others', sum(N[q] for q in rest), sum(Z[q] for q in rest)]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for k, t in (('doctors_by_number_of_payouts.tsv', a), ('other_ways_of_counting.tsv', b), ('doctors_by_state.tsv', c))}
def src(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return [(r[0], int(r[1]), int(r[2])) for r in list(csv.reader(f, delimiter='\t'))[1:]]
BY_N, WAYS, STATES = {}, {}, {}
def load():
    BY_N.update({int(k.split()[0]): (n, z) for k, n, z in src('doctors_by_number_of_payouts.tsv')}); WAYS.update({k: (n, z) for k, n, z in src('other_ways_of_counting.tsv')}); STATES.update({k: (n, z) for k, n, z in src('doctors_by_state.tsv')})
def band(a, b=TOP): return sum(BY_N[k][0] for k in range(a, b + 1)), sum(BY_N[k][1] for k in range(a, b + 1))
def pct(n, z): return f'{100 * z / n:.1f}'
def tables():
    row = lambda k, t: [k, t[0], t[1], t[0] - t[1], pct(*t)]; h = ['doctors', 'without_a_state_license_action', 'with_one_or_more', 'percent_without']
    T = {'1_doctors_by_number_of_payouts.tsv': [['payouts', *h]] + [row(k, band(a, b)) for k, a, b in (('1', 1, 1), ('2', 2, 2), ('3 to 4', 3, 4), ('5 to 9', 5, 9), ('10 to 14', 10, 14), ('15 to 19', 15, 19), ('20 or more', 20, TOP), ('5 or more', 5, TOP), ('10 or more', 10, TOP), ('15 or more', 15, TOP))],
         '2_other_ways_of_counting_10_or_more.tsv': [['way_of_counting', *h]] + [row(k, t) for k, t in WAYS.items()],
         '3_doctors_with_10_or_more_by_state.tsv': [['state', *h]] + [row(k, t) for k, t in STATES.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('ten or more payouts: doctors, without a state license action', band(10), (1254, 748)); ok('with one', band(10)[0] - band(10)[1], 506); ok('percent without', pct(*band(10)), '59.6')
    ok('the same ten or more in the other two files', [WAYS['every payout report'], tuple(map(sum, zip(*STATES.values())))], [(1254, 748)] * 2)
    ok('one payout: doctors, without', band(1, 1), (147608, 135448)); ok('percent WITH a license action, one payout and ten or more', [f'{100 - 100 * z / n:.0f}' for n, z in (band(1, 1), band(10))], ['8', '40'])
    ok('5, 15, 20 or more', [band(k) for k in (5, 15, 20)], [(10239, 7664), (337, 147), (131, 47)])
    ok('other ways', list(WAYS.values()), [(1254, 748), (973, 582), (970, 525), (753, 410), (267, 134), (1236, 744), (265, 148), (1254, 653), (60, 47)])
    ny, pa = STATES['NY'], STATES['PA']; ok('New York, Pennsylvania, California', [ny, pa, STATES['CA']], [(350, 257), (224, 196), (93, 33)])
    ok('New York and Pennsylvania together, without', ny[1] + pa[1], 453); ok('everywhere else', (1254 - ny[0] - pa[0], 748 - ny[1] - pa[1]), (680, 295))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--from' in sys.argv:
        new = raw(sys.argv[sys.argv.index('--from') + 1]); diff = 0
        for n, x in new.items():
            p = f'{ROOT}/sources/{n}'; old = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
            print('SAME' if old == x else 'DIFFERENT', n); diff |= old != x
            if old != x: print(x)
            if '--write' in sys.argv: open(p, 'w', encoding='utf-8').write(x)
        sys.exit(bool(diff) and '--write' not in sys.argv)
    load()
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
else: load()
