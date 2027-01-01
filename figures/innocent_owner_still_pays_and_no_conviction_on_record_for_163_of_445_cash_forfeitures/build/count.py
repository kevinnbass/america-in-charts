#!/usr/bin/env python3
"""Counts Minnesota's cash forfeitures and spending from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, os, sys
from statistics import median
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def cash(year): return read(f'minnesota_{year}_state_cash_rows.tsv')
def text(p):
    with open(f'{ROOT}/{p}', encoding='utf-8') as f: return f.read()
def group(year, conv):
    r = [x for x in cash(year) if conv is None or x['conviction'] == conv]; net = [int(float(x['net_to_be_shared'])) for x in r]
    return [len(r), sum(x['contested'] == '0' for x in r), sum(x['how_started'] == 'Administrative' for x in r), sum(x['crime'].startswith('Controlled substance') for x in r), sum(net), int(median(net)) if median(net) == int(median(net)) else median(net)]
def spending():
    r = read('minnesota_2025_spending_by_agency.tsv'); return [sum(int(float(x[k])) for x in r) for k in ('victim_reparations', 'salaries', 'total_spent')] + [len(r)]
def tables():
    T = {'1_cash_forfeitures_by_conviction.tsv': [['year', 'conviction_on_record', 'records', 'not_contested', 'started_by_notice', 'drug_cases', 'net_dollars', 'median_net_dollars']] + [[y, n] + group(y, c) for y in (2025, 2024) for n, c in (('no', '0'), ('yes', '1'), ('all', None))]}
    v, s, t, n = spending(); T['2_forfeiture_money_spent_2025.tsv'] = [['what', 'dollars', 'percent_of_all']] + [['Salaries', s, f'{100 * s / t:.1f}'], ['Victim Reparations', v, f'{100 * v / t:.1f}'], ['All spending', t, '100.0']]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in x) + '\n' for k, x in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    a, z, b = group(2025, None), group(2025, '0'), group(2025, '1')
    ok('2025: all, none, a conviction', [a[0], z[0], b[0]], [445, 163, 282]); ok('2025 none: not contested, started by notice, drugs', z[1:4], [152, 158, 161])
    ok('2025 none: net dollars, median', z[4:], [803877, 2374]); ok('2025 all: net dollars', a[4], 2257884)
    ok('2024: all, none', [group(2024, None)[0], group(2024, '0')[0]], [512, 191]); ok('spending: victims, salaries, all, agencies', spending(), [28055, 494273, 7109908, 525])
    page = text('README.md')
    for s in (f'| No conviction on record | {z[0]} | {z[1]} | ${z[4]:,} |', f'| A conviction on record | {b[0]} | {b[1]} | ${b[4]:,} |', f'| All | {a[0]} | {a[1]} | ${a[4]:,} |', '$494,273', '$28,055', '$7,109,908', '191 of 512'): ok('on the page: ' + s, s in page)
    q = {r['key']: r['words'] for r in read('passages.tsv')}; import json; c = json.loads(text('build/card.json'))['passage'][0]['text'].replace('==', '')
    ok('the card has the words of the law', q['mn_innocent_owner'].startswith(c[:-4])); ok('the title page quotes the law', 'until the innocent owner pays' in q['mn_innocent_owner'] and 'until the innocent owner pays' in page)
    for k in ('mn_warning', 'ca_premium', 'us_fees', 'watts_rule'): ok('words on the page: ' + k, q[k] in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
