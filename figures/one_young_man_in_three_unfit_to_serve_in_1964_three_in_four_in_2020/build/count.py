#!/usr/bin/env python3
"""Unfit to serve, 1964 and 2020: makes the tables from the numbers as printed in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the files; exit 1 on any difference"""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
N = {r['key']: float(r['value']) for r in rows('numbers_as_printed.tsv')}
REASONS = [(r['reason'], int(r['men_percent']), int(r['women_percent'])) for r in rows('reasons_2020_slide_9.tsv')]
def unfit(who, year): return round(100 - N[f'{who}_eligible_{year}'])
def tables():
    T = {'1_one_in_three_and_three_in_four.tsv': [['year', 'who', 'rule', 'unfit_percent'],
            ['1964', 'every young man turning 18', 'the draft, if all had been examined', 'about 33'],
            ['2020', 'young men 17 to 24', 'volunteers, without a waiver', unfit('male', 2020)],
            ['2020', 'young women 17 to 24', 'volunteers, without a waiver', unfit('female', 2020)]],
         '2_qualified_2013_and_2020.tsv': [['who', 'qualified_2013_percent', 'qualified_2020_percent', 'change_points']] +
            [[w, int(N[f'{k}_eligible_2013']), int(N[f'{k}_eligible_2020']), int(N[f'{k}_eligible_2020'] - N[f'{k}_eligible_2013'])] for w, k in (('young men', 'male'), ('young women', 'female'), ('all', 'all'))],
         '3_reasons_in_2020.tsv': [['reason', 'young_men_percent', 'young_women_percent']] + [list(r) for r in REASONS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {r} | {m}% | {w}% |' for r, m, w in REASONS]
def sha(p):
    with open(p, 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of reasons on the page', [l for l in page if l in page_rows()], page_rows())
    ok('unfit in 2020, men and women', [unfit('male', 2020), unfit('female', 2020)], [75, 79])
    ok('the four parts of 1958 to 1960 make the whole', round(N['medical_only'] + N['mental_only'] + N['both'] + N['administrative'], 1), N['computed_1958_1960'])
    ok('half a million of 1,400,000 is about a third', 33 <= 100 * 500000 / 1400000 <= 36)
    ok('reasons of the men add to more than 75, so they overlap', sum(r[1] for r in REASONS) > 75)
    ok('men by reason', [r[1] for r in REASONS], [36, 34, 29, 17, 9, 7, 4]); ok('women by reason', [r[2] for r in REASONS], [28, 37, 37, 32, 9, 4, 7])
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['file_here'].endswith('briefing.pdf'): ok('the briefing is the file of the address', sha(f"{ROOT}/sources/{r['file_here']}"), r['sha256_of_the_official_file'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
