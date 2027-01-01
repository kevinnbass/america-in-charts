#!/usr/bin/env python3
"""Sentences for killing a wife or a husband, 1988: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {r['key']: r for r in read('spouse_murder_1988_numbers.tsv')}; OTHER = read('newer_and_other_counts.tsv')
def n(key, who): return float(ROWS[key][who])
def show(r, who): return r[who] + ('%' if r['unit'].startswith('percent') else ' years' if r['unit'] == 'years' else ' months' if r['unit'] == 'months' else '')
def gap(key): return n(key, 'husbands') - n(key, 'wives')
def tables():
    T = {'1_husbands_and_wives_1988.tsv': [['what', 'husbands', 'wives', 'unit', 'page']] + [[r['what'], r['husbands'], r['wives'], r['unit'], r['where']] for r in ROWS.values()],
         '2_gap_in_years.tsv': [['group', 'husbands_years', 'wives_years', 'gap_years', 'husbands_for_each_year_of_wives']] + [[g, ROWS[k]['husbands'], ROWS[k]['wives'], f'{gap(k):g}', f"{n(k, 'husbands') / n(k, 'wives'):.2f}"] for g, k in (('all sent to prison', 'years'), ('pleaded guilty', 'years_plea'), ('not attacked or threatened', 'free_years'))],
         '3_other_counts.tsv': [list(OTHER[0])] + [list(r.values()) for r in OTHER]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f"| {r['what'][0].upper() + r['what'][1:]} | {show(r, 'husbands')} | {show(r, 'wives')} | {r['where']} |" for r in ROWS.values()] + [f"| {r['paper']} | {r['what']} | {show(r, 'men')} | {show(r, 'women')} |" for r in OTHER]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if got != want or got is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for name, x in tables().items():
        with open(f'{ROOT}/tables/{name}', encoding='utf-8') as f: ok('table ' + name, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith('| ') and not l.startswith(('| What', '| Paper'))] == page_rows())
    ok('average years', [n('years', w) for w in ('husbands', 'wives')], [16.5, 6.0])
    ok('not attacked: convicted, years', [n(k, w) for k in ('free_convicted', 'free_years') for w in ('husbands', 'wives')], [88.0, 86.0, 17.0, 7.0])
    ok('gap, all and not attacked', [gap('years'), gap('free_years')], [10.5, 10.0])
    ok('jury: acquitted', [n('jury_acquitted', w) for w in ('husbands', 'wives')], [0.0, 27.0])
    ok('540 defendants', n('defendants', 'husbands') + n('defendants', 'wives'), 540.0)
    ok('238 tried', n('tried', 'husbands') + n('tried', 'wives'), 238.0)
    ok('431 convicted', n('convicted_people', 'husbands') + n('convicted_people', 'wives'), 431.0)
    ok('convicted people agree with the shares, within 1 point', all(abs(100 * n('convicted_people', w) / n('defendants', w) - n('convicted', w)) < 1 for w in ('husbands', 'wives')))
    ok('the men stand higher in every count of sentences', all(float(r['men']) > float(r['women']) for r in OTHER))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--rows' in sys.argv: print('\n'.join(page_rows())); sys.exit()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for name, x in tables().items():
        with open(f'{ROOT}/tables/{name}', 'w', encoding='utf-8') as f: f.write(x)
