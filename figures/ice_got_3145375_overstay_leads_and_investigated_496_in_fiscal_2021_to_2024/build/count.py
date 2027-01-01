#!/usr/bin/env python3
"""Overstay leads at ICE, fiscal 2021 to 2024: makes the tables from the rows of the inspector general's report in sources/ and checks every number of the page and the cards.
  python3 build/count.py                writes tables/*.tsv
  python3 build/count.py --check        counts again, compares with the tables and the printed numbers; exit 1 on any difference
  python3 build/count.py --pdf FILE     compares sources/report_tables.tsv and report_passages.tsv with the official PDF (needs pdftotext)
Needs Python 3 and nothing else."""
import csv, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = (2021, 2022, 2023, 2024)
PLACE = {2: 9, 3: 9, 4: 10, 5: 10, 6: 11, 7: 12, 8: 14}   # table: page of the PDF
NAMES = {2: [f'Priority {i}' for i in range(1, 10)] + ['Total 1-9 Priority', 'Non-Priority 10 Holds', 'Non-Priority 10', 'Total Non-Priority 10', 'Total'],
         3: ['HSI Overstay Leads', 'ERO Overstay Leads', 'Total'],
         4: ['Overstay Leads', 'HSI Leads Investigated', 'ERO Leads Investigated', 'Total ICE Leads Investigated', 'Arrests from Investigations'],
         5: ['Priority 1 Overstay Leads', 'Priority 1 Investigations', 'Arrests from Priority 1 Investigations'],
         6: ['Arrests from Overstay Leads Initiated in Prior Years', 'Arrests from HSI Investigations (Other Than Overstay Leads)', 'Total'],
         7: ['Non-Priority 10 Leads from HSI', 'Non-Priority 10 Leads Deemed a Public Safety Threat', 'Investigations Conducted', 'Arrests from Investigations'],
         8: ['Arrests from Enforcement Program Operations (Other Than from Overstay Leads)']}
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def pages(pdf): return [''] + subprocess.check_output(['pdftotext', '-layout', pdf, '-'], encoding='utf8').split('\f')
def rows_of(pdf):
    p = pages(pdf); out = []
    for n, pg in PLACE.items():
        part = p[pg].split(f'Table {n}. ')[-1].split('Source:')[0]
        nums = [[int(x.replace(',', '')) for x in m] for m in re.findall(r'(?m)^.*?\s' + r'\s+'.join([r'([\d,]+)\*{0,2}'] * 5) + r'[ \t]*$', part)]
        nums = [r for r in nums if r[:3] != [2021, 2022, 2023]]
        assert len(nums) == len(NAMES[n]), (n, nums)
        out += [[n, pg, name, *r] for name, r in zip(NAMES[n], nums)]
    return out
T = {(int(q['table']), q['row']): [int(q[k]) for k in ('fy2021', 'fy2022', 'fy2023', 'fy2024', 'total')] for q in tsv('report_tables.tsv')} if os.path.exists(f'{ROOT}/sources/report_tables.tsv') else {}
if T:
    LEADS, VIABLE, INVEST, ARREST = T[2, 'Total'], T[3, 'Total'], T[4, 'Total ICE Leads Investigated'], T[4, 'Arrests from Investigations']
    TOP, TOP_INV, TOP_ARR = (T[5, k] for k in NAMES[5])
    EARLIER, HSI_OTHER, ERO_OTHER = T[6, NAMES[6][0]], T[6, NAMES[6][1]], T[8, NAMES[8][0]]
