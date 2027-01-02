#!/usr/bin/env python3
"""The dates and the exact words of the rulings: makes tables/*.tsv from sources/*.tsv and tests what the post says.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check ruling=FILE death=FILE wax=FILE range=FILE hip=FILE sum=FILE
                                   also looks up each quotation in a text of the ruling that you saved yourself
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/passages'); DAT = tsv('sources/dates')
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def long(d): x = date.fromisoformat(d); return f'{x:%B} {x.day}, {x.year}'
def digits(a, b): return sum(x != y for x, y in zip(a, b))
def days(r): return abs((date.fromisoformat(r['right_date']) - date.fromisoformat(r['date_given'])).days)
def months(a, b): return (b[0] - a[0]) * 12 + b[1] - a[1]
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    a = [['what', 'in_the_claim', 'should_have_said', 'digits_wrong']]
    a += [[r['what'], long(r['date_given']), long(r['right_date']), digits(r['date_given'], r['right_date'])] for r in DAT if r['key'] == 'ruling']
    b = [['ruling_of', 'court_and_case', 'what', 'date_given', 'right_date', 'days_off', 'where_it_was_wrong', 'outcome']]
    b += [[SRC[r['key']]['date'], SRC[r['key']]['court_and_case'], r['what'], r['date_given'], r['right_date'], days(r), r['where_it_was_wrong'], r['outcome']] for r in sorted(DAT, key=lambda r: SRC[r['key']]['date'])]
    c = [['order', 'what_it_shows', 'exact_words', 'court_and_case', 'address']]
    c += [[q['order'], q['what_it_shows'], q['exact_words'], SRC[q['source_key']]['court_and_case'], SRC[q['source_key']]['address']] for q in QUO]
    return {'1_dates_in_the_claim': text(a), '2_wrong_dates_in_four_cases': text(b), '3_exact_words': text(c)}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    mine = [r for r in DAT if r['key'] == 'ruling']
    ok('dates in the claim', [r['date_given'] for r in mine], ['2022-01-20', '2022-06-09'])
    ok('right dates', [r['right_date'] for r in mine], ['2023-01-20', '2023-06-09'])
    ok('digits wrong in each date', [digits(r['date_given'], r['right_date']) for r in mine], [1, 1])
    for r in mine: ok('the claim has ' + long(r['date_given']), long(r['date_given']) in words(2), True); ok('the lawyer gave ' + long(r['right_date']), long(r['right_date']) in words(3), True)
    ok('months from November 2023 to February 2024', months((2023, 11), (2024, 2)), 3)
    ok('days off in the other cases', {r['key']: days(r) for r in DAT if r['key'] != 'ruling'}, {'death': 2, 'wax': 5, 'hip': 8})
    ok('well taken', 'The point is well taken.' in words(9), True); ok('harsh', "'harsh," in words(12), True); ok('quotations', len(QUO), 26)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
