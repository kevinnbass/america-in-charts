#!/usr/bin/env python3
"""UnitedHealth's nursing home denials, June 2024: makes the tables from the rows of the official report in sources/ (Python 3 alone).
  python3 build/count.py                 writes tables/*.tsv
  python3 build/count.py --check         counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --pdf FILE      compares sources/ with the official PDF OEI-09-24-00331 (needs pdftotext)"""
import csv, hashlib, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
KEYS = ('approved', 'denied', 'reversed', 'upheld')
def load(name, key): return {r[key]: tuple(int(r[k]) for k in KEYS) for r in rows(name)}
PARENTS = load('appendix_b_insurers.tsv', 'insurer'); WHO = load('appendix_c_reviewers.tsv', 'reviewer'); OTHER = load('companion_report_unitedhealth.tsv', 'care')
PRINTED = {r[k]: (r['denial_rate_printed'], r['overturn_rate_printed']) for n, k in (('appendix_b_insurers.tsv', 'insurer'), ('appendix_c_reviewers.tsv', 'reviewer'), ('companion_report_unitedhealth.tsv', 'care')) for r in rows(n)}
UH, TOTAL = PARENTS['UnitedHealth Group'], PARENTS['Total']; NAMES = [n for n in PARENTS if n != 'Total']
def pct(a, b): return f'{100 * a / b:.1f}%'
def facts(r): a, d, o, u = r; return {'decided': a + d, 'approved': a, 'denied': d, 'denied_share': pct(d, a + d), 'appealed': o + u, 'reversed': o, 'upheld': u, 'reversed_share': pct(o, o + u) if o + u else '', 'not_appealed': d - o - u}
def tsv(first, items):
    L = [[first] + list(facts(items[0][1]))] + [[n] + list(facts(r).values()) for n, r in items]; return '\n'.join('\t'.join(map(str, l)) for l in L) + '\n'
ORDER = sorted(NAMES, key=lambda n: -PARENTS[n][1]) + ['Total']
def tables():
    return {'1_all_19_insurers_june_2024.tsv': tsv('insurer', [(n, PARENTS[n]) for n in ORDER]),
            '2_who_made_the_first_decision_june_2024.tsv': tsv('reviewer', list(WHO.items())),
            '3_unitedhealth_three_kinds_of_care_june_2024.tsv': tsv('care', [('Skilled nursing', UH)] + list(OTHER.items()))}
def cells(n, r, keys): f = facts(r); return f'| {n} | ' + ' | '.join((f'{f[k]:,}' if isinstance(f[k], int) else f[k] or 'none') for k in keys) + ' |'
def page_rows():
    k = ('decided', 'denied', 'denied_share', 'appealed', 'reversed', 'upheld', 'not_appealed')
    return [cells(n, PARENTS[n], k) for n in ORDER] + [cells(n, r, ('denied', 'appealed', 'reversed', 'upheld', 'reversed_share')) for n, r in [('Skilled nursing', UH)] + list(OTHER.items())]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for r in rows('../sources.tsv'):
        with open(f'{ROOT}/sources/{r["file"]}', 'rb') as f: ok('unchanged: ' + r['file'], hashlib.sha256(f.read()).hexdigest() == r['sha256'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every number row of the page', [l for l in page if re.match(r'\| (?!Insurer|Care|-)', l)] == page_rows())
    ok('19 insurers', len(NAMES), 19)
    ok('the 19 rows add up to the printed total', tuple(sum(PARENTS[n][i] for n in NAMES) for i in range(4)) == TOTAL)
    ok('the three groups of reviewers add up to the same total', tuple(sum(WHO[w][i] for w in WHO) for i in range(4)) == TOTAL)
    for n, r in {**PARENTS, **WHO, **OTHER}.items():
        f = facts(r); d, o = PRINTED[n]; got = (d in ('-', f['denied_share']), o == '-' or float(o[:-1]) == float(f['reversed_share'][:-1])); got == (True, True) or ok('printed rates of ' + n, got, (True, True))
    f = facts(UH)
    ok('UnitedHealth', [f[k] for k in ('decided', 'approved', 'denied', 'appealed', 'reversed', 'upheld', 'not_appealed')], [41486, 36124, 5362, 1025, 1022, 3, 4337])
    ok('UnitedHealth, shares', [f['denied_share'], f['reversed_share'], pct(f['appealed'], f['denied']), pct(f['not_appealed'], f['denied'])], ['12.9%', '99.7%', '19.1%', '80.9%'])
    f = facts(TOTAL); ok('all 19', [f['decided'], f['denied'], f['appealed'], f['reversed'], f['reversed_share']], [109387, 13458, 2445, 2313, '94.6%'])
    ok('naviHealth, share of all requests', pct(sum(WHO['naviHealth'][:2]), f['decided']), '50.4%')
    big = [n for n in NAMES if sum(PARENTS[n][2:]) >= 50]; small = [n for n in NAMES if n not in big]
    ok('insurers with 50 appeals or more', len(big), 6)
    ok('the other 13 together', pct(sum(PARENTS[n][2] for n in small), sum(sum(PARENTS[n][2:]) for n in small)), '59.5%')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def pdf(path):
    with open(path, 'rb') as f: h = hashlib.sha256(f.read()).hexdigest()
    p = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True, check=True).stdout.split('\f')
    num = re.compile(r'([\d,]+) +([\d,]+) +([\d.]+%|-) +([\d,]+) +([\d,]+) +([\d.]+%|-) *$', re.M)
    read = lambda page: [(tuple(int(m[i].replace(',', '')) for i in (1, 2, 4, 5)), m[3], m[6]) for m in num.finditer(page)]
    want = [(PARENTS[r['insurer']], r['denial_rate_printed'], r['overturn_rate_printed']) for r in rows('appendix_b_insurers.tsv')]
    ok = read(p[19]) == want; q = subprocess.run(['pdftotext', path, '-'], capture_output=True, text=True, check=True).stdout.split('\f')
    print('sha256', h); print('the 19 rows and the total on p. 16:', 'OK' if ok else 'BAD')
    for r in rows('passages.tsv'):
        if r['report'] == 'OEI-09-24-00331': k = ' '.join(q[int(r['page']) + 3].split() + (q[int(r['page']) + 4].split() if r['runs_over'] == 'yes' else [])).replace('\u2019', "'"); g = all(x in k for x in r['words'].split(' ... ')); ok &= g; print('passage p.', r['page'], 'OK' if g else 'BAD', r['words'][:60])
    return not ok
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--pdf' in sys.argv: sys.exit(pdf(sys.argv[sys.argv.index('--pdf') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
