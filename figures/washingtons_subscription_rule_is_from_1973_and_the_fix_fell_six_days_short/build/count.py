#!/usr/bin/env python3
"""The years of the rule on canceling: the days between the dates, counted again.
  python3 build/count.py                  writes tables/2_spans.tsv from tables/1_dates.tsv
  python3 build/count.py --check          counts again, compares, and tests the numbers in README.md and ALT.txt
  python3 build/count.py --papers FOLDER  looks every passage of sources/passages.txt up in the original files (names and addresses: sources.tsv; needs pdftotext)
Standard library only."""
import csv, html, os, re, subprocess, sys
from datetime import date
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
flat = lambda s: ' '.join(s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('``', '"').replace("''", '"').split())

def dates():
    return {r['key']: date.fromisoformat(r['day']) for r in csv.DictReader(open(f'{ROOT}/tables/1_dates.tsv', encoding='utf-8'), delimiter='\t')}

def spans():
    d = dates(); n = lambda a, b: (d[b] - d[a]).days
    rows = [['span', 'from', 'to', 'days', 'years']]
    for what, a, b in (('the rule of 1973, to the last day of 2026', 'rule_1973', 'last_day'), ('parts of the fix in force (not the one on canceling), to the day the court threw it out', 'fix_in_force', 'court'),
                       ('from the ruling to the day companies had to make canceling easy', 'court', 'deadline'), ('writing the fix, first notice to publication', 'first_notice', 'fix_published'),
                       ('from the first notice to the ruling', 'first_notice', 'court')):
        rows.append([what, d[a].isoformat(), d[b].isoformat(), n(a, b), f'{n(a, b)/365.25:.1f}'])
    return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'

def check():
    bad = 0
    def ok(what, good):
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what)
    t = spans(); ok('the spans counted again are the same', read(f'{ROOT}/tables/2_spans.tsv') == t)
    v = [r.split('\t') for r in t.strip().split('\n')[1:]]
    ok('53 full years, 175 days, 6 days, 5.1 years, 5.8 years', [int(float(v[0][4])), int(v[1][3]), int(v[2][3]), v[3][4], v[4][4]] == [53, 175, 6, '5.1', '5.8'])
    m, a = flat(read(f'{ROOT}/README.md')), flat(read(f'{ROOT}/ALT.txt'))
    for f, s, words in (('README', m, ('175 days', '53 years', 'six days before', 'took five years to write', 'no more than 25 sellers', '2,106 days', 'more than 16,000 comments', 'more than 90 a day', '$2.5 billion')), ('ALT', a, ('5 years to write', '53 years', 'six days before', '25 sellers', 'July 14, 2025'))):
        for w in words: ok(f'{f} says: {w}', w in s)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(d):
    bad = 0; cache = {}; n = None
    def text(f):
        if f not in cache:
            p = f'{d}/{f}'
            s = subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True, check=True).stdout if f.endswith('.pdf') else html.unescape(re.sub(r'<[^>]+>', '', read(p)))
            s = re.sub(r'(?m)^\s*\d{1,2}\s{2,}', ' ', s) if f == 'amazon_order_490.pdf' else s
            cache[f] = flat(s)
        return cache[f]
    for l in read(f'{ROOT}/sources/passages.txt').split('\n'):
        if l.startswith('# '): n = l[2:].split(' ')[0]
        elif l.strip():
            good = flat(l) in text(n); bad += not good; print('OK  ' if good else 'BAD ', f'{n}: {l[:70]}')
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: open(f'{ROOT}/tables/2_spans.tsv', 'w', encoding='utf-8').write(spans()); print('written'); sys.exit()
    bad = check() if '--check' in a else 0
    if '--papers' in a: bad += papers(a[a.index('--papers') + 1])
    sys.exit(bool(bad))
