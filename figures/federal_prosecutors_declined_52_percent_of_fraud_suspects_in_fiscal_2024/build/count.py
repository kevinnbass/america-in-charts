#!/usr/bin/env python3
"""Fraud suspects declined by federal prosecutors: makes the tables from the rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
N, COURT, MAG, DECL = 'suspects_in_matters_concluded', 'prosecuted_in_district_court_percent', 'disposed_of_by_magistrate_percent', 'declined_percent'
DAYS = ['median_days_all', 'median_days_to_prosecute', 'median_days_to_magistrate', 'median_days_to_decline']
KIND = {r['kind_of_crime']: r for r in tsv('fjs24t04_rows.tsv')}
YEAR = {(int(r['fiscal_year']), r['kind_of_crime']): r for r in tsv('rows_by_year_2007_2024.tsv')}
YEARS = sorted({y for y, k in YEAR})
GROUPS = {'Property, total', 'Public order, total', 'All offenses'}       # sums of other rows
PARTS = sorted((k for k in KIND if k not in GROUPS), key=lambda k: -float(KIND[k][DECL]))
FRAUD = {y: float(YEAR[y, 'fraudulent property'][DECL]) for y in YEARS}
def total(r): return f'{sum(float(r[c]) for c in (COURT, MAG, DECL)):.1f}'
def tables():
    order = PARTS + ['Property, total', 'Public order, total', 'All offenses']
    T = {'1_declined_by_kind_of_crime_fiscal_2024.tsv': [['kind_of_crime', N, COURT, MAG, DECL, 'sum_of_the_three_percent', *DAYS]] + [[k, KIND[k][N], KIND[k][COURT], KIND[k][MAG], KIND[k][DECL], total(KIND[k]), *(KIND[k][d] for d in DAYS)] for k in order],
         '2_fraud_suspects_by_year_2007_2024.tsv': [['fiscal_year', N, COURT, MAG, DECL, 'sum_of_the_three_percent', 'median_days_to_prosecute', 'median_days_to_decline']] + [[y, r[N], r[COURT], r[MAG], r[DECL], total(r), r[DAYS[1]], r[DAYS[3]]] for y in YEARS for r in [YEAR[y, 'fraudulent property']]],
         '3_declined_percent_by_year_four_groups.tsv': [['fiscal_year', 'fraud', 'drug', 'immigration', 'all_offenses']] + [[y] + [YEAR[y, k][DECL] for k in ('fraudulent property', 'drug', 'immigration', 'all offenses')] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('years, 2017 has no figure', YEARS, [y for y in range(2007, 2025) if y != 2017])
    ok('fraud, declined, every year', [FRAUD[y] for y in YEARS], [38.2, 35.1, 36.9, 35.4, 34.2, 37.2, 41.1, 42.1, 40.7, 43.2, 43.0, 41.6, 45.6, 45.4, 51.8, 53.6, 52.3])
    ok('kinds of crime in 2024, highest first', [(k, KIND[k][DECL]) for k in PARTS], [('Fraud', '52.3'), ('Regulatory public order', '50.9'), ('Other property', '44.7'), ('Violent', '41.5'), ('Other public order', '39.6'), ('Weapons', '28.8'), ('Drug', '23.4'), ('Immigration', '1.5')])
    ok('all offenses, 2007 and 2024', [YEAR[y, 'all offenses'][DECL] for y in (2007, 2024)], ['20.3', '25.4'])
    for k, a in (('Fraud', 'fraudulent property'), ('Drug', 'drug'), ('Immigration', 'immigration'), ('All offenses', 'all offenses')): ok('workbook and report agree, 2024, ' + k, [float(KIND[k][c]) for c in (N, COURT, MAG, DECL, *DAYS)] == [float(YEAR[2024, a][c]) for c in (N, COURT, MAG, DECL, *DAYS)])
    ok('the eight kinds and the 38 records without a kind add up to all suspects', sum(int(KIND[k][N]) for k in PARTS) + 38, int(KIND['All offenses'][N]))
    f, o, g = KIND['Fraud'], KIND['Other property'], KIND['Property, total']
    ok('days, fraud: to decline, to prosecute, all', [f[DAYS[i]] for i in (3, 1, 0)], ['812', '297', '594']); ok('days, immigration, all', KIND['Immigration'][DAYS[0]], '20'); ok('812 days in years', f'{812 / 365.25:.1f}', '2.2')
    ok('fraud suspects in 2007 and 2024, fewer in percent', [YEAR[2007, 'fraudulent property'][N], f[N], f'{100 - 100 * int(f[N]) / int(YEAR[2007, "fraudulent property"][N]):.1f}'], ['24513', '14041', '42.7'])
    ok('fraud, share to district court, 2007 and 2024', [YEAR[2007, 'fraudulent property'][COURT], f[COURT]], ['52.1', '43.7']); ok('immigration before magistrates, 2024', KIND['Immigration'][MAG], '20.9')
    ok('the three shares of fraud, 2024', total(f), '98.9'); ok('the same sum in every other year and kind is 99.9 to 100.1', all(99.85 < float(total(r)) < 100.15 for r in [*YEAR.values(), *KIND.values()] if r is not f and r is not YEAR[2024, 'fraudulent property']))
    def prop(x): return f'{(int(f[N]) * x + int(o[N]) * float(o[DECL])) / (int(f[N]) + int(o[N])):.1f}'
    ok('fraud and other property are all property suspects', int(f[N]) + int(o[N]), int(g[N])); ok('property declined, as printed; worked out with fraud at 52.3; with fraud at 53.4', [g[DECL], prop(52.3), prop(53.4)], ['52.4', '51.4', '52.4']); ok('100 minus the two other shares', f'{100 - float(f[COURT]) - float(f[MAG]):.1f}', '53.4')
    ok('felony fraud defendants: number, convicted', [tsv('fjs24t06_row_fraud.tsv')[0][c] for c in ('defendants_adjudicated', 'convicted_percent')], ['6255', '91.3'])
    w = {r['reason']: r for r in tsv('fjs16_reasons_all_offenses.tsv')}; ok('reasons in 2016, all offenses', [w[k][c] for k in ('Total declinations', 'Insufficient evidence', 'Matter referred to another jurisdiction') for c in ('suspects', 'percent')], ['25486', '100', '16469', '64.6', '2642', '10.4']); ok('the reasons add up', sum(int(r['suspects']) for k, r in w.items() if k != 'Total declinations'), 25486)
    short = {'Regulatory public order': 'regulatory'}; bars = ', '.join(f"{short.get(k, k.lower())} {KIND[k][DECL]}{' percent' if k == 'Fraud' else ''}" for k in PARTS)
    for n in ('ALT__v2.txt', 'README.md'):
        with open(f'{ROOT}/{n}', encoding='utf-8') as f: ok('the eight bars of CARD__v2.png in words, ' + n, bars in f.read())
    ok('suspects behind the eight bars', sum(int(KIND[k][N]) for k in PARTS), 105480)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
