#!/usr/bin/env python3
"""The general's two reports: makes the three tables from sources/ and tests every quotation, number and day.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check hirabayashi_1987=FILE hirabayashi_1986=FILE   also looks up each passage in a text of the ruling that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); CHG = tsv('sources/changes'); DAY = tsv('sources/days'); NUM = tsv('sources/numbers')
def plain(s):
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2014': ' ', '\u2013': ' '}))
    return ' '.join(re.sub(r'(\w)- (\w)', r'\1\2', ' '.join(s.split())).replace('for-tuitiously', 'fortuitously').split())
def has(key, words, where=None): return any(p['source_key'] == key and (where is None or p['where'] == where) and plain(words) in plain(p['exact_words']) for p in PAS)
def change(page, kind): return next(c['exact_words'] for c in CHG if (c['page_of_the_report'], c['kind']) == (page, kind))
def days(a, b): return (date.fromisoformat(b) - date.fromisoformat(a)).days
def rows(h, body): return '\n'.join('\t'.join(r) for r in [h] + body) + '\n'
def tables():
    return {'what_was_struck_and_what_was_put_in': rows(['page_of_the_report', 'kind', 'exact_words', 'where_printed'], [[c['page_of_the_report'], c['kind'], c['exact_words'], c['where_printed']] for c in CHG]),
            'day_by_day': rows(['date', 'what_happened', 'days_since_the_curfew_ruling', 'source', 'where'], [[d['date'], d['what_happened'], str(days('1943-06-21', d['date'])) if len(d['date']) == 10 else '', SRC[d['source_key']]['source'], d['where']] for d in DAY]),
            'numbers': rows(['number', 'what', 'source', 'where'], [[n['number'], n['what'], SRC[n['source_key']]['source'], n['where']] for n in NUM])}
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    for c in CHG:
        for k, w in (('hirabayashi_1986', 'pp. 1451-1452'), ('hirabayashi_1987', 'part II.C')): ok(f'page {c["page_of_the_report"]}, {c["kind"]}: both courts print it, {k}', has(k, c['exact_words'], w), True)
    for d in DAY:
        if d['words_to_find']: ok(f'{d["date"]}: the words stand there', has(d['source_key'], d['words_to_find'], d['where']), True)
    for n, want in zip(NUM, (112000, 70000, 55, 74000, 64000)):
        ok(n['what'], int(n['number']), want); ok('  the words stand there', has(n['source_key'], n['words_to_find'], n['where']), True)
        said = re.search(r'\d+,\d{3}', n['words_to_find'])
        if said: ok('  same number as in the words', int(said[0].replace(',', '')), int(n['number']))
    ok('the struck line', 'It was not that there was insufficient time' in change('9', 'struck'), True)
    ok('the line put in', change('iii', 'put in').endswith('Their loyalties were unknown, and time was of the essence.'), True)
    for w in ('gave him only a few selected pages', 'doctored the documentary record', 'tried to destroy all copies', 'under cover of war', 'simply does nothing of the kind', 'without knowledge of the existence of the original version'): ok(f'1987 ruling: "{w}"', has('hirabayashi_1987', w), True)
    ok('days from the curfew ruling to the burning paper', days('1943-06-21', '1943-06-29'), 8); ok('days from the burning paper to the removal ruling', days('1943-06-29', '1944-12-18'), 538)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}, {q["where"]}, {q["what"]}: in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
