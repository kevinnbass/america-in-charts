#!/usr/bin/env python3
"""What hospitals billed and what they were paid: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, gzip, hashlib, io, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    p = f'{ROOT}/sources/{n}'; f = io.TextIOWrapper(gzip.open(p), encoding='utf-8') if n.endswith('.gz') else open(p, encoding='utf-8')
    with f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ALL = tsv('hospital_totals_2013_2024.tsv.gz'); HOSP = [(int(r['year']), r['state'], int(r['stays']), float(r['billed']), float(r['paid'])) for r in ALL if r['billed'] and r['paid']]
HIP = [(r['hospital'], r['city'], r['state'], int(r['stays']), float(r['average_billed']), float(r['average_paid'])) for r in tsv('hip_and_knee_replacement_2024.tsv')]
CASES = [{k: (int(v) if k[-6:] != 'action' else v) for k, v in r.items()} for r in tsv('price_posting_cases.tsv')]; FINES = tsv('hospitals_on_the_list_of_fines.tsv')
KIND = {y: {r['group']: (int(r['stays']), float(r['average_billed']), float(r['average_paid'])) for r in tsv(f'national_by_kind_of_stay_{y}.tsv')} for y in (2013, 2024)}
YEARS = list(range(2013, 2025))
def total(rows): n, b, p = (sum(r[i] for r in rows) for i in (2, 3, 4)); return len(rows), n, b / n, p / n, b / p
def year(y): return total([r for r in HOSP if r[0] == y])
def ratio(y): return year(y)[4]
def mix(weights, values):
    s = set(KIND[2013]) & set(KIND[2024]); return sum(KIND[weights][d][0] * KIND[values][d][1] for d in s) / sum(KIND[weights][d][0] * KIND[values][d][2] for d in s)
def national(y): k = KIND[y].values(); n = sum(v[0] for v in k); return sum(v[0] * v[1] for v in k) / n, sum(v[0] * v[2] for v in k) / n
def states(): return sorted(((s, *total([r for r in HOSP if r[0] == 2024 and r[1] == s])) for s in {r[1] for r in HOSP if r[0] == 2024}), key=lambda r: -r[5])
def big(): return sorted((h for h in HIP if h[3] >= 100), key=lambda h: -h[4])
def count(*on, off=()): return sum(all(c[k] for k in on) and not any(c[k] for k in off) for c in CASES)
WARNED = count('warning'); CLOSED = sum(bool(c['warning'] and not c['fine_notice'] and (c['closure_notice'] or c['administrative_closure'])) for c in CASES)
def tables():
    t = {'1_billed_and_paid_every_year_2013_2024.tsv': [['year', 'hospitals', 'stays', 'average_billed', 'average_paid', 'billed_for_each_dollar_paid']] + [[y, h, n, f'{b:.0f}', f'{p:.0f}', f'{q:.2f}'] for y in YEARS for h, n, b, p, q in [year(y)]],
         '2_hip_and_knee_replacement_hospitals_with_100_stays_2024.tsv': [['hospital', 'city', 'state', 'stays', 'average_billed', 'average_paid', 'billed_for_each_dollar_paid']] + [[*h[:4], f'{h[4]:.0f}', f'{h[5]:.0f}', f'{h[4] / h[5]:.2f}'] for h in big()],
         '3_by_state_2024.tsv': [['state', 'hospitals', 'stays', 'average_billed', 'average_paid', 'billed_for_each_dollar_paid']] + [[s, h, n, f'{b:.0f}', f'{p:.0f}', f'{q:.2f}'] for s, h, n, b, p, q in states()],
         '4_what_became_of_the_price_posting_cases.tsv': [['what', 'cases']] + [['all cases', len(CASES)], ['with a warning notice', WARNED], ['warned and closed without a fine', CLOSED], ['with a request for a correction plan', count('correction_plan_asked')], ['with a fine notice', count('fine_notice')], ['fine appealed', count('appealed')]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: want = {n: s for s, n in (l.split(None, 1) for l in f.read().splitlines()) if n.startswith('sources/')}
    def sha(n):
        with open(f'{ROOT}/{n}', 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
    ok('source files as in the manifest', sorted(n for n in want if sha(n) != want[n]) or len(want), len(os.listdir(f'{ROOT}/sources')))
    ok('every year is there', sorted({r[0] for r in HOSP}), YEARS); ok('rows without amounts, left out', sum(not (r['billed'] and r['paid']) for r in ALL), 20)
    h, n, b, p, q = year(2024); ok('2024: hospitals, stays', (h, n), (3044, 6904504)); ok('2024: billed, paid', (f'{b:,.0f}', f'{p:,.0f}'), ('93,689', '18,728')); ok('2024: for each dollar', f'{q:.2f}', '5.00'); ok('2013: for each dollar', f'{ratio(2013):.2f}', '3.85')
    ok('years in which it fell', [y for y in YEARS[1:] if ratio(y) < ratio(y - 1)], [2020]); ok('hospitals that billed more than they were paid, 2024', sum(r[3] > r[4] for r in HOSP if r[0] == 2024), 3021)
    q = sorted(r[3] / r[4] for r in HOSP if r[0] == 2024); ok('hospital in the middle, 2024', f'{(q[1521] + q[1522]) / 2:.2f}', '3.97')
    ok('the second national file, 2024', tuple(f'{v:,.0f}' for v in national(2024)), ('93,691', '18,728')); ok('the same 697 kinds of stay, weighted as in 2013', (len(set(KIND[2013]) & set(KIND[2024])), f'{mix(2013, 2013):.2f}', f'{mix(2013, 2024):.2f}'), (697, '3.83', '4.99'))
    g = big(); pick = lambda w: [(h[0], h[2], h[3], f'{h[4]:,.0f}', f'{h[5]:,.0f}') for h in g if h[0].startswith(w)]
    ok('hospitals with 100 such stays', len(g), 124); ok('highest bill among them', pick('Cjw') == [(g[0][0], 'VA', 108, '312,023', '13,531')]); ok('lowest outside Maryland', pick('Beverly') == [([h for h in g if h[2] != 'MD'][-1][0], 'MA', 195, '22,194', '16,152')])
    ok('Cedars-Sinai', pick('Cedars'), [('Cedars-Sinai Medical Center', 'CA', 212, '285,219', '24,562')])
    s = states(); ok('first and last state', [(x[0], f'{x[5]:.2f}') for x in (s[0], s[-1])], [('NV', '9.09'), ('MD', '1.11')])
    ok('fines', (len(FINES), sum(f['note'] == 'under review' for f in FINES), sum('resolved' in f['amount_in_the_notice'] for f in FINES), count('fine_notice'), count('appealed')), (28, 1, 3, 28, 22))
    ok('warned, closed without a fine, percent', (WARNED, CLOSED, f'{100 * CLOSED / WARNED:.0f}'), (2993, 2667, '89')); ok('last action in the case file', max(c['last_action'] for c in CASES), '2026-03-31')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
