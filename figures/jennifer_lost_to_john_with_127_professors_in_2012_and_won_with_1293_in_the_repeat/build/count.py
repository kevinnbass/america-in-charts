#!/usr/bin/env python3
"""Counts every number of this page from sources/ and writes tables/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check report=FILE   also counts the two titles in the text of the report (pdftotext -layout report.pdf FILE)
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
T, RO, CI, QU = tsv('test_numbers'), tsv('repeat_rounds'), tsv('openalex_citations_by_year'), tsv('quotations')
def row(test, start): return next(r for r in T if r['test'] == test and r['measure'].startswith(start))
def edge(r): return (float(r['woman']) / float(r['man']) - 1) * 100
def words(n): return next(q['exact_words'] for q in QU if q['order'] == str(n))
def cited(col, a=2016, b=2026): return sum(int(r[col]) for r in CI if a <= int(r['year']) <= b)
A, B = 'citations_of_the_2012_test', 'citations_of_the_2015_test'
def months(a, b): a, b = date.fromisoformat(a), date.fromisoformat(b); return (b.year - a.year) * 12 + b.month - a.month - (b.day < a.day)
def tables():
    a = [['test', 'professors', 'measure', 'woman', 'man', 'unit', 'woman_against_man']]
    for r in T: a.append([r['test'], r['professors'], r['measure'], r['woman'], r['man'], r['unit'], f'{float(r["woman"]) / float(r["man"]):.2f} to 1' if r['test'] == '2015' else f'{edge(r):+.1f}%' if r['unit'].startswith('dollars') else f'{float(r["woman"]) - float(r["man"]):+.2f} points'])
    b = [['round', 'professors', 'invited', 'took_part_percent', 'hireable_jennifer', 'hireable_john']] + [[r['round'], r['professors'], r['invited'], f'{100 * int(r["professors"]) / int(r["invited"]):.2f}', r['hireable_jennifer'], r['hireable_john']] for r in RO]
    n, i = (sum(int(r[k]) for r in RO) for k in ('professors', 'invited')); b.append(['all three', n, i, f'{100 * n / i:.2f}', row('repeat', 'hireable')['woman'], row('repeat', 'hireable')['man']])
    c = [['years', A, B, 'times']]
    for s, e in ((2016, 2026), (2012, 2026)): c.append([f'{s} to {e}', cited(A, s, e), cited(B, s, e), f'{cited(A, s, e) / cited(B, s, e):.1f}'])
    return {'1_the_tests': a, '2_the_repeat_round_by_round': b, '3_citations': c}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == text(t), True)
    ok('2012, pay of Jennifer against John, percent', round(edge(row('2012', 'pay'))), -12); ok('repeat, pay, percent', round(edge(row('repeat', 'pay'))), 4)
    ok('2015, put the woman first, percent', row('2015', 'ranked')['woman'], '67.3')
    w = round(339 * .673); ok('2015, 228 of 339 gives the chi-square that the article prints', (w, round((2 * w - 339) ** 2 / 339, 2)), (228, 40.38))
    ok('repeat, professors', sum(int(r['professors']) for r in RO), 1293); ok('repeat, times the professors of 2012', round(1293 / 127, 1), 10.2)
    ok('repeat, Jennifer more hireable in every round', all(float(r['hireable_jennifer']) > float(r['hireable_john']) for r in RO), True)
    ok('repeat, fewer than one in ten took part in every round', all(int(r['professors']) / int(r['invited']) < .1 for r in RO), True)
    ok('pay scale of the repeat, 5.11 and 4.83 in dollars', (round(15000 + 5000 * 4.11), round(15000 + 5000 * 3.83)), (35550, 34150))
    ok('full months from the 2015 test to the report', months('2015-04-13', '2016-11-29'), 19)
    ok('citations 2016 to 2026', (cited(A), cited(B), round(cited(A) / cited(B), 1)), (3612, 501, 7.2)); ok('quotations', len(QU), 9)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = ' '.join(f.read().replace('\u2019', "'").split())
        ok('title of the 2012 test in the report', t.count("Science Faculty's Subtle Gender Biases Favor Male Students"), 3)
        ok('title of the 2015 test in the report', t.lower().count('national hiring experiments'), 0)
        for n in (1, 3, 4, 8, 9): ok(f'quotation {n} is in the report word for word', words(n).replace('\u2019', "'") in t.replace(' 82 ', ' '), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
