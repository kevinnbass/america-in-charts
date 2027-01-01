#!/usr/bin/env python3
"""Who paid the hospital and the pharmacy, 1960 to 2025: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers in words; exit 1 on any difference"""
import csv, hashlib, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); YEARS = list(range(1960, 2026))
with open(f'{ROOT}/sources/national_health_expenditures_1960_2025.csv', encoding='cp1252') as f: RAW = [[]] + list(csv.reader(f))
ROWS = {'all': (3, 'Total National Health Expenditures'), 'all_self': (4, 'Out of pocket'), 'people': (39, 'POPULATION'), 'hospital': (103, 'Total Hospital Expenditures'), 'hospital_self': (104, 'Out of pocket'),
        'drugs': (283, 'Total Prescription Drug Expenditures'), 'drugs_self': (284, 'Out of pocket')}
assert [int(y) for y in RAW[2][1:67]] == YEARS and all(RAW[n][0].strip() == name for n, name in ROWS.values())
V = {k: dict(zip(YEARS, (float(x.replace(',', '')) for x in RAW[n][1:67]))) for k, (n, _) in ROWS.items()}
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
CPI = {int(r['year']): float(r['index']) for r in tsv('consumer_price_index_1960_2025.tsv')}; PLAN = {r['what']: int(r['dollars']) for r in tsv('family_premium_2026.tsv')}
FAMILY, WORKER = PLAN['annual premium, family coverage'], PLAN['paid by the worker']; EMPLOYER = FAMILY - WORKER
def share(k, y): return 100 * V[k + '_self'][y] / V[k][y]
def per_person(k, y, real=True): return V[k][y] / V['people'][y] * (CPI[2025] / CPI[y] if real else 1)
def tables():
    K = ('hospital', 'hospital_self', 'drugs', 'drugs_self')
    t = {'1_the_patients_own_share_1960_2025.tsv': [['year', 'hospital_percent', 'prescription_drugs_percent', 'all_health_spending_percent']] + [[y] + [f'{share(k, y):.1f}' for k in ('hospital', 'drugs', 'all')] for y in YEARS],
         '2_dollars_per_person_1960_2025.tsv': [['year', 'price_index'] + [k + s for s in ('_dollars_of_2025', '_dollars_of_the_year') for k in K]] + [[y, CPI[y]] + [f'{per_person(k, y):.0f}' for k in K] + [f'{per_person(k, y, False):.2f}' for k in K] for y in YEARS],
         '3_millions_of_dollars_of_the_year_1960_2025.tsv': [['year', 'people_millions'] + list(K)] + [[y] + [f'{V[k][y]:.0f}' for k in ('people',) + K] for y in YEARS],
         '4_family_plan_at_work_2026.tsv': [['part', 'dollars', 'percent']] + [['paid by the worker', WORKER, f'{100 * WORKER / FAMILY:.0f}'], ['paid by the employer', EMPLOYER, f'{100 * EMPLOYER / FAMILY:.0f}'], ['whole premium', FAMILY, 100]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def page_rows(): return [f'| {y} | {share("hospital", y):.1f}% | {share("drugs", y):.1f}% | ' + ' | '.join(f'${per_person(k, y):,.0f}' for k in ('hospital', 'hospital_self', 'drugs', 'drugs_self')) + ' |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('every year on the page', [l for l in page.splitlines() if l.startswith(('| 19', '| 20'))] == page_rows())
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: want = {n: s for s, n in (l.split(None, 1) for l in f.read().splitlines()) if n.startswith('sources/')}
    def sha(n):
        with open(f'{ROOT}/{n}', 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
    ok('source files as in the manifest', [n for n in want if sha(n) != want[n]] == [] and len(want) == len(os.listdir(f'{ROOT}/sources')))
    ok('hospital share, 1960 and 2025', [f'{share("hospital", y):.1f}' for y in (1960, 2025)], ['20.5', '2.4']); ok('drug share, 1960 and 2025', [f'{share("drugs", y):.1f}' for y in (1960, 2025)], ['96.0', '11.2'])
    ok('hospital per person, dollars of 2025', [round(per_person('hospital', y)) for y in (1960, 2025)], [525, 5299]); ok('of it the patient', [round(per_person('hospital_self', y)) for y in (1960, 2025)], [108, 125])
    ok('drugs per person, dollars of 2025', [round(per_person('drugs', y)) for y in (1960, 2025)], [156, 1527]); ok('of it the patient', [round(per_person('drugs_self', y)) for y in (1960, 2025)], [150, 170])
    ok('hospital, times', f'{per_person("hospital", 2025) / per_person("hospital", 1960):.1f}', '10.1'); s = {y: per_person('hospital_self', y) for y in YEARS}; a, b = min(s, key=s.get), max(s, key=s.get); ok('least and most of the patient at the hospital', (a, round(s[a]), b, round(s[b])), (1996, 77, 2013, 143))
    s = {y: per_person('drugs_self', y) for y in YEARS}; b = max(s, key=s.get); ok('most of the patient at the pharmacy', (b, round(s[b])), (2005, 312)); ok('all spending, patient, dollars of 2025', [round(per_person('all_self', y)) for y in (1960, 2025)], [747, 1716])
    ok('hospital share 1965, 1967, 1982', [f'{share("hospital", y):.1f}' for y in (1965, 1967, 1982)], ['19.7', '10.1', '5.3']); ok('cents of the hospital dollar from others, 2025', round(100 - share('hospital', 2025)), 98); ok('family plan', (FAMILY, WORKER, EMPLOYER), (28303, 7471, 20832))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
