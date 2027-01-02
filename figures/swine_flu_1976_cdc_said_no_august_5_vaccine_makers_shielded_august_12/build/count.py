#!/usr/bin/env python3
"""The twelve days of August 1976: makes tables/twelve_days.tsv from sources/events.tsv and tests the days, the law and the quotations.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check study=FILE hunt=FILE alvarez=FILE   also looks up each quotation in a text that you saved yourself
Python 3, standard library only."""
import csv, hashlib, os, re, sys
from datetime import date, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
EV = {date.fromisoformat(r['day']): r for r in tsv('sources/events')}; QUO = tsv('sources/quotations'); SRC = {r['key']: r for r in tsv('sources')}
DAYS = [date(1976, 8, 1) + timedelta(i) for i in range(12)]
NO = next(d for d, r in EV.items() if r['on_the_card'].startswith('CDC')); SIGNED = next(d for d, r in EV.items() if 'signs' in r['on_the_card'])
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def table():
    a = [['day', 'weekday', 'days_after_the_cdc_said_no', 'what_happened', 'study_chapter_8', 'study_day_by_day', 'other_source']]
    for d in DAYS:
        r = EV.get(d); n = (d - NO).days
        a.append([str(d), f'{d:%A}', str(n) if n >= 0 else '', r['event'] if r else 'no event of this table', *((r[k] for k in ('study_chapter_8', 'study_day_by_day', 'other_source')) if r else ('', '', ''))])
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def plain(s):
    s = re.sub(r'\n\d+\s*\n+Copyright .*?\.html', '', s, flags=re.S)  # a page's foot and the next page's head
    s = re.sub('\u00ac\\s*', '', s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'}))
    return ' '.join(s.replace('to leam last', 'to learn last').split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/twelve_days.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    ok('days drawn', len(DAYS), 12); ok('days with an event', len(EV), 7); ok('every event is on a drawn day', set(EV) <= set(DAYS), True)
    ok('the CDC says no', str(NO), '1976-08-05'); ok('the law is signed', str(SIGNED), '1976-08-12'); ok('days between', (SIGNED - NO).days, 7)
    ok('August 1 is a Sunday', f'{DAYS[0]:%A}', 'Sunday'); ok('quotations', len(QUO), 18)
    with open(f'{ROOT}/{SRC["law"]["file"]}', 'rb') as f: ok('the law is the file of the list', hashlib.sha256(f.read()).hexdigest(), SRC['law']['sha256'])
    ok('premiums', '$8.5 million' in words(6), True); ok('risk', '1 in 105,000' in words(10), True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        with open(f'{ROOT}/tables/twelve_days.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
