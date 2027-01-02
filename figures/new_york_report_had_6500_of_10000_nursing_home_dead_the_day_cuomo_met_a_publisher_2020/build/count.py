#!/usr/bin/env python3
"""Two counts of the same dead, the days and the money: makes the tables from sources/passages.tsv and checks the page.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   reads the passages again, counts again; exit 1 on any difference"""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: Q = {r['key']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def words(k): return Q[k]['exact_words']
def nums(k, pat): return [float(x.replace(',', '')) for x in re.findall(pat, words(k))]
def day(k):
    m, d, y = re.search(r'(July|February) (\d+), (\d{4})', words(k)).groups(); return date(int(y), {'July': 7, 'February': 2}[m], int(d))
DRAFT, PUBLISHED = map(int, nums('two_counts', r'approximately ([\d,]+) deaths'))
LEFT_OUT = DRAFT - PUBLISHED
GUARANTEED = nums('guarantee', r'\$([\d.]+) million')[0]
PAID, LATER = nums('paid', r'\$([\d.]+) million')
def page(k): return Q[k]['printed_page']
def tables():
    t = {'1_two_counts.tsv': [['what', 'about', 'printed_page'], ['residents dead, wherever they died (in the draft)', DRAFT, page('two_counts')], ['residents dead inside the homes (in the published report)', PUBLISHED, page('two_counts')], ['left out (our subtraction)', LEFT_OUT, ''], ['left out, percent of the draft', f'{100 * LEFT_OUT / DRAFT:.0f}', '']],
         '2_the_days.tsv': [['day', 'what', 'printed_page'], [day('published'), 'the nursing home report is published', page('published')], [day('meeting'), 'the governor meets with a publisher about his book', page('meeting')], [day('auction'), 'the auction for the book begins', page('auction')], [day('winner'), 'the auction is won', page('winner')], [day('answer_to_legislature'), 'the legislators who had asked in August 2020 get an answer', page('answer_to_legislature')]],
         '3_the_money.tsv': [['what', 'million_dollars', 'printed_page'], ['guaranteed', f'{GUARANTEED:.2f}', page('guarantee')], ['of it paid by the time of publication', f'{PAID:.2f}', page('paid')], ['of it scheduled for October 2021 and October 2022', f'{LATER:.2f}', page('paid')]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('draft, published, left out', (DRAFT, PUBLISHED, LEFT_OUT), (10000, 6500, 3500))
    ok('the draft has the higher count', 'approximately 10,000' in words('draft'))
    ok('report and meeting on one day', (day('published'), day('meeting')), (date(2020, 7, 6),) * 2)
    ok('days from the meeting to the auction', (day('auction') - day('meeting')).days, 2)
    ok('guaranteed, and its two parts', (GUARANTEED, round(PAID + LATER, 2)), (5.2, 5.2))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: r = f.read()
    for x in (f'{DRAFT:,}', f'{PUBLISHED:,}', f'{LEFT_OUT:,}', f'${GUARANTEED} million', f'${PAID} million', f'${LATER} million'): ok('on the page: ' + x, x in r)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
