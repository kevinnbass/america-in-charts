#!/usr/bin/env python3
"""California's rides to the doctor: takes every number out of the auditor's own sentences and makes the tables.
  python3 build/count.py                       writes tables/*.tsv
  python3 build/count.py --check               counts again, compares with the tables and with the numbers of the page; exit 1 on any difference
  python3 build/count.py --check report=FILE   also finds each passage on its page in a text of the report that you made with: pdftotext -layout 2025-605-Report.pdf FILE
Python 3, standard library only."""
import csv, os, re, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['key']: r for r in tsv('passages.tsv')}
WORD = {'one': 1, 'nine': 9, 'two': 2, 'five': 5}
def num(s): return WORD[s] if s in WORD else D(s.replace(',', ''))
def get(key, rx):
    m = re.search(rx, P[key]['words'])
    if not m: sys.exit(f'BAD {key}: {rx} is not in the passage')
    return [num(x) for x in m.groups()]
vehicles, people, long_trips, miles = get('day', r'only (\w+) vehicle .* trips for (\d+) beneficiaries on a single day, (\w+) of which individually exceeded (\d+) miles')
auditor_miles, others = get('miles', r'more than ([\d,]+) miles on that day .* other (\d+) trips')
over_paid, allowed = get('rate', r'rate of \$([\d.]+) per mile instead of the \$([\d.]+) per mile')
trip_miles, months = get('daily', r'more than (\d+) miles to a single beneficiary during a (\w+)-month period')
extra_one, = get('extra', r'more than \$([\d,]+) in claims')
claimed, = get('total', r'more than \$(\d+) million')
providers, = get('many', r'more than (\d+) transportation providers')
too_much, = get('sum', r'nearly \$(\d+) million more than the allowable rate')
referrals, = get('file', r'already had (\w+) referrals')
RATES = [(r['kind'], D(r['dollars_per_mile'])) for r in tsv('rates_2024_25.tsv')]
SPEED = auditor_miles / 24
def tables():
    day = [['what', 'number', 'how_the_report_says_it', 'page'],
        ['vehicles on the enrollment papers', vehicles, 'only one', 19], ['patients billed for on a single day', people, '35', 19],
        ['of these, trips longer than 340 miles each', long_trips, 'nine', 19], ['miles of these nine trips, driven separately', auditor_miles, 'more than 3,000', 19],
        ['nine times 340 miles', long_trips * miles, 'our arithmetic', 19], ['other trips the same day', others, '26', 19],
        ['miles an hour for 3,000 miles in 24 hours', SPEED, 'our arithmetic', 19], ['miles billed for one patient almost every day', trip_miles, 'more than 300, five months', 19],
        ['dollars paid above the allowed rate for that patient', extra_one, 'more than $105,000', 19], ['million dollars claimed in fiscal year 2024-25, all patients', claimed, 'more than $11 million', 19],
        ['referrals already on file with the state', referrals, 'two', 19]]
    rate = [['kind_of_vehicle', 'allowed_dollars_per_mile_2024_25', 'ambulance_rate_divided_by_this_rate', 'above_the_allowed_rate_when_billed_as_ambulance']] + [[k, v, f'{RATES[2][1] / v:.2f}', RATES[2][1] - v] for k, v in RATES]
    all_ = [['what', 'number', 'how_the_report_says_it', 'page'], ['ride providers that billed the nonemergency ambulance rate for other vehicles', providers, 'more than 130', 17], ['million dollars received above the allowed rate, fiscal year 2024-25', too_much, 'nearly $31 million', 17]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_one_driver.tsv', day), ('2_rates_per_mile_2024_25.tsv', rate), ('3_all_providers.tsv', all_))}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2011': '-', '\u2013': '-', '\u2010': '-'})).split())
def check(report):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('vehicles, patients, long trips, other trips', [int(x) for x in (vehicles, people, long_trips, others)], [1, 35, 9, 26]); ok('long and other trips make all patients', long_trips + others == people)
    ok('nine trips of 340 miles pass 3,000', (int(long_trips * miles), long_trips * miles > auditor_miles), (3060, True)); ok('miles an hour', SPEED, 125)
    ok('miles for one patient, months', (int(trip_miles), months), (300, 5)); ok('dollars for that patient', int(extra_one), 105000); ok('millions claimed', int(claimed), 11)
    ok('three other providers, millions together', [int(x) for x in get('three_others', r'shows three providers who collectively billed more than \$(\d+) million')], [11])
    ok('providers, millions too much', (int(providers), int(too_much)), (130, 31)); ok('referrals', referrals, 2)
    ok('rates', [str(v) for _, v in RATES], ['1.30', '1.50', '3.55']); ok('the text and the table of rates agree', (over_paid, allowed), (RATES[2][1], RATES[0][1])); ok('too much per mile for a car', str(over_paid - allowed), '2.25')
    if report:
        with open(report, encoding='utf-8') as f: pages = [plain(p) for p in f.read().split('\f')]
        for k, r in P.items(): ok(f'passage {k} is on page {r["page"]}', r['words'] in pages[int(r['page']) - 1])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check(next((x.split('=', 1)[1] for x in a if x.startswith('report=')), None)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
