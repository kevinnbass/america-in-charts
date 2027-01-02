#!/usr/bin/env python3
"""Fifteen jobs that men hold up and fifteen that women hold up, 2025, from the files in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = f'{ROOT}/sources'
def row(name):
    with open(f'{SRC}/{name}', encoding='latin1') as f: L = f.read().split('\n')
    return next(dict(zip(L[0].split('|'), l.split('|'))) for l in L[1:] if l.startswith('0100000US|'))
A, M, F, P = (row(f'acsdt1y2025-{n}.dat') for n in ('b24114', 'b24115', 'b24116', 'b24121'))
with open(f'{SRC}/line_names_b24114.txt', encoding='utf-8') as f: NAME = {v[3]: v[4] for v in (l.split('|') for l in f) if len(v) > 4}
with open(f'{SRC}/second_survey_2025_2026.tsv', encoding='utf-8') as f: SECOND = {r['line']: r for r in csv.DictReader(f, delimiter='\t')}
def job(n):
    """workers, men, women, share of each in percent, 90 percent margin of the share (the bureau's formula, taken on the smaller of the two sexes), median pay full time all year"""
    t, m, w = int(A['B24114_E' + n]), int(M['B24115_E' + n]), int(F['B24116_E' + n]); assert m + w == t, n
    et = int(A['B24114_M' + n]); x, e = (w, int(F['B24116_M' + n])) if w < m else (m, int(M['B24115_M' + n])); q = x / t; v = e * e - q * q * et * et; v = v if v >= 0 else e * e + q * q * et * et
    return dict(n=n, name=NAME['B24114_' + n], workers=t, men=m, women=w, menp=100 * m / t, womenp=100 * w / t, margin=100 * v ** .5 / t, pay=int(P['B24121_E' + n]))
MEN = [(n, s, job(n)) for n, s in (('450', 'Heavy machine mechanics'), ('460', 'Power line workers'), ('449', 'Truck and bus mechanics'), ('428', 'Oil and gas drillers'), ('412', 'Plumbers'), ('407', 'Electricians'), ('415', 'Roofers'), ('397', 'Loggers'), ('263', 'Firefighters'), ('545', 'Train engineers'), ('424', 'Road crews'), ('513', 'Water, sewage operators'), ('511', 'Power plant operators'), ('541', 'Truck and delivery drivers'), ('565', 'Garbage collectors'))]
WOMEN = [(n, s, job(n)) for n, s in (('156', 'Preschool and K teachers'), ('226', 'Dental hygienists'), ('313', 'Day care workers'), ('222', 'Nurse practitioners'), ('252', 'Medical assistants'), ('246', 'Nursing assistants'), ('239', 'Practical nurses'), ('219', 'Registered nurses'), ('293', 'Maids and cleaners'), ('244', 'Home health aides'), ('159', 'Special ed teachers'), ('256', 'Blood drawers'), ('245', 'Personal care aides'), ('165', 'Teaching assistants'), ('157', 'Grade school teachers'))]
MORE = [(n, '', job(n)) for n in ('421', '417', '445', '426', '549', '019', '158', '202', '320')]
ALL = job('001')
cols = ['line', 'occupation', 'workers', 'men', 'women', 'men_percent', 'women_percent', 'margin_90_points', 'median_pay_full_time_all_year', 'men_percent_second_survey']
def line(n, s, j): return [n, j['name'], j['workers'], j['men'], j['women'], f"{j['menp']:.1f}", f"{j['womenp']:.1f}", f"{j['margin']:.1f}", j['pay'], SECOND.get(n, {}).get('men_percent', '')]
def tables():
    T = {'1_fifteen_jobs_men_hold_up_2025.tsv': MEN, '2_fifteen_jobs_women_hold_up_2025.tsv': WOMEN, '3_more_jobs_2025.tsv': MORE + [('001', '', ALL)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in [cols] + [line(*x) for x in v]) + '\n' for k, v in T.items()}
def md(n, s, j, k): return f"| {s + ': ' if s else ''}{j['name']} | {j['workers']:,} | {j['men']:,} | {j['women']:,} | {j[k]:.1f}% | {j['margin']:.1f} | ${j['pay']:,} | {SECOND[n][k[:-1] + '_percent'] + '%' if n in SECOND else ''} |"
def rows(): return [md(*x, 'menp') for x in MEN] + [md(*x, 'womenp') for x in WOMEN] + [md(*x, 'menp') for x in MORE]
def total(S, k): return sum(j[k] for _, _, j in S)
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: S = list(csv.DictReader(f, delimiter='\t'))
    for s in S:
        if s['whole_file'] == 'yes':
            with open(f"{SRC}/{s['file_here']}", 'rb') as f: ok('official file ' + s['file_here'], hashlib.sha256(f.read()).hexdigest(), s['sha256_of_the_official_file'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = rows(); ok('rows on the page, in order', [l for l in page if l in set(want)], want); ok('number of job rows on the page', sum(l.startswith('| ') and '$' in l and not l.startswith('| Job') for l in page), len(want))
    ok('card 1', [round(j['menp']) for _, _, j in MEN], [99, 98, 98, 98, 98, 97, 97, 97, 95, 95, 95, 94, 93, 91, 88]); ok('card 2', [round(j['womenp']) for _, _, j in WOMEN], [97, 94, 93, 89, 88, 88, 88, 87, 87, 87, 86, 86, 80, 80, 80])
    for S, k in ((MEN, 'menp'), (WOMEN, 'womenp')): ok('highest first', [j[k] for _, _, j in S], sorted((j[k] for _, _, j in S), reverse=True))
    ok('men in the fifteen, all in them', [total(MEN, 'men'), total(MEN, 'workers')], [6682303, 7125944]); ok('women in the fifteen, all in them', [total(WOMEN, 'women'), total(WOMEN, 'workers')], [15718312, 18392306])
    ok('of 100 working men and women', [round(100 * total(MEN, 'men') / ALL['men']), round(100 * total(WOMEN, 'women') / ALL['women'])], [8, 19]); ok('all workers', [ALL['workers'], ALL['men'], ALL['women'], ALL['pay']], [167279529, 86357252, 80922277, 63872])
    ok('pay in the post', [job('511')['pay'], job('565')['pay']], [122383, 45610]); ok('the 565 jobs add up', sum(int(A[k]) for k in A if k.startswith('B24114_E') and k != 'B24114_E001'), ALL['workers'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--rows' in sys.argv: print('\n'.join(rows())); sys.exit()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
