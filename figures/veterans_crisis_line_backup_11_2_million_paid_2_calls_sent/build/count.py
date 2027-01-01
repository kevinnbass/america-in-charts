#!/usr/bin/env python3
"""Takes every number out of the word-for-word passages in sources/passages.tsv and writes the tables.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check review=FILE inspection=FILE   also looks up each passage in the text of the two
      reports that you saved yourself (pdftotext -layout REPORT.pdf FILE)
Python 3, standard library only."""
import csv, hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: P = {r['key']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
PASSAGES_SHA256 = '19deb8a8de16029d7e64c3a08828bcbaf0cd8ddc653c2959d6b80a0bb663f2ff'
WORD = {'two': 2, 'four': 4, 'eight': 8}
def words(k): return P[k]['exact_words']
def pick(k, pattern):
    m = re.search(pattern, words(k))
    if not m: sys.exit(f'STOP: passage {k} no longer says {pattern}')
    return m[1]
def dollars(k, pattern): return round(float(pick(k, pattern).replace(',', '')) * (1e6 if 'million' in pattern else 1))
AWARD = dollars('award', r'\$([\d.]+) million'); BACKUP = dollars('backup_share', r'\$([\d.]+) million'); SHARE = int(pick('backup_share', r'\((\d+) percent\)'))
PAID = dollars('paid', r'\$([\d.]+) million'); QUESTIONED = dollars('questioned', r'\$([\d,]+) in'); APRIL = dollars('april', r'\$([\d.]+) million')
SETTLED = dollars('settlement', r'\$([\d,]+) in'); ALL = dollars('total', r'\$([\d.]+) million'); BILLS = int(pick('bills', r'universe of (\d+) invoices')); BILLED = dollars('bills', r'\$([\d.]+) million')
OLD = WORD[pick('calls_old', r'(\w+) calls were').lower()]; NEW = WORD[pick('calls_new', r'^(\w+) calls were').lower()]
DUTY = int(pick('duty', r'(\d+) percent')); STAFF = int(pick('staff', r'(\d+) staff')); FULL = int(pick('staff', r'(\d+) call responders')); LATE = WORD[pick('staff_late', r'until (\w+) months')]
def page(k): return P[k]['printed_page']
def tables():
    m = [['what', 'dollars', 'period_or_day', 'how_the_report_says_it', 'page'],
         ['whole contract (also routing and online chat), one base year and four option years', AWARD, 'awarded April 2019', '$32.5 million', page('award')],
         ['part of it for backup call responders', BACKUP, 'the same', f'about $20.5 million ({SHARE} percent)', page('backup_share')],
         ['paid for backup the contractor did not provide, by the end of April 2023', APRIL, 'to April 30, 2023', 'about $9.2 million', page('april')],
         ['paid for backup the contractor did not provide, all', PAID, 'mid-July 2022 through June 2023', 'about $11.2 million', page('paid')],
         ['settlement for ending the backup part', SETTLED, 'termination memorandum June 28, 2023', '$677,575', page('settlement')],
         ['both together', ALL, '', 'about $11.9 million', page('total')],
         ['all backup invoices', BILLED, 'dated July 2022 through June 2023', f'{BILLS} invoices, about $11.5 million', page('bills')]]
    c = [['when', 'calls_sent_to_the_hired_backup', 'what_the_report_adds', 'page'],
         ['July 9, 2022, old subcontractor', OLD, 'before the new subcontractor started', page('calls_old')],
         ['August 2022, new subcontractor', NEW, 'probably not answered, judging by the length of each call', page('calls_new')],
         ['the rest of mid-July 2022 through June 2023', 0, 'no transfers with the exception of the two calls in August', page('calls_none')]]
    w = [['day', 'what_happened', 'exact_words', 'report', 'page']] + [[r['day'], r['what'], r['exact_words'], r['report'], r['printed_page']] for r in P.values() if r['day']]
    w[1:] = sorted(w[1:], key=lambda r: r[0])
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_money', m), ('2_calls_sent', c), ('3_who_knew_what_when', w))}
def plain(s): return re.sub(r'\s+', ' ', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'}))).strip()
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources/passages.tsv', 'rb') as f: ok('the passages are unchanged', hashlib.sha256(f.read()).hexdigest() == PASSAGES_SHA256, True)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('paid, text and appendix C', PAID, QUESTIONED); ok('paid + settlement, in tenths of a million', round((PAID + SETTLED) / 1e5), round(ALL / 1e5))
    ok('share of the contract', round(100 * BACKUP / AWARD), SHARE); ok('calls sent to the new backup', NEW, 2); ok('duty in percent', DUTY, 10)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for r in P.values():
            if r['report'] == k: ok(f'{k}, page {r["printed_page"]}: {r["key"]} stands there', all(plain(x) in t for x in r['exact_words'].split('[next page]')), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
