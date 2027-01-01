#!/usr/bin/env python3
"""What a wedding costs in 2027: makes the tables from the official rows in sources/ (Python 3 alone).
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
def usd(x): return f'${r(x):,}'
V = {x['key']: D(x['value']) for x in read('sources/rules.tsv')}
AGES = (30, 40, 50, 60); PAY = D(50000)
LINE = {n: V[f'poverty_line_{n}'] * V['insurance_line_percent'] / 100 for n in ('one', 'two')}
def help_one(price):
    """help for ONE unmarried person who earns PAY (between 300 and 400 percent of the poverty line): the price of the plan minus the share of income"""
    assert 3 * V['poverty_line_one'] <= PAY <= LINE['one']; return max(D(0), price - PAY * V['insurance_share_percent'] / 100)
HELP_MARRIED = D(0) if 2 * PAY > LINE['two'] else None     # over 400 percent of the line for two there is no credit
COUNTIES = [(c['state'], c['fips'], c['county'], {a: D(c[f'monthly_age_{a}']) * D(c['essential_percent']) / 100 * 12 for a in AGES}) for c in read('sources/second_cheapest_silver_plan_2027.tsv')]
LOSS = {a: sorted(2 * help_one(c[3][a]) - HELP_MARRIED for c in COUNTIES) for a in AGES}
def tax(pay, who):
    """federal income tax on pay alone, standard deduction, no children"""
    left, low, t = max(D(0), pay - V[f'standard_deduction_{who}']), D(0), D(0)
    assert left <= V[f'bracket22_{who}']
    for edge, rate in (('bracket10', 10), ('bracket12', 12), ('bracket22', 22)):
        high = V[f'{edge}_{who}']; t += max(D(0), min(left, high) - low) * rate / 100; low = high
    return t
def refund(pay, children, who):
    """what comes back on a return with children: (earned income tax credit, child tax credit, tax before credits)"""
    assert pay >= V['eitc_earnings']
    credit = max(D(0), V['eitc_two_children' if children == 2 else 'eitc_three_children'] - max(D(0), pay - V[f'eitc_shrinks_{who}']) * V['eitc_shrinks_percent'] / 100)
    owed = tax(pay, who); used = min(owed, V['child_credit'] * children)
    paid = min(V['child_credit'] * children - used, V['child_credit_paid_out'] * children, (pay - V['child_credit_from']) * V['child_credit_percent'] / 100)
    return credit, used + paid, owed
def net(x): return x[0] + x[1] - x[2]
LOW = D(24000); ONE, BOTH = refund(LOW, 2, 'single'), refund(2 * LOW, 4, 'married')
HIGH = D(100000); SAVES = tax(HIGH, 'single') + tax(D(0), 'single') - tax(HIGH, 'married')
WEDDING = [   # who, what, unmarried, married
    ('Two people, both 60, $50,000 each', 'help with health insurance, middle county', 2 * help_one(median(c[3][60] for c in COUNTIES)), HELP_MARRIED),
    ('Widow of a soldier, under 55', 'monthly check from Veterans Affairs, twelve months', V['widow_month'] * 12, D(0)),
    ('Two parents, $24,000 and two children each', 'federal tax refund', 2 * net(ONE), net(BOTH)),
    ('Two people on Supplemental Security Income', 'largest federal checks, twelve months', 2 * V['ssi_month_one'] * 12, V['ssi_month_couple'] * 12),
    ('One salary of $100,000, the other person earns nothing', 'federal income tax, shown as a minus', -tax(HIGH, 'single'), -tax(HIGH, 'married'))]
STATE_TAX = V['state_tax_2026'] * V['state_tax_growth_percent'] / 100
LINES = [   # rule, one unmarried person, married couple, unit
    ('Health insurance help ends above this income', LINE['one'], LINE['two'], '$'), ('Earned income tax credit starts to shrink (with children)', V['eitc_shrinks_single'], V['eitc_shrinks_married'], '$'),
    ('Largest monthly check, Supplemental Security Income', V['ssi_month_one'], V['ssi_month_couple'], '$'), ('Savings allowed, Supplemental Security Income', V['ssi_savings_one'], V['ssi_savings_couple'], '$'),
    ('Income at which Social Security starts to be taxed', V['benefit_tax_line_one'], V['benefit_tax_line_couple'], '$'), ('Loss on stocks that counts against other income', V['stock_loss'], V['stock_loss'], '$'),
    ('State and local taxes that can be deducted (limit before it shrinks)', STATE_TAX, STATE_TAX, '$'), ('Weeks of leave for a newborn, both at one employer', V['leave_weeks'], V['leave_weeks'], ''),
    ('Standard deduction', V['standard_deduction_single'], V['standard_deduction_married'], '$'), ('End of the 12 percent tax bracket', V['bracket12_single'], V['bracket12_married'], '$')]
def unit(x, u): return u + f'{r(x):,}'
ENDED = read('sources/checks_ended_2023.tsv'); PARENTS = int(ENDED[0]['checks_ended']); DISABLED = sum(int(x['checks_ended']) for x in ENDED[1:])
def tables():
    by = {s: [2 * help_one(c[3][60]) for c in COUNTIES if c[0] == s] for s in sorted({c[0] for c in COUNTIES})}
    T = {'1_what_a_wedding_costs_2027.tsv': [('who', 'what', 'unmarried_a_year', 'married_a_year', 'change_a_year')] + [(a, b, r(u), r(m), r(m - u)) for a, b, u, m in WEDDING],
         '2_lines_for_one_and_for_two.tsv': [('rule', 'one_unmarried_person', 'two_unmarried_people', 'married_couple', 'couple_in_percent_of_two')] + [(a, r(o), r(2 * o), r(m), r(50 * m / o)) for a, o, m, _ in LINES],
         '3_insurance_help_by_age.tsv': [('age_of_both', 'lowest_county', 'middle_county', 'highest_county', 'counties_with_no_help_before_the_wedding')] + [(a, r(l[0]), r(median(l)), r(l[-1]), sum(x == 0 for x in l)) for a, l in LOSS.items()],
         '4_insurance_help_by_state_age_60.tsv': [('state', 'counties', 'lowest', 'middle', 'highest')] + [(s, len(v), r(min(v)), r(median(v)), r(max(v))) for s, v in by.items()],
         '5_insurance_help_by_county_age_60.tsv': [('state', 'fips', 'county', 'price_for_one_a_year', 'help_for_two_unmarried', 'help_for_two_married')] + [c[:3] + (r(c[3][60], '0.01'), r(2 * help_one(c[3][60]), '0.01'), HELP_MARRIED) for c in COUNTIES],
         '6_two_parents_tax_refund.tsv': [('line', 'one_unmarried_parent', 'two_unmarried_parents', 'married_couple')] + [(n, r(ONE[i], '0.01'), r(2 * ONE[i], '0.01'), r(BOTH[i], '0.01')) for i, n in enumerate(('earned income tax credit', 'child tax credit', 'income tax before credits'))] + [('refund beyond what was withheld', r(net(ONE), '0.01'), r(2 * net(ONE), '0.01'), r(net(BOTH), '0.01'))],
         '7_checks_ended_by_marriage_2023.tsv': [('who', 'checks_ended')] + [('Widowed mothers and fathers', PARENTS), ('Disabled adult children', DISABLED)]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def sign(x): return ('-' if r(x) < 0 else '+') + usd(abs(x))
def page_rows():
    o = [f'| {a} | {b} | {"" if u >= 0 else "-"}{usd(abs(u))} | {"" if m >= 0 else "-"}{usd(abs(m))} | {sign(m - u)} |' for a, b, u, m in WEDDING]
    o += [f'| {a} | {unit(x, u)} | {unit(2 * x, u)} | {unit(m, u)} |' for a, x, m, u in LINES]
    o += [f'| {a} | {usd(l[0])} | {usd(median(l))} | {usd(l[-1])} |' for a, l in LOSS.items()]
    return o + [f'| {s} | {n} | {usd(a)} | {usd(b)} | {usd(c)} |' for s, n, a, b, c in (l.split('\t') for l in tables()['4_insurance_help_by_state_age_60.tsv'].splitlines()[1:])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    page = text('README.md'); rows = [l for l in page.splitlines() if l.startswith('| ') and l.split('|')[1].strip() not in ('Who', 'Rule', 'Age of both', 'State')]
    ok('rows of the tables on the page', rows == page_rows())
    ok('change a year, five couples', [int(r(m - u)) for _, _, u, m in WEDDING], [-28339, -21126, -9567, -6168, 5386])
    ok('income lines for insurance help', [int(LINE['one']), int(LINE['two'])], [63840, 86560])
    ok('counties, States', [len(COUNTIES), len({c[1] for c in COUNTIES}), len({c[0] for c in COUNTIES})], [1984, 1984, 27])
    ok('at least half of the counties at $28,339 or more, rounded', 2 * sum(r(x) >= 28339 for x in LOSS[60]) >= len(LOSS[60]))
    ok('lowest and highest county, age 60', [int(r(LOSS[60][0])), int(r(LOSS[60][-1]))], [13845, 67167])
    ok('middle county by age', [int(r(median(LOSS[a]))) for a in AGES], [5906, 7937, 15155, 28339])
    ok('more than half of one pay', LOSS[60] and median(LOSS[60]) > PAY / 2)
    ok('two parents: share of their pay, percent', str(r(100 * (2 * net(ONE) - net(BOTH)) / (2 * LOW), '0.1')), '19.9')
    ok('SSI: share lost, percent', str(r(100 - 50 * V['ssi_month_couple'] / V['ssi_month_one'], '0.1')), '25.0')
    ok('two equal pays of $50,000: same income tax', 2 * tax(PAY, 'single') == tax(2 * PAY, 'married'))
    ok('checks ended by a marriage in 2023', [PARENTS, DISABLED], [4242, 1807])
    for s in ('4,242', '1,807', '1,142,375', '$1,035', '$1,149', '107,591', '$1,278', '$1,760.53'): ok('on the page: ' + s, s in page)
    def sha(n):
        with open(f'{ROOT}/{n}', 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
    ok('files changed since the page was made', [n for h, n in (l.split(None, 1) for l in text('MANIFEST.sha256').splitlines()) if sha(n) != h], [])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
