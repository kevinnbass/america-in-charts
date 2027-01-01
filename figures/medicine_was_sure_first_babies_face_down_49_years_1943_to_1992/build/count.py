#!/usr/bin/env python3
"""Years between an advice and the day it was taken back, and the numbers beside them (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv from sources/
  python3 build/count.py --check   counts again and compares with the tables, the passages and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
WORDS = {int(r['id']): r['words'] for r in read('sources/passages.tsv')}
def advice():
    o = [dict(r, years=int(r['taken_back']) - int(r['given'])) for r in read('sources/advice.tsv')]
    return sorted(o, key=lambda r: -r['years'])
def num(i, pattern): return re.search(pattern, WORDS[i]).group(1).replace(',', '').replace(' ', '')
def numbers():
    return [('peanuts, trial: allergic at five, kept away, percent', num(18, r'([\d.]+)% of the avoidance'), 18), ('peanuts, trial: allergic at five, ate them, percent', num(18, r'([\d.]+)% of the consumption'), 18),
            ('aspirin, 2022: trials', num(23, r'^(\d+) random'), 23), ('aspirin, 2022: people in them', num(23, r'involving ([\d,]+)'), 23), ('aspirin, 2022: age from which starting was advised against', num(22, r'adults (\d+) years'), 22),
            ('hormones, trial: women', num(11, r'^(\d+) post'), 11), ('hormones, trial: average age, years', num(14, r'was (\d+) years'), 14),
            ('stomach sleeping: odds against back sleeping, studies to 1970', num(2, r'\(OR\) ([\d.]+)'), 2), ('infant deaths that might have been prevented, Europe, USA and Australasia, at least', num(4, r'at least (\d+ \d+)'), 4), ('the same, United Kingdom, over', num(4, r'over (\d+ \d+)'), 4),
            ('crib deaths (SIDS) in the United States, 1992', num(6, r'from ([\d,]+) per'), 6), ('crib deaths (SIDS) in the United States, 2004', num(6, r'to ([\d,]+) per'), 6)]
def tables():
    a = [['advice', 'given', 'taken_back', 'years', 'given_by', 'taken_back_by', 'kind']] + [[r[k] for k in ('advice', 'given', 'taken_back', 'years', 'given_by', 'taken_back_by', 'kind')] for r in advice()]
    b = [['what', 'number', 'passage']] + [list(x) for x in numbers()]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_years_until_taken_back.tsv', a), ('2_the_other_numbers.tsv', b))}
def page_rows(): return [f"| {r['advice']} | {r['given']} | {r['taken_back']} | {r['years']} | {r['given_by']} | {r['taken_back_by']} |" for r in advice()] + [f'| {w} | {n} | {p} |' for w, n, p in numbers()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in page_rows(): ok('on the page: ' + r[:60], r in page)
    ok('years', [(r['given'], r['taken_back'], r['years']) for r in advice()], [('1943', '1992', 49), ('1992', '2002', 10), ('2000', '2008', 8), ('2009', '2016', 7), ('1995', '2001', 6)])
    ok('numbers', [n for _, n, _ in numbers()], ['17.2', '3.2', '13', '161680', '60', '16608', '63', '2.93', '50000', '10000', '5000', '2246'])
    ok('years named in the passages', all(y in WORDS[i] for y, i in (('1943', 3), ('1988', 3), ('1992', 5), ('1995', 24))))
    ok('every passage has a source with an address', {r['source'] for r in read('sources/passages.tsv')} <= {r['key'] for r in read('sources.tsv') if r['address'].startswith('https://')})
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
