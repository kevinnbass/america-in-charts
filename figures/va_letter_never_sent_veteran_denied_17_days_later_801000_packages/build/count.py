#!/usr/bin/env python3
"""The letters that VA packed and didn't send: takes every number out of sources/ and makes the tables.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, writes nothing; exit 1 on any difference
  python3 build/count.py --check REPORT=FILE STATUS=FILE   also looks up each passage and each row of Table B.1 in the text of the report (pdftotext -raw FILE.pdf) and of its page that you saved yourself
Needs Python 3 and nothing else."""
import csv, os, re, sys
from datetime import datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {r['key']: r for r in tsv('sources/passages')}; B1 = tsv('sources/report_table_b1'); STATE = tsv('sources/status_on_2027_01_01')
def say(k): return ROWS[k]['exact_words']
def one(k, rx):
    m = re.findall(rx, say(k))
    if len(m) != 1: sys.exit(f'BAD {k}: {rx} fits {len(m)} times')
    return m[0]
def num(s): return int(s.replace(',', ''))
def day(k): return datetime.strptime(one(k, r'^On (\w+ \d+, \d{4}),'), '%B %d, %Y').date()
PACKED, DENIED = day('CASE_LETTER'), day('CASE_DENIED'); DAYS = (DENIED - PACKED).days
NEW, DRAFT = num(one('POPULATION', r'([\d,]+) new packages')), num(one('POPULATION', r'([\d,]+) draft packages')); ALL = NEW + DRAFT
NOBODY, SOME, GAP, REST = [num(r['estimate']) for r in B1]; LOW, HIGH = num(B1[2]['lower_limit']), num(B1[2]['upper_limit'])
def k(n): return f'{round(n, -3):,}'
def tables():
    T = {'1_one_case_in_days.tsv': [['date', 'what_happened', 'page'], [PACKED, 'the letter to a former employer is packed, with name and address, and never sent', 8], [DENIED, 'the claim is denied', 8], [f'{DAYS} days', 'between the two', '']],
         '2_packages_still_new_or_draft.tsv': [['status_on_2022_11_10', 'packages'], ['new, no recipient entered', NEW], ['draft for at least one recipient', DRAFT], ['together', ALL]],
         '3_what_became_of_them_estimates.tsv': [['result', 'estimate', 'lower_limit_90_percent', 'upper_limit_90_percent', 'in_the_sample_of_96', 'percent_of_the_packages']] + [[r['final_disposition'], num(r['estimate']), num(r['lower_limit']), num(r['upper_limit']), r['sample_count'], f'{100 * num(r["estimate"]) / ALL:.1f}'] for r in B1]}
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in T.items()}
def flat(s): return re.sub(r'[\s-]+', '', s)
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('days from the packed letter to the denial', DAYS, 17); ok('new, draft, together', [NEW, DRAFT, ALL], [470359, 1635399, 2105758])
    ok('nobody, some only, gap, rest', [NOBODY, SOME, GAP, REST], [375027, 425684, 800711, 1305047]); ok('nobody and some only make the gap', NOBODY + SOME == GAP); ok('gap and rest make all packages', GAP + REST == ALL)
    ok('limits of the gap', [LOW, HIGH], [596449, 1004972]); ok('the sample adds up', [int(r['sample_count']) for r in B1], [19, 18, 37, 59]); ok('the gap in percent of the packages', f'{100 * GAP / ALL:.1f}', '38.0')
    ok('limits are the estimate and its margin, within 1', all(abs(num(r['estimate']) - num(r['margin_of_error']) - num(r['lower_limit'])) <= 1 and abs(num(r['estimate']) + num(r['margin_of_error']) - num(r['upper_limit'])) <= 1 for r in B1))
    ok('state of the recommendations', [(r['status'], r['closure_date']) for r in STATE], [('Open', ''), ('Closed-Implemented', '1/12/2026')])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the numbers in the README', [x for x in [f'{DAYS} days', *(f'| {n:,} |' for n in (NEW, DRAFT, ALL, NOBODY, SOME, GAP, REST)), f'{LOW:,} to {HIGH:,}'] if x not in page], [])
    for s, p in files:
        with open(p, encoding='utf-8') as f: t = flat(f.read())
        for r in ROWS.values():
            if r['source'] == s: ok(f'{r["key"]} is in the saved text', flat(r['exact_words']) in t)
        if s == 'REPORT':
            for r in B1: ok('row of Table B.1 is in the saved text', all(v in t for v in list(r.values())[1:5]))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
