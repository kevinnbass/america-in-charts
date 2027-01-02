#!/usr/bin/env python3
"""New York City's therapy sessions without a record: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers in words; exit 1 on any difference
  python3 build/count.py --check follow_up_2026=FILE audit_2021=FILE   also finds every passage on its page in the two PDFs (needs pdftotext)
Python 3, standard library only."""
import csv, os, re, subprocess, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS, REC = {r['key']: r for r in tsv('passages')}, tsv('recommendations')
def words(k): return PAS[k]['exact_words']
def years():
    m = re.findall(r'(?:In|in) FY(\d{4}), there are no records of (\d+\.\d)%', words('by_year')); return [(f'{int(y) - 1}-{y[2:]}', float(p)) for y, p in m]
def total(): m = re.search(r'([\d,]+) \((\d+\.\d)%\)', words('all_years')); return int(m[1].replace(',', '')), float(m[2])
ORDER, ANS = ['implemented', 'partially implemented', 'not implemented'], ['agreed', 'under advisement', 'disagreed']
def status(a=None): c = Counter(r['status_in_2026'] for r in REC if a is None or r['answer_in_the_letter_of_2021'] in a); return [c[s] for s in ORDER]
def tables():
    n, p = total()
    t = {'1_sessions_without_a_record.tsv': [['school_year', 'percent_of_required_sessions_without_a_record', 'sessions_without_a_record']] + [[y, v, 'not printed'] for y, v in years()] + [['2022-23 to 2024-25', p, n]],
         '2_repairs_of_2021_by_answer_and_status.tsv': [['answer_in_the_letter_of_2021'] + [s.replace(' ', '_') for s in ORDER] + ['all']] + [[a, *status([a]), sum(status([a]))] for a in ANS] + [['all 30', *status(), sum(status())]],
         '3_all_30_repairs.tsv': [list(REC[0])] + [list(r.values()) for r in REC]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def plain(s): return ' '.join(s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split()).replace('Medicaid- claimable', 'Medicaid-claimable')
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('three school years', years(), [('2022-23', 15.9), ('2023-24', 16.3), ('2024-25', 16.5)])
    n, p = total(); ok('sessions without a record', (n, p), (1522, 16.2)); ok('one in', f'{100 / p:.1f}', '6.2')
    ok('required sessions that 1,522 and 16.2% point to', (round(n / .1625), round(n / .1615)), (9366, 9424))
    ok('all 30 repairs: made, in part, not', status(), [3, 8, 19]); ok('agreed in the letter of 2021', status(['agreed']), [3, 8, 10]); ok('agreed or under advisement, the 25 of the auditors', status(['agreed', 'under advisement']), [3, 8, 14])
    ok('the two repairs on missing records', [(r['answer_in_the_letter_of_2021'], r['status_in_2026']) for r in REC if r['number'] in ('19', '20')], [('agreed', 'not implemented')] * 2)
    ok('the sentence on the money', words('letter_money'), 'If a service was not provided, there is no Medicaid-claimable encounter and therefore, no foregone Medicaid revenue.')
    for k, f in files:
        for r in PAS.values():
            if r['file'] == k:
                t = subprocess.run(['pdftotext', '-layout', '-f', r['pdf_page'], '-l', r['pdf_page'], f, '-'], capture_output=True, text=True).stdout; ok(f"{k}, PDF page {r['pdf_page']}: {r['key']}", r['exact_words'] in plain(t))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
