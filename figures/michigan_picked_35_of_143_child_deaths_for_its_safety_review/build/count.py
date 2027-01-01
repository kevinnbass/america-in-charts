#!/usr/bin/env python3
"""Michigan's child death reviews: takes the numbers out of the passages in sources/passages.tsv and writes the tables.
  python3 build/count.py           writes the tables
  python3 build/count.py --check   counts again, compares the tables, the README and the sums; exit 1 when one digit has changed
  python3 build/count.py --check audit=FILE plan=FILE   also looks up each passage in a text that you made yourself (pdftotext -raw)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('sources/passages')}
def num(key, pattern): return int(re.search(pattern, PAS[key]['exact_words']).group(1))
N = dict(picked=num('picked', r'selected (\d+) MDHHS'), met=num('picked', r'all (\d+) MDHHS'), not_screened=num('not_screened', r'identified (\d+) child'),
         outside=num('outside', r'for (\d+) \('), outside_pct=num('outside', r'\((\d+)%\)'), no_review=num('not_completed', r'SSRs for (\d+) death'),
         improvements=num('improvements', r'outlines (\d+) '), errors=num('errors', r'for (\d+) \('), tested=num('errors', r'of (\d+) selected'), errors_pct=num('errors', r'\((\d+)%\)'))
N['not_picked'] = N['met'] - N['picked']; N['all_met'] = N['met'] + N['outside']
pct = lambda a, b: f'{100 * a / b:.1f}%'
def tables():
    t1 = [['deaths_that_met_the_rule', 'number', 'share_of_all_that_met_it', 'how_it_is_known', 'page_of_the_audit'],
          ['picked for a Safe Systems Review', N['picked'], pct(N['picked'], N['all_met']), 'the audit', '11'],
          ['in the pool, not picked', N['not_picked'], pct(N['not_picked'], N['all_met']), f"{N['met']} minus {N['picked']}", '11'],
          ['never screened by the office, no review', N['outside'], pct(N['outside'], N['all_met']), 'the audit', '11'],
          ['all that met the rule', N['all_met'], '100.0%', f"{N['met']} plus {N['outside']}", '11'],
          ['without a completed review', N['no_review'], pct(N['no_review'], N['all_met']), 'the audit', '1']]
    t2 = [['what', 'number', 'page_of_the_audit'], ['child deaths the office did not screen', N['not_screened'], '10'], ['of these, met the rule', N['outside'], '11'],
          ['reviews the auditors tested', N['tested'], '11'], ['of these, with wrong information', N['errors'], '11'], ['chances to improve in the report on the 2022 reviews', N['improvements'], '12'],
          ['full-time staff of the office on June 30, 2024', {'six': 6}[re.search(r'had (\w+) full-time', PAS['staff']['exact_words']).group(1)], '18']]
    t3 = [['year', 'alerts_of_child_deaths', 'reviews', 'report']]
    for k, y, r in (('count_2023_first', 2023, 'June 2024'), ('count_2023_second', 2023, 'June 2025'), ('count_2024', 2024, 'June 2025, "as of this date"')):
        t3.append([y, num(k, r'received (\d+) '), num(k, r'(?:completed|reviewing) (\d+) '), r])
    return {'1_deaths_that_met_the_rule': t1, '2_other_numbers_of_the_audit': t2, '3_the_departments_own_counts': t3}
text = lambda rows: '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, rows in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == text(rows), True)
    for k, v in dict(picked=35, met=143, not_picked=108, outside=27, not_screened=150, no_review=135, all_met=170, improvements=163, errors=6, tested=21).items(): ok(k, N[k], v)
    ok('the two ways to 135: not picked plus never screened', N['not_picked'] + N['outside'], N['no_review'])
    ok('27 of 150 in percent, as printed', round(100 * N['outside'] / N['not_screened']), N['outside_pct']); ok('6 of 21 in percent, as printed', round(100 * N['errors'] / N['tested']), N['errors_pct'])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    for r in tables()['1_deaths_that_met_the_rule'][1:]: ok('README row: ' + r[0], f'| {r[1]} | {r[2]} |' in readme, True)
    for r in tables()['3_the_departments_own_counts'][1:]: ok(f'README row: {r[0]}, {r[3]}', f'| {r[0]} | {r[1]} | {r[2]} |' in readme, True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = ' '.join(f.read().replace('\u2019', "'").split())
        for r in PAS.values():
            if r['source'] == k: ok(f"{k}: passage {r['key']} is in the text", r['exact_words'] in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    for n, rows in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(rows))
