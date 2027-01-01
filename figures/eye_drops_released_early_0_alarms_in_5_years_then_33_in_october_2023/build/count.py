#!/usr/bin/env python3
"""Counts the recalled bottles and the germ results again from sources/.
  python3 build/count.py           writes tables/
  python3 build/count.py --check   writes nothing; exit 1 when a number has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
REC, GERM, PAS = tsv('sources/recall_entries_event_93357.tsv'), tsv('sources/germ_results_form_483.tsv'), tsv('sources/passages.tsv')
def level(l, col): return sum(int(r[col] or 0) for r in GERM if r['level'] == l)
OLD, NEW = 'last_five_years', 'read_october_16_to_18_2023'
def words(start): return next(p['words'] for p in PAS if p['words'].startswith(start))
def tables():
    by = {}
    for r in REC: a = by.setdefault(r['brand'], [0, 0]); a[0] += 1; a[1] += int(r['bottles'])
    one = [['what', OLD, NEW]] + [[f'action level, {r["where"]}', r[OLD], r[NEW]] for r in GERM if r['level'] == 'action']
    one += [['action level, all', level('action', OLD), level('action', NEW)], ['alert level, all', level('alert', OLD), level('alert', NEW)]]
    two = [['brand', 'recall_entries', 'bottles']] + [[b, *v] for b, v in sorted(by.items(), key=lambda x: -x[1][1])]
    two += [['all', len(REC), sum(int(r['bottles']) for r in REC)]]
    return {'1_germ_results': one, '2_recalled_bottles_by_brand': two}
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def check():
    bad = 0; t = tables()
    def ok(what, got, want):
        nonlocal bad; print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); bad += got != want
    for n, r in t.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == text(r), True)
    ok('action level, five years', level('action', OLD), 0); ok('action level, inspection', level('action', NEW), 33)
    ok('alert level, five years', level('alert', OLD), 4); ok('alert level, inspection', level('alert', NEW), 6)
    ok('all results over a limit, inspection', level('action', NEW) + level('alert', NEW), 39)
    ok('recall entries', len(REC), 22); ok('bottles', sum(int(r['bottles']) for r in REC), 3518460)
    ok('Equate bottles', sum(int(r['bottles']) for r in REC if r['brand'].startswith('Equate')), 33984)
    ok('classes', sorted({r['class'] for r in REC}), ['Class I'])
    ok('customer request', 'due to a customer request they released the product for distribution before the studies were completed' in words('Your QU released'), True)
    ok('three months', 'only three months of accelerated stability data' in words('was released with'), True)
    print('ALL OK' if not bad else f'{bad} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, r in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(r))
    sys.exit(check())
