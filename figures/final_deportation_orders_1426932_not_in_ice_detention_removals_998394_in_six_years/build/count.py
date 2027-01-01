#!/usr/bin/env python3
"""Final deportation orders: makes the tables from the files in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def sheet(title):
    """{cell: value} of one sheet of the DHS workbook"""
    with zipfile.ZipFile(f'{ROOT}/sources/dhs_lifecycle_fy2023_appendix.xlsx') as z:
        words = [''.join(t.text or '' for t in s.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('{*}si')]
        rid = next(s.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id') for s in ET.fromstring(z.read('xl/workbook.xml')).iter() if s.tag.endswith('}sheet') and s.get('name') == title)
        path = next(r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels')) if r.get('Id') == rid)
        out = {}
        for c in ET.fromstring(z.read('xl/' + path.replace('/xl/', ''))).iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c'):
            v = c.findtext('{*}v')
            if v is not None: out[c.get('r')] = words[int(v)] if c.get('t') == 's' else v
        return out
ICE = {q['what']: int(q['number']) for q in tsv('ice_fy2024_figures_14_and_20.tsv')}
OUT, NOFINAL, IN, INNO = ICE['final order, not in ICE detention'], ICE['no final order, not in ICE detention'], ICE['final order, in ICE detention'], ICE['no final order, in ICE detention']
ALLREM = {int(q['fiscal_year']): int(q['removals']) for q in tsv('ice_removals_by_year.tsv')}
REM = {y: n for y, n in ALLREM.items() if y >= 2019}
FUG = {int(q['end_of_fiscal_year']): int(q['fugitives']) for q in tsv('ice_fugitives_2017_2019.tsv')}
DHS = sheet('Total Encounters (counts)')
# C..H are fiscal 2014 to 2019; fiscal 2020 is I + K, fiscal 2023 is N + P; J, O and Q are totals
COLS = {2014: 'C', 2015: 'D', 2016: 'E', 2017: 'F', 2018: 'G', 2019: 'H', 2020: 'IK', 2021: 'L', 2022: 'M', 2023: 'NP'}
def dhs(row): return {y: sum(int(float(DHS[c + str(row)])) for c in cs) for y, cs in COLS.items()}
STOPS, OPEN, ABSENT = dhs(4), dhs(20), dhs(21)
def tables():
    T = {'1_final_orders_in_and_out_of_ice_detention.tsv': [['september_30_2024', 'people', 'percent_of_all_with_a_final_order'], ['not in ICE detention', OUT, f'{100 * OUT / (OUT + IN):.2f}'], ['in ICE detention', IN, f'{100 * IN / (OUT + IN):.2f}'], ['together', OUT + IN, '100.00']],
         '2_ice_removals_every_year.tsv': [['fiscal_year', 'removals']] + [[y, n] for y, n in sorted(ALLREM.items())] + [['2019 to 2024 together', sum(REM.values())]],
         '3_border_stops_and_orders_not_carried_out.tsv': [['fiscal_year_of_the_stop', 'stops', 'removal_orders_not_carried_out_by_december_31_2023', 'of_these_in_absentia']] + [[y, STOPS[y], OPEN[y], ABSENT[y]] for y in COLS] + [['total printed by DHS'] + [int(float(DHS['Q' + str(r)])) for r in (4, 20, 21)]],
         '4_ice_fugitives_another_narrower_count.tsv': [['end_of_fiscal_year', 'fugitives']] + [[y, n] for y, n in sorted(FUG.items())]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('final orders out and in, together', [OUT, IN, OUT + IN], [1426932, 13193, 1440125])
    ok('the four parts add up to the two dockets ICE prints in figure 12', [OUT + NOFINAL, IN + INNO], [7684705, 37684])
    ok('percent out and in', [f'{100 * x / (OUT + IN):.2f}' for x in (OUT, IN)], ['99.08', '0.92'])
    ok('removals, every year', ALLREM, {2016: 240255, 2017: 226119, 2018: 256085, 2019: 267258, 2020: 185884, 2021: 59011, 2022: 72177, 2023: 142580, 2024: 271484})
    ok('six years together', sum(REM.values()), 998394); ok('times', f'{OUT / sum(REM.values()):.2f}', '1.43')
    ok('seven years are still less, eight are more', [sum(n for y, n in ALLREM.items() if y >= a) for a in (2018, 2017)], [1254479, 1480598])
    ok('the DHS rows', [DHS['B4'][:16], DHS['B20'], DHS['B21']], ['Total Encounters', 'Unexecuted removal orders', 'In absentia'])
    ok('the DHS columns', [DHS[c + '3'] for c in 'CDEFGHLM'], [str(y) for y in (2014, 2015, 2016, 2017, 2018, 2019, 2021, 2022)])
    ok('orders not carried out, every year', list(OPEN.values()), [56300, 39080, 67890, 50860, 71010, 162990, 13340, 79500, 82750, 38950])
    ok('they add up to the printed total', [sum(OPEN.values()), int(float(DHS['Q20']))], [662670, 662670])
    ok('in absentia, total and percent', [int(float(DHS['Q21'])), f"{100 * float(DHS['Q21']) / float(DHS['Q20']):.1f}"], [463060, '69.9'])
    ok('stops, printed total', int(float(DHS['Q4'])), 9994850); ok('fugitives', FUG, {2017: 540836, 2018: 565892, 2019: 595430})
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
