#!/usr/bin/env python3
"""The Times, its freelance writers and OpenAI: makes tables/ from sources/ and tests every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check tasini=FILE complaint=FILE ...   also looks up each quotation in a text that you saved yourself
Python 3, standard library only."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; QUO = tsv('sources/passages'); EV = tsv('sources/events'); PRICE = tsv('sources/price_list_2005')
NUM = {r['what']: float(r['value']) for r in tsv('sources/numbers')}
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def years(a, b): a, b = date.fromisoformat(a), date.fromisoformat(b); return b.year - a.year - ((b.month, b.day) < (a.month, a.day))
def gap(): return years(SRC['tasini']['date'], SRC['complaint']['date'])
def in_2023(x): return x * NUM['cpi_2023'] / NUM['cpi_2005']
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    return {'1_what_happened.tsv': text([['date', 'what_happened', 'source', 'address']] + [[e['date'], e['what_happened'], SRC[e['key']]['source'], SRC[e['key']]['address']] for e in EV]),
            '2_price_list_of_the_2005_settlement.tsv': text([['class', 'who', 'pays', 'place']] + [[r[k] for k in ('class', 'who', 'pays', 'place')] for r in PRICE]),
            '3_passages.tsv': text([['date', 'who', 'exact_words', 'place', 'source', 'address']] + [[q['date'], q['who'], q['exact_words'], q['place'], SRC[q['key']]['source'], SRC[q['key']]['address']] for q in QUO])}
def plain(s): return ''.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('whole years from the ruling to the complaint', gap(), 22)
    ok('votes', [int(NUM['justices_for']), int(NUM['justices_against'])], [7, 2])
    ok('$60 of 2005 in dollars of 2023', round(in_2023(60)), 94); ok('top of the cheapest class', PRICE[-1]['pays'], '$60')
    ok('years from the ruling to the checks, rounded', round((date(2018, 4, 26) - date(2001, 6, 25)).days / 365.25), 17)
    ok('average check', round(NUM['paid_to_writers_dollars'] / NUM['writers_paid']), 3791)
    ok('all that the companies paid', int(NUM['paid_to_writers_dollars'] + NUM['legal_fees_and_costs_dollars'] + NUM['claims_administration_dollars']), 14251000)
    ok('articles not in the Times', int(NUM['articles_in_the_case'] - NUM['articles_in_the_times']), 9)
    for e in EV: ok('on the page: ' + e['date'], e['what_happened'] in page)
    for r in PRICE: ok('on the page: ' + r['pays'][:40], r['pays'] in page)
    for s in ('$9,456,000', '2,494', '$3,791', '$94', '115,000', '27,000', '41,000', '$3,906,000', '$889,000', '7 to 2'): ok('on the page: ' + s, s in page)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['key'] == k: ok(f'{k}: passage {q["order"]} is in the saved text', plain(q['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
