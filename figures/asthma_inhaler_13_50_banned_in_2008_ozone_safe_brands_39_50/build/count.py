#!/usr/bin/env python3
"""The $13.50 inhaler: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SAID = {r['key']: r for r in rows('fda_rule_passages.tsv')}
T3 = {r['payer']: r for r in rows('fda_rule_table_3.tsv')}
CPI = {r['year']: float(r['all_items_1982_84_is_100']) for r in rows('price_index.tsv')}
STUDY = {r['what']: {k: float(r[k]) for k in ('dollars', 'low', 'high')} for r in rows('study_2015.tsv')}
GEN = rows('fda_generic_approvals.tsv')
def medicaid():
    """brand -> (inhalers, dollars), 2009, before rebates"""
    o = {}
    for r in rows('medicaid_2009_national_rows.tsv'):
        n, d = o.get(r['brand'], (0, 0)); o[r['brand']] = (n + float(r['grams_paid']) / float(r['grams_in_one_inhaler']), d + float(r['dollars_paid']))
    o['All three'] = tuple(sum(v[i] for v in o.values()) for i in (0, 1)); return o
def rise(a=None, b=None):
    """own cost per prescription, 2004 to right after the ban, percent, after inflation"""
    return 100 * ((b or STUDY['right_after_the_ban']['dollars']) / ((a or STUDY['2004']['dollars']) * CPI['2008'] / CPI['2004']) - 1)
def tables():
    m = medicaid()
    T = {'1_price_of_one_inhaler_first_half_2004.tsv': [['payer', 'banned_generic_dollars', 'ozone_safe_brands_dollars', 'difference_dollars']] + [[k, r['generic_cfc'], r['ozone_safe_hfa'], r['difference']] for k, r in T3.items()],
         '2_medicaid_paid_per_inhaler_2009.tsv': [['brand', 'inhalers', 'dollars_paid', 'dollars_per_inhaler', 'in_dollars_of_2004']] + [[k, round(n), f'{d:.2f}', f'{d / n:.2f}', f'{d / n * CPI["2004"] / CPI["2009"]:.2f}'] for k, (n, d) in m.items()],
         '3_own_cost_per_prescription_private_insurance.tsv': [['what', 'dollars_as_printed', '2004_price_in_dollars_of_2008', 'rise_percent_after_inflation'], ['2004', '13.60', f'{13.60 * CPI["2008"] / CPI["2004"]:.2f}', ''], ['right after the ban', '25.00', '', f'{rise():.0f}']],
         '4_gas.tsv': [['what', 'metric_tons'], ['these inhalers, a year', 1200], ['world use in 1986', 1100000], ['share percent', f'{100 * 1200 / 1100000:.2f}']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for k, r in T3.items(): ok('page row ' + k, f"${r['generic_cfc']} | ${r['ozone_safe_hfa']} | ${r['difference']} |" in page)
    for k, (n, d) in medicaid().items(): ok('page row ' + k, f'| {k} | {n:,.0f} | ${d / n:.2f} | ${d / n * CPI["2004"] / CPI["2009"]:.2f} |' in page)
    for k in ('who_gets_it', 'rewards', 'asked_to_wait', 'not_forced'): ok('words on the page: ' + k, SAID[k]['words'].rstrip('.') in page)
    ok('differences add up', all(abs(float(r['ozone_safe_hfa']) - float(r['generic_cfc']) - float(r['difference'])) < .006 for r in T3.values()))
    ok('the two prices of the card', [round(2 * float(T3['Total Market'][k])) / 2 for k in ('generic_cfc', 'ozone_safe_hfa')], [13.5, 39.5])
    ok('rounded prices in the rule', '$13.50' in SAID['prices']['words'] and '$39.50' in SAID['prices_hfa']['words'])
    ok('uninsured users, million: 5 million inhalers, 4 each', 5 / 4, 1.25)
    ok('extra a year each by the FDA footnotes, dollars', (5e6 - 3e5) * 25 / 1.25e6, 94.0)
    ok('the same with the coupons taken off, dollars', round(((5e6 - 3e5) * 25 - 4.5e5 * 10) / 1.25e6, 2), 90.4)
    ok('Medicaid 2009, dollars per inhaler', round(medicaid()['All three'][1] / medicaid()['All three'][0], 2), 37.98)
    ok('own cost after inflation, percent', round(rise()), 61)
    ok('own cost at the ends of the ranges, still over half', rise(STUDY['2004']['high'], STUDY['right_after_the_ban']['low']) > 50)
    ok('own cost if the study had already taken out inflation, percent', round(100 * (25 / 13.6 - 1)), 84)
    ok('first approval of a generic', min(r['approved'] for r in GEN), '2020-02-24')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
