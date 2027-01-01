#!/usr/bin/env python3
"""A refused refund and its two years: makes the tables from sources/passages.tsv, the exact words of the official documents.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference
  python3 build/count.py --check form=FILE audit=FILE   also looks up each passage in a text that you saved yourself (keys: sources.tsv)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = {r['key']: r for r in tsv('sources/passages')}
def words(k): return PAS[k]['exact_words']
def num(k, pat):
    m = re.search(pat, words(k)); assert m, (k, pat); return int(m[1].replace(',', ''))
YEARS = {'two': 2}[re.search(r'have (\w+) years', words('two_years'))[1]]; TWO = YEARS * 365
DAYS = num('days', r'was (\d+) days'); SHARE = 100 * DAYS / TWO
LETTERS, MISSING = num('letters', r'review of (\d+) notices'), num('letters', r'found that (\d+) \(')
NOTICES = num('notices', r'about ([\d,]+) notices'); REJECTED = num('rejected', r'rejected (\d+) taxpayer')
VISITS, OFFICES = num('visits', r'made (\d+) '), num('visits', r'visits to (\d+) '); NOFULL = num('not_helped', r'During (\d+) of')
WRONG, FULL = num('wrong', r'during (\d+) of'), num('wrong', r'of (\d+) \(')
def tables():
    a = [['what', 'number', 'unit', 'period', 'document', 'place']]
    def add(w, n, u, t, k): a.append([w, n, u, t, SRC[PAS[k]['source']]['what'], PAS[k]['place']])
    add('time to sue or be paid after the letter of refusal is mailed', YEARS, 'years', 'in the law', 'two_years')
    add('from the request for an appeal to the decision, average, all kinds of cases outside court', DAYS, 'days', 'October 1, 2024, through August 31, 2025', 'days')
    add('the same as a share of two years (730 days), our division', f'{SHARE:.1f}', 'percent', 'October 1, 2024, through August 31, 2025', 'days')
    add('letters refusing all or part of a refund claim, about', NOTICES, 'letters', 'fiscal year 2025', 'notices')
    add('letters in the random sample', LETTERS, 'letters', 'October 1, 2024, to July 31, 2025', 'letters')
    add('of these, letters with at least one of three things missing', MISSING, 'letters', 'October 1, 2024, to July 31, 2025', 'letters')
    add('protests over one pandemic business credit rejected because the two years were over', REJECTED, 'protests', 'IRS answer of December 1, 2025', 'rejected')
    add('unannounced visits by auditors', VISITS, 'visits', 'February 5 to May 1, 2025', 'visits'); add('IRS offices visited', OFFICES, 'offices', 'February 5 to May 1, 2025', 'visits')
    add('visits without full assistance', NOFULL, 'visits', 'February 5 to May 1, 2025', 'not_helped'); add('visits with full assistance', FULL, 'visits', 'February 5 to May 1, 2025', 'wrong')
    add('of these, visits with a wrong answer', WRONG, 'visits', 'February 5 to May 1, 2025', 'wrong')
    b = [['exact_words', 'document', 'day_of_the_document', 'place', 'address']] + [[p['exact_words'], SRC[p['source']]['what'], SRC[p['source']]['day_of_the_document'], p['place'], SRC[p['source']]['address']] for p in PAS.values()]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_every_number.tsv', a), ('2_every_passage.tsv', b))}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-'})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('days of an appeal, two years in days, share', (DAYS, TWO, f'{SHARE:.1f}'), (337, 730, '46.2')); ok('letters, with something missing', (LETTERS, MISSING), (100, 30))
    ok('letters of refusal, rejected protests', (NOTICES, REJECTED), (637000, 316)); ok('visits, offices', (VISITS, OFFICES), (91, 82))
    ok('wrong answers, full visits, percent', (WRONG, FULL, round(100 * WRONG / FULL)), (28, 61, 46)); ok('visits add up', FULL + NOFULL, VISITS)
    ok('the form: an appeal adds no time', words('form_appeal'), 'Requesting an appeal does not extend the two-year period.')
    ok('the form: no payment after the two years', 'the IRS cannot issue a refund' in words('form_end')); ok('the IRS page: even with a favorable decision', 'even if Appeals has already made a favorable decision' in words('favorable'))
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for n, q in PAS.items():
            if q['source'] == k: ok(f'{k}: passage "{n}" is in the saved text', plain(q['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
