#!/usr/bin/env python3
"""Counts what was left from the drug discount (Python 3, nothing else needed).

Reads the rows taken out of the two state reports in sources/ and writes tables/.
--check counts again and stops if one character of a table differs."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))

def count():
    G, H, N = read('minnesota_table_3.tsv'), read('minnesota_appendix_table_6_1.tsv'), read('north_carolina_page_32.tsv')
    parts = ('acquisition_costs', 'operational_costs', 'reimbursements', 'estimated_missing_reimbursements', 'net_revenue_printed')
    for g in G:  # left = payments + estimated missing payments - drugs - running the program
        net = int(g['reimbursements']) + int(g['estimated_missing_reimbursements']) - int(g['acquisition_costs']) - int(g['operational_costs'])
        assert abs(net - int(g['net_revenue_printed'])) <= 1, (g['group_in_the_report'], net)
    total = G[-1]
    for p in ('count',) + parts: assert abs(sum(int(g[p]) for g in G[:-1]) - int(total[p])) <= 2, p
    T = int(total['net_revenue_printed'])
    groups = [['group', 'group_in_the_report', 'count', 'paid_for_the_drugs', 'running_the_program', 'payments_received', 'estimated_missing_payments', 'left', 'percent_of_the_state']]
    groups += [[g['in_plain_words'], g['group_in_the_report'], g['count'], g['acquisition_costs'], g['operational_costs'], g['reimbursements'], g['estimated_missing_reimbursements'], g['net_revenue_printed'], f"{100 * int(g['net_revenue_printed']) / T:.1f}"] for g in G]
    big, poor = int(G[0]['net_revenue_printed']), int(G[4]['net_revenue_printed'])
    val = [int(h['net_revenue_2024']) for h in H]
    assert val == sorted(val, reverse=True) and abs(sum(val) - 1152403307) <= 1, sum(val)  # the sum printed in Appendix Table 6.2
    hosp = [['rank', 'name_in_the_report', 'name_on_the_card', 'type', 'town', 'left_2024', 'more_than_the_16_clinics_together']]
    hosp += [[str(i), h['name_in_the_report'], h['name_on_the_card'], h['type'], h['town'], h['net_revenue_2024'], 'yes' if int(h['net_revenue_2024']) > poor else 'no'] for i, h in enumerate(H, 1)]
    hosp.append(['', 'Safety Net Federal Grantees, 16 together', 'The 16 clinics for the poor, together', 'Clinics', '', str(poor), ''])
    drugs = [['drug', 'hospitals', 'claims', 'paid_by_plan_and_patient', 'cost_to_the_hospital', 'difference', 'average_sales_price']]
    for d in N:
        yes = d['hospital_has_the_discount'] == 'yes'; asp = float(d['average_sales_price']); cost = float(d['estimated_cost_with_discount']) if yes else asp
        if yes: assert abs(asp * (1 - .347) - cost) < .02, d  # the estimate: average sales price less 34.7 percent
        drugs.append([d['drug'], 'with the discount' if yes else 'without the discount', d['claims'], f"{float(d['allowed_amount_paid']):.0f}", f'{cost:.0f}', f"{float(d['allowed_amount_paid']) - cost:.0f}", f'{asp:.0f}'])
    s = [['what', 'number'], ['Left to the 23 big hospitals, dollars', str(big)], ['Left to the 16 clinics for the poor, dollars', str(poor)], ['Hospitals divided by clinics', f'{big / poor:.0f}'],
         ['Average for each big hospital, dollars', f'{big / 23:.0f}'], ['Average for each clinic, dollars', f'{poor / 16:.0f}'],
         ['Names in Appendix Table 6.1', str(len(H))], ['Their sum, dollars', str(sum(val))], ['Names with more than the 16 clinics together', str(sum(v > poor for v in val))],
         ['Of the names: general hospitals of the group of 23', str(sum(h['type'] == 'Disproportionate Share Hospital' for h in H))]]
    return {'groups.tsv': groups, 'hospitals.tsv': hosp, 'cancer_drugs.tsv': drugs, 'summary.tsv': s}

if __name__ == '__main__':
    bad = 0
    for name, rows in count().items():
        text = ''.join('\t'.join(r) + '\n' for r in rows); path = f'{ROOT}/tables/{name}'
        if '--check' in sys.argv:
            same = open(path, encoding='utf-8').read() == text; bad += not same; print('ok  ' if same else 'DIFFERS', name)
        else: open(path, 'w', encoding='utf-8').write(text); print('written', name)
    sys.exit(1 if bad else 0)
