#!/usr/bin/env python3
"""Students registered as disabled, by the price of the college: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the post; exit 1 on any difference"""
import csv, hashlib, os, statistics as st, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
STEPS = [(0, 8000, 'under $8,000'), (8000, 12000, '$8,000 to $12,000'), (12000, 20000, '$12,000 to $20,000'), (20000, 35000, '$20,000 to $35,000'), (35000, 50000, '$35,000 to $50,000'), (50000, 60000, '$50,000 to $60,000'), (60000, 65000, '$60,000 to $65,000'), (65000, 10 ** 9, '$65,000 and more')]
OREGON = {r['id']: r['value'] for r in read('oregon_study.tsv')}
SURVEY = read('survey_2015_16.tsv')
def colleges():
    """(sector, undergraduates, registered in percent with 3 or less counted as 3, price or None)"""
    out = []
    for r in read('colleges.tsv'):
        if r['disab'] not in ('1', '2'): continue
        price = float(r['tuition2']) + float(r['fee2'] or 0) if r['tuition2'] not in ('', '.') else None
        out.append((r['sector'], int(r['undergraduates_2023_24']), 3.0 if r['disab'] == '1' else float(r['disabpct']), price, r['disab'] == '1'))
    return out
ALL = colleges()
def group(rows):
    v = [r[2] for r in rows]; q = st.quantiles(v, n=4); w = sum(r[1] for r in rows)
    return [len(rows), st.median(v), q[0], q[2], sum(r[4] for r in rows), sum(r[1] * r[2] for r in rows) / w]
def steps(sectors='12'): return [[r for r in ALL if r[0] in sectors and r[3] is not None and a <= r[3] < b] for a, b, _ in STEPS]
def staircase(): return [group(g) for g in steps()]
def kinds(): return [group([r for r in ALL if r[0] == s]) for s in '412']
def f(x): return f'{x:.1f}' if isinstance(x, float) else str(x)
def tables():
    head = ['colleges', 'middle_college_percent_registered', 'lower_quarter_ends_at', 'upper_quarter_starts_at', 'colleges_reporting_3_or_less', 'by_students_percent']
    priv = [[len(g), st.median([r[2] for r in g])] for g in steps('2')]
    T = {'1_registered_by_price_fall_2023.tsv': [['tuition_and_fees_2023_24'] + head + ['private_colleges', 'middle_private_college']] + [[s[2]] + g + p for s, g, p in zip(STEPS, staircase(), priv)],
         '2_registered_by_kind_of_college_fall_2023.tsv': [['kind'] + head] + [[k] + g for k, g in zip(('public two-year', 'public four-year', 'private nonprofit four-year'), kinds())],
         '3_oregon_school_study_2009_2019.tsv': [['support', 'poorer_children', 'percent', 'richer_children', 'percent'], ['special education', 'lowest income percentile', OREGON['sped_poorest_percentile'], 'top income percentile', OREGON['sped_richest_percentile']], ['504 plan', '5th percentile', OREGON['plan504_percentile_5'], '95th percentile', OREGON['plan504_percentile_95']], ['504 plan, grades 9 to 12', '5th percentile', OREGON['plan504_grades_9_12_percentile_5'], '95th percentile', OREGON['plan504_grades_9_12_percentile_95']]]}
    return {k: '\n'.join('\t'.join(map(f, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {s[2]} | {g[0]} | **{f(g[1])}** | {f(g[2])} to {f(g[3])} | {g[4]} | {f(g[5])} |' for s, g in zip(STEPS, staircase())]
    return o + [f'| {k} | {g[0]} | {f(g[1])} | {g[4]} | {y} |' for k, g, y in zip(('Public two-year', 'Public four-year', 'Private nonprofit four-year'), kinds(), [r['percent_who_reported_a_disability'] for r in SURVEY[1:4]])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as h: pins = {l.split(None, 1)[1].strip(): l.split()[0] for l in h}
    for n in sorted(os.listdir(f'{ROOT}/sources')):
        with open(f'{ROOT}/sources/{n}', 'rb') as h: ok('source unchanged ' + n, hashlib.sha256(h.read()).hexdigest() == pins.get('sources/' + n))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as h: ok('table ' + n, h.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as h: page = h.read()
    ok('rows of the two college tables on the page', [r for r in page_rows() if r not in page.splitlines()], [])
    g = staircase(); ok('the eight steps, percent', [f(x[1]) for x in g], ['3.2', '4.8', '5.8', '6.1', '10.0', '14.3', '16.5', '20.3'])
    ok('each step higher than the one before', all(a[1] < b[1] for a, b in zip(g, g[1:])))
    ok('colleges in the steps', [x[0] for x in g], [393, 319, 270, 288, 313, 116, 66, 32]); ok('colleges together', sum(x[0] for x in g), 1797)
    ok('public two-year colleges, middle one, at 3 or less', kinds()[0][0:2] + [kinds()[0][4]], [793, 3.0, 435])
    ok('asked by the government, percent', [SURVEY[i]['percent_who_reported_a_disability'] for i in (1, 3, 4)], ['20.8', '17.5', '25.0'])
    ok('Oregon, percent', [OREGON[k] for k in ('sped_poorest_percentile', 'sped_richest_percentile', 'plan504_percentile_95', 'plan504_percentile_5')], ['24.8', '6.8', '2.9', '1.5'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as h: h.write(x)
