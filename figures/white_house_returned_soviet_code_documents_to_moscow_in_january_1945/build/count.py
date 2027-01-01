#!/usr/bin/env python3
"""Makes tables/ from sources/passages.tsv and tests the days and words of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: ROWS = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['key']: r for r in ROWS}
def day(k): return date.fromisoformat(P[k]['day_of_the_event'])
def days(a, b): return (day(b) - day(a)).days
def timeline():
    a = [['day', 'days_before_the_memo', 'document', 'page', 'exact_words']]
    for r in sorted((r for r in ROWS if len(r['day_of_the_event']) == 10), key=lambda r: r['day_of_the_event']): a.append([r['day_of_the_event'], str(days(r['key'], 'memo_offer')), r['document'], r['page'], r['exact_words']])
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def history():
    a = [['what', 'document', 'page', 'exact_words']] + [[r['what'], r['document'], r['page'], r['exact_words']] for r in ROWS if len(r['day_of_the_event']) != 10]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
TABLES = {'1_days.tsv': timeline, '2_what_the_histories_say.tsv': history}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in TABLES.items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == t(), True)
    ok('days from the cable to the memo', days('cable', 'memo_offer'), 11)
    ok('days from the Moscow talk to the memo', days('talk', 'memo_offer'), 366)
    ok('passages', len(ROWS), 14)
    for k, w in {'order': 'obeyed a White House order to return them to the Soviet Embassy', 'bought': 'bought unidentified Soviet cryptographic documents', 'copies': 'CIA and NSA archives have no surviving copies', 'memo_offer': 'one of our agencies had run across certain material', 'memo_to': 'to General Fetin', 'cable': 'KALIBR expressed his readiness to help', 'cable_note': 'VIKTOR: Lt. Gen. P. M. FITIN.', 'camp': 'Probably LOS ALAMOS', 'hoover_money': 'reportedly paid to Nelson', 'hoover_browder': 'Earl Browder', 'browder': 'KGB agent and American Communist Party leader Earl Browder'}.items(): ok(k, w in P[k]['exact_words'], True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, t in TABLES.items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(t())
    sys.exit(check())
