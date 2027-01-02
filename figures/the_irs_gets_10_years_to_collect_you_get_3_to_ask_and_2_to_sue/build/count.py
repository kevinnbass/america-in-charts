#!/usr/bin/env python3
"""The time limits of the IRS and of the taxpayer: takes every number out of the passages in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, datetime as D, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PASS = rows('passages.tsv'); W = {r['key']: r['words'] for r in PASS}
def num(key, pattern): return int(re.search(pattern, W[key]).group(1).replace(',', ''))
COLLECT = num('ten', r'has (\d+) years'); CLAIM = num('three', r'^(\d+) years'); PAID = num('two_paid', r'^(\d+) years'); SUE = num('two', r'of (\d+) years')
OLD, NEW = num('six_to_ten', r'striking "(\d+) years'), num('six_to_ten', r'inserting "(\d+) years'); SINCE = num('history', r'In (\d{4})')
LETTERS, MISSING = num('letters', r'review of (\d+) notices'), num('letters', r'found that (\d+) \('); DAYS = num('days', r'was (\d+) days')
WRONG, FULL = num('visits', r'during (\d+) of'), num('visits', r'of (\d+) \('); NOHELP, VISITS = num('visits_all', r'During (\d+) of'), num('visits_all', r'of the (\d+) visits'); DOLLARS = num('couple_amount', r'\$([\d,]+)')
FIRST, SECOND, SUED = D.date(2011, 4, 4), D.date(2012, 5, 21), D.date(2014, 3, 24)
def plus(d, y): return d.replace(year=d.year + y)
def tables():
    T = {'1_three_time_limits.tsv': [['who', 'for_what', 'years', 'counted_from', 'law'],
            ['the IRS', 'to collect a tax', COLLECT, 'the day the tax is assessed', '26 U.S.C. 6502(a)(1)'],
            ['the taxpayer', 'to ask for a refund', CLAIM, f'the day the return was filed (or {PAID} years from the payment, if later)', '26 U.S.C. 6511(a)'],
            ['the taxpayer', 'to sue after a refusal', SUE, 'the day the refusal is mailed', '26 U.S.C. 6532(a)(1)']],
         '2_when_the_limits_came.tsv': [['limit', 'year', 'what_happened'], ['to collect', 1990, f'from {OLD} to {NEW} years'], ['to sue', SINCE, f'{SUE} years from the mailing of the refusal'], ['to ask', 1954, 'section 6511 in the tax code of 1954'], ['to ask', 1958, 'counted from the filing of the return instead of its due date'], ['to sue', 2026, 'pause during an appeal, for claims received after December 28, 2027']],
         '3_the_couple_of_2011.tsv': [['date', 'what'], [FIRST, 'first refusal mailed'], [SECOND, 'second letter, from the appeals office'], [plus(FIRST, SUE), 'two years from the first letter'], [SUED, 'the couple sues'], [plus(SECOND, SUE), 'two years from the second letter']],
         '4_other_numbers.tsv': [['what', 'number', 'of'], ['letters with something missing', MISSING, LETTERS], ['visits with full help and a wrong answer', WRONG, FULL], ['visits without full help', NOHELP, VISITS], ['average days of an appeal', DAYS, ''], ['dollars the couple asked for', DOLLARS, '']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(w, a, b=True): print('OK ' if a == b else 'BAD', w, a, '' if a == b else f'wanted {b}'); a == b or bad.append(w)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('years: collect, ask, paid, sue', [COLLECT, CLAIM, PAID, SUE], [10, 3, 2, 2]); ok('1990', [OLD, NEW], [6, 10]); ok('two years since', SINCE, 1932)
    ok('letters', [MISSING, LETTERS], [30, 100]); ok('visits', [WRONG, FULL, NOHELP, VISITS], [28, 61, 30, 91]); ok('visits add up', FULL + NOHELP, VISITS); ok('days', DAYS, 337); ok('dollars', DOLLARS, 7499)
    ok('the couple sued after the first two years and before the second', plus(FIRST, SUE) < SUED < plus(SECOND, SUE))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for s in (f'| The IRS, to collect a tax | **{COLLECT} years** |', f'| You, to ask for a refund | **{CLAIM} years** |', f'| You, to sue after a refusal | **{SUE} years** |', f'| **{MISSING} of {LETTERS}** |', f'| **{WRONG} of {FULL}** |', f'| **{DAYS} days** |', f'${DOLLARS:,}', f'from {OLD} to {NEW} years'): ok('on the page: ' + s, s in page)
    for r in PASS: ok('quoted right: ' + r['key'], r['words'] in page) if r['key'] in ('pause_irs', 'appeal', 'memo_sue', 'answer', 'erroneous') else None
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
