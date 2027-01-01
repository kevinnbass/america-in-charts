#!/usr/bin/env python3
"""What one dollar over the line costs in 2027: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, hashlib, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import median
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def text(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def read(n): return list(csv.DictReader(text(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
def r(x, q='1'): return D(x).quantize(D(q), rounding=ROUND_HALF_UP)
def usd(x): x = D(x); return f'${x:,.2f}' if x != x.to_integral() else f'${x:,.0f}'
V = {x['key']: D(x['value']) for x in read('sources/rules.tsv')}
LINE = V['poverty_line_two'] * V['insurance_limit_percent'] / 100
SHARE = LINE * V['insurance_share_percent'] / 100
COUNTIES = []
for c in read('sources/two_cheapest_silver_plans_2027.tsv'):
    year = D(c['second_monthly']) * D(c['second_essential_percent']) / 100 * 12
    COUNTIES.append((c['state'], c['fips'], c['county'], year, year - SHARE))
LOSS = sorted(c[4] for c in COUNTIES)
CHECKS = [(int(x['year']), D(x['largest_monthly_check_one_person'])) for x in read('sources/ssi_monthly_check_1989_2027.tsv')]
STOPS = read('sources/ssi_suspensions_2015_2024.tsv')
FIVE = [  # who, the line, what is gone, dollars a year
    ('Health insurance, married couple, both 60', f'{usd(LINE)} of income in 2027', 'the whole premium tax credit, county in the middle', r(median(LOSS))),
    ('Supplemental Security Income, one disabled person', f'{usd(V["ssi_savings_limit"])} in savings', f'the check of {usd(V["ssi_month_2027"])}, if over the line in all twelve months', V['ssi_month_2027'] * 12),
    ('Earned income tax credit, couple with three children', f'{usd(V["credit_investment_limit"])} of investment income in 2027', 'the whole credit', V['credit_2027']),
    ('Medicare premium paid by Medicaid, one person', f'{usd(V["widow_income_2026"])} of income a month (limit for 2026)', f'the premium of {usd(V["medicare_premium_2027"])} a month', V['medicare_premium_2027'] * 12),
    ('Medicare surcharge, married couple', f'{usd(V["surcharge_line_couple"])} of income in 2025', 'first step of the surcharge, doctor and drug insurance, both spouses', (V['surcharge_part_b'] + V['surcharge_part_d']) * 24)]
def tables():
    states = sorted({c[0] for c in COUNTIES}); by = {s: [c[4] for c in COUNTIES if c[0] == s] for s in states}
    T = {'1_five_lines_2027.tsv': [('who', 'the_line', 'what_is_gone', 'dollars_a_year')] + FIVE,
         '2_health_insurance_by_county_2027.tsv': [('state', 'fips', 'county', 'second_cheapest_silver_plan_a_year', 'lost_with_one_dollar_more')] + [c[:3] + (r(c[3], '0.01'), r(c[4], '0.01')) for c in COUNTIES],
         '3_health_insurance_by_state_2027.tsv': [('state', 'counties', 'lowest', 'middle', 'highest')] + [(s, len(v), r(min(v)), r(median(v)), r(max(v))) for s, v in by.items()],
         '4_ssi_savings_limit_in_monthly_checks_1989_2027.tsv': [('year', 'savings_limit', 'largest_monthly_check', 'limit_in_checks')] + [(y, V['ssi_savings_limit'], m, r(V['ssi_savings_limit'] / m, '0.01')) for y, m in CHECKS],
         '5_ssi_checks_stopped_2015_2024.tsv': [('year', 'all_suspensions', 'too_much_in_savings_or_property', 'percent')] + [(x['year'], x['all_suspensions'], x['excess_resources'], r(D(x['excess_resources']) * 100 / D(x['all_suspensions']), '0.1')) for x in STOPS]}
    return {k: '\n'.join('\t'.join(map(str, row)) for row in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| {a} | {b} | {c} | {usd(d)} |' for a, b, c, d in FIVE]
    o += [f'| {y} | {usd(m)} | {r(V["ssi_savings_limit"] / m, "0.01")} |' for y, m in CHECKS]
    o += [f'| {x["year"]} | {int(x["excess_resources"]):,} | {int(x["all_suspensions"]):,} |' for x in STOPS]
    return o + [f'| {a} | {n} | {usd(lo)} | {usd(mid)} | {usd(hi)} |' for a, n, lo, mid, hi in (l.split('\t') for l in tables()['3_health_insurance_by_state_2027.tsv'].splitlines()[1:])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    page = text('README.md'); rows = [l for l in page.splitlines() if l.startswith('| ') and l[2:5] not in ('Who', 'Yea', 'Sta')]
    ok('rows of the tables on the page', rows == page_rows())
    ok('the five sums', [str(f[3]) for f in FIVE], ['29713', '12348', '8496', '2512.80', '2378.40'])
    ok('line and share of income for insurance', [LINE, r(SHARE)], [86560, 8846])
    ok('counties, States', [len(COUNTIES), len({c[1] for c in COUNTIES}), len({c[0] for c in COUNTIES})], [1984, 1984, 27])
    ok('cheapest county, dearest county', [r(LOSS[0]), r(LOSS[-1])], [15218, 68541])
    ok('at least half of the counties at $29,713 or more, rounded', 2 * sum(r(x) >= 29713 for x in LOSS) >= len(LOSS))
    ok('the credit is whole at the line', V['credit_earnings'] + V['credit_investment_limit'] < V['credit_shrinks_from'])
    ok('savings limit in monthly checks, 1989 and 2027', [str(r(2000 / CHECKS[0][1], '0.01')), str(r(2000 / CHECKS[-1][1], '0.01')), len(CHECKS)], ['5.43', '1.94', 39])
    ok('checks stopped, 2024', STOPS[-1]['excess_resources'], '85911')
    def sha(n):
        with open(f'{ROOT}/{n}', 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
    seal = [l.split(None, 1) for l in text('MANIFEST.sha256').splitlines()]
    ok('files changed since the page was made', [n for h, n in seal if sha(n) != h], [])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
