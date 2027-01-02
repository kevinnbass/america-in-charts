#!/usr/bin/env python3
"""97 fresh strokes on paper: makes the tables from sources/numbers.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the passages; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(name):
    with open(f'{ROOT}/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = read('sources/numbers.tsv')
N = {(r['source'], r['what']): int(r['value']) for r in ROWS}
STROKE = [('old_stroke_in_the_record', 'The record shows an old stroke, not a fresh one'),
          ('nothing_in_the_record_supports_a_fresh_stroke', 'The record does not support a fresh stroke'),
          ('record_not_legible', 'The record could not be read'),
          ('old_stroke_with_one_sided_weakness_wrong_code', 'Weakness on one side from an old stroke, wrong code sent'),
          ('record_signed_by_a_pharmacist', 'Record signed by a pharmacist, which does not count'),
          ('record_not_located', 'The insurer could not locate the record')]
PLAN = [(r['what'], int(r['value'])) for r in ROWS if r['source'] == 'humana']
s = lambda k: N['stroke', k]
DERIVED = [('average payment for the stroke code, dollars a patient, 2021', round(s('paid_for_the_stroke_codes_dollars') / s('patients_in_the_group'))),
           ('average estimated payment after a home visit as the only record, dollars a patient, 2023', round(N['home', 'estimated_payments_2023_dollars'] / N['home', 'patients_with_one_home_visit_and_no_other_record_2022'])),
           ('earlier audits: stroke codes not supported, percent', round(100 * s('earlier_audits_not_supported') / s('earlier_audits_checked'), 1)),
           ('HumanaChoice: cases not supported, of 220', sum(v for _, v in PLAN))]
def tables():
    T = {'1_the_97_stroke_records.tsv': [['result', 'patients']] + [[l, s(k)] for k, l in STROKE] + [['All', sum(s(k) for k, _ in STROKE)], ['Fresh stroke confirmed', 0]],
         '2_humanachoice_11_kinds_of_diagnosis.tsv': [['kind', 'checked', 'not_supported_by_the_record', 'supported']] + [[k, 20, v, 20 - v] for k, v in sorted(PLAN, key=lambda x: -x[1])],
         '3_worked_out_here.tsv': [['what', 'value']] + [list(x) for x in DERIVED]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for k, l in STROKE: ok('page: ' + l, f'| {l} | {s(k)} |' in page)
    for k, v in PLAN: ok('page: ' + k, f'| {k} | {v} of 20 |' in page)
    ok('the six groups make 97', sum(s(k) for k, _ in STROKE), s('sampled'))
    ok('worked out here', [v for _, v in DERIVED], [1986, 4297, 96.7, 178])
    words = ' '.join(r['words'] for r in read('sources/passages.tsv'))
    for w in ('240,401', '477,460,953', '461,958,186', '1,146 of 1,185', '178 of the 220', '14,103', '$60.6 million', '88.8 million', '85 percent', '$22 billion', 'For 68 enrollees', 'For 22 enrollees'): ok('in the official words: ' + w, w in words)
    for w in ('240,401', '$461,958,186', '$1,986', '$4,297', '14,103', '88.8 million', '$22 billion', '1,146 of 1,185'): ok('on the page: ' + w, w in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
