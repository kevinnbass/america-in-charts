#!/usr/bin/env python3
"""Counts the days from each claim to the note of The New York Times and writes the two tables.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
CASES = tsv('sources/cases')
def days(c): return (date.fromisoformat(c['note']) - date.fromisoformat(c['printed'])).days
def out(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    return {'days_to_the_note': out([('case', 'printed', 'what_was_printed', 'where_that_day_stands', 'note', 'days')] + [(c['case'], c['printed'], c['what_was_printed'], c['where_that_day_stands'], c['note'], days(c)) for c in CASES]),
            'four_confessions': out([('note', 'case', 'whom_it_had_believed', 'words_of_the_note', 'marked_on_the_card')] + [(c['note'], c['case'], c['whom_it_had_believed'], c['card_line'], c['marked']) for c in CASES])}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 60 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'tables/{n}.tsv is as counted', f.read() == t, True)
    ok('days', [days(c) for c in CASES], [570, 888, 953, 6])
    ok('years of the notes', [c['note'][:4] for c in CASES], ['2000', '2004', '2020', '2023'])
    ok('from the first note to the last, in years', int(CASES[-1]['note'][:4]) - int(CASES[0]['note'][:4]), 23)
    ok('from the sentence of the court to the first note, in days', (date.fromisoformat(CASES[0]['note']) - date(2000, 9, 13)).days, 13)
    p = ' '.join(r['exact_words'] for r in tsv('sources/passages') if r['key'].startswith('nyt'))
    for c in CASES: ok(f"{c['case']}: the marked words stand in the note", c['marked'] in p and c['marked'] in c['card_line'], True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
