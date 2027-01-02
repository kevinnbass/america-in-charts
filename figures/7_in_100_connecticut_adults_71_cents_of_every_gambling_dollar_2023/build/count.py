#!/usr/bin/env python3
"""Counts the tables of this page (Python 3, nothing else needed).

Reads sources/report_numbers.tsv and sources/online_casino_monthly.csv and writes the tables.
--check counts again and stops if one character of a table differs."""
import csv, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def report():
    with open(f'{ROOT}/sources/report_numbers.tsv', encoding='utf-8') as f: return {r['key']: D(r['value']) for r in csv.DictReader(f, delimiter='\t')}

def years():
    """The state's year runs from July to June and carries the number of the year in which it ends."""
    out, seen = {}, set()
    with open(f'{ROOT}/sources/online_casino_monthly.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            key = r['licensee'], r['month_ending']; assert key not in seen, key; seen.add(key)
            y, m = int(r['month_ending'][:4]), int(r['month_ending'][5:7]); y += m >= 7
            assert r['fiscal_year'] == f'{y - 1}/{y % 100}', r
            a = out.setdefault(y, {'months': set(), 'lines': 0, 'win': D(0), 'gross': D(0), 'paid': D(0)})
            a['months'].add(r['month_ending'][:7]); a['lines'] += 1
            for k, c in (('win', 'online_casino_gaming_win'), ('gross', 'total_gross_gaming'), ('paid', 'tax_payment_5')): a[k] += D(r[c] or 0)
    return out

def since_the_report():
    """What online casinos paid the state from February 2024, the month after the report, to the last month of the file."""
    out = {}
    with open(f'{ROOT}/sources/online_casino_monthly.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            m = r['month_ending'][:7]
            if m >= '2024-02': out[m] = out.get(m, D(0)) + D(r['tax_payment_5'] or 0)
    return [['month', 'paid_to_the_state_dollars']] + [[m, str(v)] for m, v in sorted(out.items())] + [[f'all {len(out)} months', str(sum(out.values()))]]

def tenth(x): return str(x.quantize(D('0.1'), ROUND_HALF_UP))
def count():
    N = report(); Y = years()
    assert N['problem_adults'] + N['atrisk_adults'] == N['both_adults'] and N['problem_money'] + N['atrisk_money'] == N['both_money']
    share = [['group', 'percent_of_adults', 'percent_of_gambling_money'], ['Have a gambling problem', str(N['problem_adults']), str(N['problem_money'])], ['At risk of one', str(N['atrisk_adults']), str(N['atrisk_money'])], ['Both together', str(N['both_adults']), str(N['both_money'])], ['All other adults (100 less both)', str(100 - N['both_adults']), str(100 - N['both_money'])]]
    kinds = [['kind_of_gambling', 'percent_of_the_money_from_people_with_a_gambling_problem']] + [[w, str(N[k])] for w, k in (('All lottery products', 'lottery'), ('Online casinos', 'online_casinos'), ('Land-based casinos', 'land_casinos'), ('Sports betting', 'sports'), ('All legalized gambling', 'problem_money'))]
    ages = ('18_34', '35_49', '50_64', '65'); part = {a: N[f'rate_{a}'] * N[f'adults_{a}'] for a in ages}; whole = sum(part.values())
    who = [['age', 'percent_of_415_people_both_surveys_unweighted', 'percent_of_the_age_group_main_survey_weighted', 'our_estimate_percent_of_all_with_a_problem_main_survey']] + [[a.replace('_', ' to ') if a != '65' else '65 and older', str(N[f'age_{a}']), str(N[f'rate_{a}']), str((part[a] / whole * 100).quantize(D('1'), ROUND_HALF_UP))] for a in ages]
    state = [['year_to_june', 'months', 'kept_from_players_dollars', 'after_promotions_dollars', 'paid_to_the_state_dollars', 'paid_percent_of_after_promotions']] + [[str(y), str(len(a['months'])), str(a['win']), str(a['gross']), str(a['paid']), tenth(a['paid'] / a['gross'] * 100)] for y, a in sorted(Y.items())]
    groups = ('recreational', 'atrisk', 'problem'); money = {g: N[f'n_{g}'] * N[f'spend_{g}'] for g in groups}; total = sum(money.values())
    test = [['group', 'adults', 'average_reported_spending_dollars', 'product_million_dollars', 'percent']] + [[w, str(N[f'n_{g}']), str(N[f'spend_{g}']), str((money[g] / 10**6).quantize(D('1'), ROUND_HALF_UP)), tenth(money[g] / total * 100)] for g, w in zip(groups, ('Other gamblers', 'At risk', 'With a problem'))]
    test.append(['At risk or with a problem', str(N['n_atrisk'] + N['n_problem']), '', str(((money['atrisk'] + money['problem']) / 10**6).quantize(D('1'), ROUND_HALF_UP)), tenth((money['atrisk'] + money['problem']) / total * 100)])
    return {'1_who_brings_the_money.tsv': share, '2_by_kind_of_gambling.tsv': kinds, '3_ages.tsv': who, '4_online_casinos_by_year.tsv': state, '5_second_way_to_the_share.tsv': test, '6_state_take_since_the_report.tsv': since_the_report()}

if __name__ == '__main__':
    bad = 0
    for name, rows in count().items():
        text = ''.join('\t'.join(r) + '\n' for r in rows); path = f'{ROOT}/tables/{name}'
        if '--check' in sys.argv:
            same = open(path, encoding='utf-8').read() == text; bad += not same; print('ok  ' if same else 'DIFFERS', name)
        else: open(path, 'w', encoding='utf-8').write(text); print('written', name)
    sys.exit(1 if bad else 0)
