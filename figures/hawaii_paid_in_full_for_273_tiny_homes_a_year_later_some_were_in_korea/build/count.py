#!/usr/bin/env python3
"""The 273 tiny homes: writes tables/*.tsv from sources/numbers.tsv and sources/quotations.tsv and tests them.
  python3 build/count.py                      writes the tables, then tests
  python3 build/count.py --check              writes nothing; exit 1 when a digit has changed
  python3 build/count.py --check report=FILE  also finds every number and quotation on its page in the text of the report (pdftotext FILE.pdf FILE)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
NUM = {r['key']: r for r in tsv('sources/numbers')}; QUO = {r['key']: r for r in tsv('sources/quotations')}
def v(k): x = NUM[k]['value']; return int(x) if x.isdigit() else x
def day(k): return date.fromisoformat(v(k))
def pg(k): return NUM[k]['printed_page']
def tables():
    t = {}
    t['1_the_273_homes'] = [['day', 'what_happened', 'page_of_the_report'],
        [v('signed'), f"contract signed: design, build, transport and deliver {v('homes')} tiny homes, ${v('contract'):,}", '26 and 6'], [v('first_deadline'), 'first deadline', '26'],
        [v('extended_on'), f"deadline moved to {v('second_deadline')}", '26'], [v('paid_on'), f"paid in full, {(day('paid_on') - day('extended_on')).days} days after the deadline was moved", '26'],
        [v('second_deadline'), 'second deadline', '26'], [v('asked'), 'the coordinator on homelessness tells the auditor: most of the homes have come, some are in a yard on Oahu, others in Korea', '26']]
    t['2_paid_and_reported_cost'] = [['what', 'dollars', 'how_exact', 'page_of_the_report'], ['paid by the state', v('contract'), 'exact', pg('contract')],
        ["costs in the contractor's final report", v('reported_cost'), 'about', pg('reported_cost')], ['difference as the report prints it', v('over'), 'more than', pg('over')]]
    t['3_the_contractor'] = [['year', 'employees', 'revenue_dollars', 'note', 'page_of_the_report']] + [[y, v(f'employees_{y}'), v(f'revenue_{y}'), n, pg(f'revenue_{y}')] for y, n in
        ((2022, ''), (2023, 'about'), (2024, 'almost all from State contracts, including a $113 million contract for housing after the Maui fire, from another office'))]
    t['4_people_without_shelter'] = [['year', 'people', 'page_of_the_report']] + [[y, v(f'unsheltered_{y}'), pg(f'unsheltered_{y}')] for y in (2022, 2024, 2026)]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n' for n, rows in t.items()}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u02bb': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(report):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, s in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == s)
    ok('homes', v('homes'), 273); ok('days from the longer deadline to the payment', (day('paid_on') - day('extended_on')).days, 10)
    ok('days from the payment to the new deadline', (day('second_deadline') - day('paid_on')).days, 171)
    ok('paid less reported, in thousands, fits "more than $726,000"', 726 <= (v('contract') - v('reported_cost')) / 1000 <= 735)
    ok('fall in people without shelter 2024 to 2026, percent', round(100 * (v('unsheltered_2024') - v('unsheltered_2026')) / v('unsheltered_2024'), 1), 13.1)
    ok('growth of revenue 2023 to 2024, percent, to the hundred', round(100 * (v('revenue_2024') / v('revenue_2023') - 1), -2), 6400.0)
    for k, r in NUM.items():
        m = re.sub(r'[^\d.]', '', r['as_printed'].split(' to ')[-1 if k.endswith('2026') else 0]) if isinstance(v(k), int) else None
        if m: x = float(m) * (1e6 if 'million' in r['as_printed'] else 1); ok(f'{k}: value is the printed number', x in (v(k), float(f'{v(k)}')))
    if report:
        with open(report, encoding='utf-8') as f: pages = [plain(p) for p in f.read().split('\f')]
        for k, r in {**{f'number {k}': (r, r['as_printed']) for k, r in NUM.items()}, **{f'quotation {k}': (r, r['exact_words']) for k, r in QUO.items()}}.items():
            p = pages[int(r[0]['pdf_page']) - 1]; ok(f"{k}, page {r[0]['printed_page']}", plain(r[1]) in p)
    print('ALL OK' if not bad else f'{len(bad)} BAD: {bad}'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, s in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(s)
    sys.exit(check(next((x.split('=', 1)[1] for x in a if x.startswith('report=')), None)))
