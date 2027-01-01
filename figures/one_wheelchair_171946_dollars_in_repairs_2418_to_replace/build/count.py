#!/usr/bin/env python3
"""One wheelchair, $171,946 in repairs: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
CASE = {q['what']: q['value'] for q in tsv('audit_2023_case.tsv')}
PAID, PRICE, LIMIT, LINES, DATES, OVER, COINS = (int(CASE[k]) for k in ('paid by Medicare', 'cost to replace the wheelchair', '60 percent of that cost', 'repairs billed (claim lines)', 'separate dates of service', 'potentially unallowable', 'coinsurance on that part'))
KINDS = [(q['type_of_repair'], int(q['repairs_billed']), int(q['paid_by_medicare'])) for q in tsv('audit_2023_table_2.tsv')]
YEARS = {int(q['year']): int(q['paid_by_medicare']) for q in tsv('audit_2023_figure_1.tsv')}
ALL = {q['what']: int(q['value']) for q in tsv('audit_2023_totals.tsv')}
BY = [(q['type_of_purchase'], *(int(q[k]) for k in ('wheelchairs', 'potentially_unallowable_repairs', 'potentially_unallowable_payments', 'coinsurance'))) for q in tsv('audit_2023_table_1.tsv')]
NATION = [sum(r[i] for r in BY) for i in range(1, 5)]
SEATING = ('Combination tilt-and-recline system', 'Power leg elevation system')
seat = sum(p for k, n, p in KINDS if k in SEATING)
LIST = tsv('price_list_october_2021.tsv')
def fits(dollars):
    """the power wheelchairs on the price list of which Medicare's 80 percent of the price (monthly rent / 0.15) is this many dollars"""
    return [(q['code'], r) for q in LIST if q['what'] == 'power wheelchair' for r in map(float, q['monthly_rents_by_state'].split('; ')) if round(r / .15 * .8) == dollars]
def tables():
    T = {'1_repairs_by_year.tsv': [['year', 'paid_by_medicare', 'times_the_cost_to_replace', 'note']] + [[y, p, f'{p / PRICE:.1f}', 'May to December' if y == 2018 else ''] for y, p in YEARS.items()] + [['all', sum(YEARS.values()), f'{sum(YEARS.values()) / PRICE:.1f}', '']],
         '2_repairs_by_kind.tsv': [['type_of_repair', 'claim_lines', 'paid_by_medicare', 'percent_of_the_money', 'paid_per_line']] + [[k, n, p, f'{100 * p / PAID:.1f}', f'{p / n:.0f}'] for k, n, p in KINDS] + [['All', sum(n for _, n, _ in KINDS), sum(p for *_, p in KINDS), '100.0', f'{PAID / LINES:.0f}']],
         '3_without_powered_seating.tsv': [['what', 'dollars', 'times_the_cost_to_replace'], ['all repairs', PAID, f'{PAID / PRICE:.1f}'], ['tilt-and-recline and power leg elevation', seat, f'{seat / PRICE:.1f}'], ['everything else', PAID - seat, f'{(PAID - seat) / PRICE:.1f}'], ['cost to replace the wheelchair', PRICE, '1.0'], ['60 percent of it', LIMIT, '0.6']],
         '4_all_wheelchairs_2016_2021.tsv': [['type_of_purchase', 'wheelchairs_above_the_limit', 'claim_lines_above_the_limit', 'paid_above_the_limit', 'coinsurance_on_it']] + [list(r) for r in BY] + [['Both', *NATION]],
         '5_what_fits_the_price_list.tsv': [['in_the_audit', 'dollars_in_the_audit', 'code_on_the_price_list', 'monthly_rent', 'rent_as_percent_of_the_price', 'price', 'medicares_80_percent']] + [[w, a, k, f'{r:.2f}', s, f'{r / s * 100:.2f}', f'{r / s * 80:.2f}'] for w, a, k, r, s in (('cost to replace this wheelchair', PRICE, *fits(PRICE)[-1], 15), ('cost to replace the next example, page 10', 4560, *fits(4560)[-1], 15), ('one tilt-and-recline charge, average', round(KINDS[2][2] / KINDS[2][1]), 'E1007', 836.88, 10))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('the case as printed', [PAID, PRICE, LIMIT, LINES, DATES, OVER, COINS], [171946, 2418, 1451, 349, 79, 170495, 42809])
    ok('bought, first and last month', [CASE[k] for k in ('purchased', 'first month of the repairs', 'last month of the repairs')], ['March 2017', 'May 2018', 'December 2021'])
    ok('by year', YEARS, {2018: 12191, 2019: 21576, 2020: 49599, 2021: 88580}); ok('the years add up to the total', sum(YEARS.values()), PAID)
    ok('by kind, lines', [n for _, n, _ in KINDS], [56, 49, 3, 39, 14, 10, 117, 6, 21, 34]); ok('by kind, dollars', [p for *_, p in KINDS], [57117, 50482, 20085, 9542, 8438, 7568, 6333, 5420, 4119, 2842])
    ok('the kinds add up to the lines and the total', [sum(n for _, n, _ in KINDS), sum(p for *_, p in KINDS)], [LINES, PAID])
    ok('times the cost to replace', f'{PAID / PRICE:.1f}', '71.1'); ok('60 percent of the cost to replace', round(.6 * PRICE), LIMIT); ok('above that line', PAID - LIMIT, OVER)
    ok('powered seating, the rest, times', [seat, PAID - seat, f'{(PAID - seat) / PRICE:.1f}'], [25505, 146441, '60.6']); ok('one tilt-and-recline line costs on average', round(KINDS[2][2] / KINDS[2][1]), 6695)
    ok('motors, gearboxes and controllers', sum(p for k, _, p in KINDS if 'motor' in k or 'controller' in k), 123605)
    ok('all wheelchairs', [ALL[k] for k in ('claim lines', 'paid by Medicare', 'wheelchairs', 'suppliers')], [688948, 91132726, 77774, 1315])
    ok('rental, lump sum', [r[1:] for r in BY], [(9887, 94384, 13330959, 3380290), (7075, 89770, 16720148, 4237850)])
    ok('above the limit: wheelchairs, lines, dollars, coinsurance', NATION, [16962, 184154, 30051107, 7618140]); ok('their share of the money, lines and wheelchairs, percent', [round(100 * a / b) for a, b in ((NATION[2], ALL['paid by Medicare']), (NATION[1], ALL['claim lines']), (NATION[0], ALL['wheelchairs']))], [33, 27, 22])
    ok('average above the limit for each such wheelchair', round(NATION[2] / NATION[0]), 1772)
    named = [(k, p) for k, _, p in KINDS if k != 'Other']; ok('named kinds, those above the cost to replace, the smallest', [len(named), sum(p > PRICE for _, p in named), min(named, key=lambda x: x[1])], [9, 9, ('Tire', 2842)])
    both = PRICE + round(KINDS[2][2] / KINDS[2][1]); ok('the chair and one tilt-and-recline charge, named kinds above that', [both, sum(p > both for _, p in named)], [9113, 4])
    ok('the only power wheelchair on the price list that fits $2,418', fits(PRICE), [('K0823', 453.32), ('K0823', 453.39)]); ok('and the one that fits $4,560', fits(4560), [('K0861', 855.01)]); ok('the rent of seat E1007 stands on the list', any(q['code'] == 'E1007' and not q['modifier_2'] and '836.88' in q['monthly_rents_by_state'].split('; ') for q in LIST))
    ok('recommendations open', [q['status'] for q in tsv('recommendations_status.tsv')], ['Open Unimplemented'] * 4)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