COLS = ['fy2021', 'fy2022', 'fy2023', 'fy2024', 'fy2021_to_2024']
def tables():
    add = lambda *r: [sum(x) for x in zip(*r)]
    X = {'1_all_leads.tsv': [['step', *COLS], ['leads received', *LEADS], ['rated priority 1 to 9', *T[2, 'Total 1-9 Priority']], ['rated non-priority', *T[2, 'Total Non-Priority 10']], ['judged viable', *VIABLE], ['investigated', *INVEST], ['arrests from those investigations', *ARREST]],
         '2_highest_threat_rating.tsv': [['step', *COLS], ['leads rated priority 1', *TOP], ['investigated', *TOP_INV], ['arrests from those investigations', *TOP_ARR]],
         '3_arrests_of_overstays_by_origin.tsv': [['origin', *COLS], ['from the investigations of these leads (table 4)', *ARREST], ['from lead investigations opened in earlier years (table 6)', *EARLIER], ['sum: began with a lead', *add(ARREST, EARLIER)], ['from other investigations of HSI (table 6)', *HSI_OTHER], ['from other operations of ERO (table 8)', *ERO_OTHER], ['sum: did not begin with a lead', *add(HSI_OTHER, ERO_OTHER)]],
         '4_leads_by_rating.tsv': [['rating', *COLS]] + [[k, *T[2, k]] for k in NAMES[2]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in X.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('the four years add up to the total in every row', all(sum(r[:4]) == r[4] for r in T.values()))
    s = lambda n, ks: [sum(T[n, k][i] for k in ks) for i in range(5)]
    ok('the ratings add up', s(2, NAMES[2][:9]) == T[2, 'Total 1-9 Priority'] and s(2, NAMES[2][10:12]) == T[2, 'Total Non-Priority 10'] and s(2, ['Total 1-9 Priority', 'Total Non-Priority 10']) == LEADS)
    ok('the parts of tables 3, 4 and 6 add up', s(3, NAMES[3][:2]) == VIABLE == T[4, 'Overstay Leads'] and s(4, NAMES[4][1:3]) == INVEST and s(6, NAMES[6][:2]) == T[6, 'Total'])
    ok('tables 2 and 5 have the same top leads', TOP == T[2, 'Priority 1'])
    ok('leads, viable, investigated, arrests', [x[4] for x in (LEADS, VIABLE, INVEST, ARREST)], [3145375, 21885, 496, 8])
    ok('leads by year', LEADS[:4], [589294, 791723, 897702, 866656]); ok('viable by year', VIABLE[:4], [20648, 415, 615, 207]); ok('investigated by year', INVEST[:4], [414, 29, 40, 13]); ok('arrests by year', ARREST[:4], [4, 0, 2, 2])
    ok('highest rating: leads, investigated, arrests', [x[4] for x in (TOP, TOP_INV, TOP_ARR)], [1769, 84, 2]); ok('the same by year', [TOP[:4], TOP_INV[:4], TOP_ARR[:4]], [[545, 409, 610, 205], [15, 23, 35, 11], [0, 0, 1, 1]])
    ok('percent: viable of all, investigated of viable, investigated of the top', [f'{100 * a / b:.1f}' for a, b in ((VIABLE[4], LEADS[4]), (INVEST[4], VIABLE[4]), (TOP_INV[4], TOP[4]))], ['0.7', '2.3', '4.7'])
    ok('one investigation for so many leads', round(LEADS[4] / INVEST[4]), 6341)
    ok('other arrests', [EARLIER[4], HSI_OTHER[4], ERO_OTHER[4]], [263, 183, 16458]); ok('began with a lead, did not', [ARREST[4] + EARLIER[4], HSI_OTHER[4] + ERO_OTHER[4]], [271, 16641]); ok('of the 263, in fiscal 2021', EARLIER[0], 196)
    ok('fiscal 2024: top leads without a referral', TOP[3] - TOP_INV[3], 194)
    ok('rated 1 to 9, non-priority, on hold, sent to ERO', [T[2, k][4] for k in ('Total 1-9 Priority', 'Total Non-Priority 10', 'Non-Priority 10 Holds', 'Non-Priority 10')], [104049, 3041326, 204138, 2837188])
    ok('ERO: investigated, arrests', [T[7, 'Investigations Conducted'][4], T[7, 'Arrests from Investigations'][4]], [5, 2])
    ok('border agency, suspected in the country, four years', sum(int(q['number']) for q in tsv('report_figure_1.tsv')), 1959753)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def against(pdf):
    a = [list(map(str, r)) for r in rows_of(pdf)]; b = [list(q.values()) for q in tsv('report_tables.tsv')]; p = pages(pdf); flat = lambda t: ' '.join(t.split())
    miss = [q['words'][:60] for q in tsv('report_passages.tsv') if q['words'] not in flat(p[int(q['pdf_page'])])]
    fig = all(f"{int(q['number']):,}" in p[5] for q in tsv('report_figure_1.tsv'))
    print('tables', 'OK' if a == b else 'BAD', '| passages', 'OK' if not miss else miss, '| figure 1', 'OK' if fig else 'BAD'); return not (a == b and not miss and fig)
if __name__ == '__main__':
    if '--pdf' in sys.argv: sys.exit(against(sys.argv[sys.argv.index('--pdf') + 1]))
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
