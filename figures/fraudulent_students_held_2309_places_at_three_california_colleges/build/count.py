#!/usr/bin/env python3
"""Fraudulent registrations and waitlists: makes the tables from the rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the README and the printed totals; exit 1 on any difference
Needs Python 3. If pdftotext is installed, the rows are also compared with the audit's own pages in sources/."""
import csv, os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
T4, T2, T5 = tsv('table_4_waitlist.tsv'), tsv('table_2_aid.tsv'), tsv('table_5_statewide_losses.tsv')
C4, C2 = ('small_college', 'medium_college', 'large_college'), ('small_college', 'medium_college_district', 'large_college')
HELD = {r['school_year']: [int(r[c]) for c in C4] for r in T4}
SUM = {y: sum(v) for y, v in HELD.items()}
TERMS = {r['school_year']: r['terms'] for r in T4}
AID = {r['school_year']: [int(r[c]) for c in C2] for r in T2}
LOSS = {r['school_year']: int(r['fraud_loss_reported_dollars']) for r in T5}
def tables():
    T = {'1_places_held_while_somebody_waited.tsv': [['school_year', 'small_college', 'medium_college', 'large_college', 'all_three', 'terms_counted']] + [[y, *v, SUM[y], TERMS[y]] for y, v in HELD.items()],
         '2_aid_paid_to_students_marked_as_fraudulent.tsv': [['school_year', 'small_college', 'medium_college_and_its_district', 'large_college', 'all_three']] + [[y, *v, sum(v)] for y, v in AID.items() if y[0] == '2'],
         '3_losses_reported_statewide.tsv': [['school_year', 'dollars']] + [[y, v] for y, v in LOSS.items() if y[0] == '2']}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page(n):
    t = subprocess.run(['pdftotext', '-layout', f'{ROOT}/sources/audit_page_{n}.pdf', '-'], capture_output=True, text=True, check=True).stdout
    return {m[1].replace('\u2013', '-'): [int(x.replace(',', '').strip('$')) for x in m[2].split()] for m in re.finditer(r'^\s*(20\d\d\u2013\d\d)[*\u2020]?((?:\s+\$?[\d,]+)+)\s*$', t, re.M)}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if got is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ys = list(HELD); ok('seven school years', ys, ['2019-20', '2020-21', '2021-22', '2022-23', '2023-24', '2024-25', '2025-26'])
    ok('all three colleges, each year', list(SUM.values()), [44, 147, 225, 499, 581, 2309, 688])
    ok('2024-25, small, medium, large', HELD['2024-25'], [129, 1792, 388]); ok('times the year before', f"{SUM['2024-25'] / SUM['2023-24']:.2f}", '3.97')
    ok('share of the medium college in 2024-25, percent', f"{100 * HELD['2024-25'][1] / SUM['2024-25']:.1f}", '77.6')
    yrs = [v for y, v in AID.items() if y[0] == '2']; ok('aid adds up to the printed totals', [sum(c) for c in zip(*yrs)], AID['total_printed'])
    paid, every = sum(AID['total_printed']), sum(AID['all_aid_printed']); ok('aid to marked students, all aid', [paid, every], [1223834, 721546704]); ok('its share, percent', f'{100 * paid / every:.2f}', '0.17'); ok('aid in 2024-25', sum(AID['2024-25']), 628308)
    ok('statewide losses add up to the printed total', sum(v for y, v in LOSS.items() if y[0] == '2'), LOSS['total_printed']); ok('that total', LOSS['total_printed'], 33250000)
    ok('statewide losses', [LOSS[y] for y in ys[2:]], [372000, 3671000, 7132000, 16407000, 5668000])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: text = f.read()
    rows = [f"| {y} | " + ' | '.join(f'{x:,}' for x in v) + f' | {SUM[y]:,} |' for y, v in HELD.items()] + [f"| {y} | " + ' | '.join(f'${x:,}' for x in v) + f' | ${sum(v):,} |' for y, v in AID.items() if y[0] == '2'] + [f'| {y} | ${v:,} |' for y, v in LOSS.items() if y[0] == '2']
    for r in rows: ok('README row ' + r, r in text)
    for w in ('2,309', '581', '$1,223,834', '$721,546,704', '0.17%', '77.6%', '$33,250,000'): ok('README says ' + w, w in text)
    if shutil.which('pdftotext'):
        ok('the page with table 4 (27)', page(27), HELD); ok('the page with table 2 (21)', page(21), {y: v for y, v in AID.items() if y[0] == '2'}); ok('the page with table 5 (34)', page(34), {y: [v] for y, v in LOSS.items() if y[0] == '2'})
    else: print('pdftotext is not installed: the rows were not compared with the audit pages')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
