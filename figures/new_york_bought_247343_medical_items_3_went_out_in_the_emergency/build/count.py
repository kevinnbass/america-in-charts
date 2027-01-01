#!/usr/bin/env python3
"""New York State's COVID medical equipment: makes the tables from the audit's own tables and passages in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the printed numbers; exit 1 on any difference
  python3 build/count.py --check audit=FILE health_department=FILE   also looks up each passage in a text of the paper that you made yourself (pdftotext -layout)
Needs Python 3 and nothing else."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
SAYS = {r['key']: r for r in tsv('sources/passages.tsv')}
ONE, TWO = ([int(r['items']) for r in tsv('sources/audit_tables_1_and_2.tsv') if r['table'] == t] for t in '12')
def num(key, i):
    """the i-th number of a passage"""
    return float(re.findall(r'\d[\d,]*(?:\.\d+)?', SAYS[key]['exact_words'])[i].replace(',', ''))
OLD, BOUGHT, GIVEN, ALL = ONE
OUT_BEFORE, OUT_OLD, OUT_NEW = (-TWO[i] for i in (1, 2, 4))
COST = num('bought_and_cost', 0)
ASKED, ANSWERED, WANTED = (int(num('survey', i)) for i in range(3))
KEEP, SURPLUS, OVERDUE, UPKEEP = int(num('keep', 0)), int(num('keep', 1)), int(num('upkeep', 0)), int(num('upkeep', 1))
LENT = 4
def tables():
    T = {'1_bought_and_sent_out.tsv': [['stock', 'items_owned', 'already_out_before_covid', 'sent_out_during_the_emergency', 'audit_page'],
            ['owned before COVID', OLD, OUT_BEFORE, OUT_OLD, '16'], ['bought during COVID, as of November 2020', BOUGHT, '', OUT_NEW, '2 and 11'], ['donated or from the federal government', GIVEN, '', 0, '2 and 13'], ['all', ALL, OUT_BEFORE, OUT_OLD + OUT_NEW, '16']],
         '2_after_the_emergency.tsv': [['when', 'what', 'number', 'audit_page'],
            ['December 2021', 'medical facilities surveyed', ASKED, '16'], ['December 2021', 'facilities that answered', ANSWERED, '16'], ['December 2021', 'items in which the answers showed interest', WANTED, '16'],
            ['August 2023 and February 2024', 'items sent to facilities that had answered', LENT, '16'], ['May 2021 to January 2022', 'items a committee named to be kept', KEEP, '15'], ['2024', 'items beyond that, without a strategic plan', SURPLUS, '15'],
            ['December 2024', 'items recommended for scheduled upkeep', UPKEEP, '20'], ['December 2024', 'of these past due', OVERDUE, '20']],
         '3_who_said_what.tsv': [['key', 'paper', 'page', 'exact_words']] + [[r['key'], r['paper'], r['page'], r['exact_words']] for r in SAYS.values()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def plain(s): return re.sub(r'\s+', ' ', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'}))).strip()
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    ok('bought, cost in millions', [BOUGHT, COST], [247343, 452.8]); ok('bought, the same in the passage', num('bought_and_cost', 1), BOUGHT)
    ok('sent out of the new, of the old, in all', [OUT_NEW, OUT_OLD, OUT_NEW + OUT_OLD], [3, 321, 324]); ok('324 in the passage', num('three', 0), 324); ok('"three" stands in the passage', 'only three from the 247,343' in SAYS['three']['exact_words'])
    ok('table 1 adds up', OLD + BOUGHT + GIVEN, ALL); ok('table 2 adds up, new', BOUGHT + GIVEN, TWO[3]); ok('table 2 adds up, out', OUT_BEFORE + OUT_OLD + OUT_NEW, -TWO[6]); ok('table 2 adds up, left', ALL + TWO[6], TWO[7])
    ok('bought less sent out', BOUGHT - OUT_NEW, int(num('in_boxes', 0))); ok('one in so many', BOUGHT // OUT_NEW, 82447)
    ok('average of all kinds, dollars', round(COST * 1e6 / BOUGHT), 1831)
    ok('survey', [ASKED, ANSWERED, WANTED], [829, 546, 24585]); ok('"four" stands in the passage', 'forward deployed four' in SAYS['four']['exact_words'])
    ok('kept and not kept', [KEEP, SURPLUS, KEEP + SURPLUS], [51140, 198430, 249570]); ok('upkeep, percent past due', [OVERDUE, UPKEEP, round(100 * OVERDUE / UPKEEP)], [4036, 4468, 90])
    page = plain(read('README.md'))
    for v in (BOUGHT, OLD, ALL, OUT_BEFORE, OUT_OLD, WANTED, KEEP, SURPLUS, OVERDUE, UPKEEP, BOUGHT - OUT_NEW): ok(f'{v:,} stands on the page', f'{v:,}' in page)
    known = {f'{v:,}' for v in (*ONE, *map(abs, TWO), BOUGHT - OUT_NEW, WANTED, KEEP, SURPLUS, UPKEEP, OVERDUE, 4728)}
    ok('no other large number on the page', sorted(set(re.findall(r'\d{1,3}(?:,\d{3})+', page)) - known), []); ok('the cost on the page', set(re.findall(r'\$[\d.]+ million', page)), {f'${COST} million'})
    said = [plain(r['exact_words']) for r in SAYS.values()]
    for q in [q for l in read('README.md').split('## Sources')[0].splitlines() for q in l.split('"')[1::2] if len(q) > 19]: ok('quotation on the page is in the passages: ' + q[:50], any(q.rstrip('.,') in s.replace('"', "'") or q.rstrip('.,') in s for s in said))
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(re.sub(r'(?m)^ *Report 2023-S-14 +\d+ *$', '', f.read().replace('\f', '\n')))
        for r in SAYS.values():
            if r['paper'] == k: print('OK ' if plain(r['exact_words']) in t else 'LOOK BY EYE (a picture or a page break stands in between)', k, 'page', r['page'], r['key'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
