#!/usr/bin/env python3
"""DEA drug arrests by drug: makes the tables from the official rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          counts again, compares with the tables and with the printed numbers; exit 1 on any difference
  python3 build/count.py --zip fjs24.zip  compares the rows in sources/ with the Bureau's own zip (address in sources.tsv)
Needs Python 3 and nothing else."""
import csv, io, os, re, sys, zipfile
from xml.etree import ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRUGS = ['powder_cocaine', 'crack_cocaine', 'heroin_morphine_opium_base', 'fentanyl', 'other_opioids', 'marijuana', 'methamphetamine', 'other_nonopioids']
def rows(name):
    """{year: {column: number}} of one file in sources/"""
    with open(f'{ROOT}/sources/{name}.tsv', encoding='utf-8') as f:
        return {int(r.pop('fiscal_year')): {k: int(v) for k, v in r.items()} for r in csv.DictReader(f, delimiter='\t')}
A = rows('fjs24_appendix_table_4_page_30'); YEARS = sorted(A)
TOTAL, FENT, HEROIN, POWDER, METH = ({y: A[y][k] for y in YEARS} for k in ('total', 'fentanyl', 'heroin_morphine_opium_base', 'powder_cocaine', 'methamphetamine'))
OPIOIDS = {y: HEROIN[y] + FENT[y] + A[y]['other_opioids'] for y in YEARS}; OSHARE = {y: 100 * OPIOIDS[y] / TOTAL[y] for y in YEARS}
SHARE = {y: 100 * FENT[y] / TOTAL[y] for y in YEARS}
up = lambda new, old: 100 * (new - old) / old
def tables():
    T = {'1_fentanyl_share_of_dea_drug_arrests.tsv': [['fiscal_year', 'all_drug_arrests', 'fentanyl_arrests', 'fentanyl_percent_of_all']] + [[y, TOTAL[y], FENT[y], f'{SHARE[y]:.2f}'] for y in YEARS],
         '2_heroin_fentanyl_and_all_opioids.tsv': [['fiscal_year', 'heroin_arrests', 'fentanyl_arrests', 'other_opioids_arrests', 'all_opioids', 'all_opioids_percent_of_all_drug_arrests']] + [[y, HEROIN[y], FENT[y], A[y]['other_opioids'], OPIOIDS[y], f'{OSHARE[y]:.1f}'] for y in YEARS],
         '3_arrests_by_drug_2014_2023_2024.tsv': [['drug', 'fiscal_2014', 'fiscal_2023', 'fiscal_2024', 'change_2014_to_2024_percent', 'change_2023_to_2024_percent']] + [[k, A[2014][k], A[2023][k], A[2024][k], f'{up(A[2024][k], A[2014][k]):.1f}', f'{up(A[2024][k], A[2023][k]):.1f}'] for k in DRUGS + ['total']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every fiscal year from 2014 to 2024 is there', YEARS == list(range(2014, 2025)))
    ok('records without a drug, year by year', [TOTAL[y] - sum(A[y][k] for k in DRUGS) for y in YEARS], [1, 55] + [0] * 9)
    f4, f5, old, ws = rows('fjs24f04_figure_4'), rows('fjs24f05_figure_5'), rows('fjs23_appendix_table_4_page_30'), rows('fjs24at04_worksheet')
    ok('the printed table equals the two figure workbooks, every drug and year', all({**f4[y], **f5[y]} == {k: A[y][k] for k in DRUGS} for y in YEARS) and sorted(f4) == sorted(f5) == YEARS)
    ok('the edition before gives the same, with fentanyl inside other opioids', all(old[y]['other_opioids_including_fentanyl'] == FENT[y] + A[y]['other_opioids'] and all(old[y][k] == A[y][k] for k in DRUGS + ['total'] if k not in ('fentanyl', 'other_opioids')) for y in YEARS[:-1]))
    ok('cells in which the third workbook differs from the printed table', [(y, k, ws[y][k], A[y][k]) for y in YEARS[1:] for k in ['total'] + DRUGS if ws[y][k] != A[y][k]], [(2024, 'marijuana', 1576, 1530), (2024, 'other_nonopioids', 2459, 2505)])
    ok('its extra line, 2025: all, fentanyl, change in percent', [ws[2025]['total'], ws[2025]['fentanyl'], f"{up(ws[2025]['fentanyl'], FENT[2024]):.1f}"], [22146, 5205, '-6.8'])
    ok('fentanyl, every year', [FENT[y] for y in YEARS], [31, 60, 248, 697, 1227, 1759, 2305, 3138, 4924, 6313, 5586])
    ok('all drug arrests, every year', [TOTAL[y] for y in YEARS], [29549, 31593, 29486, 27223, 27348, 27543, 26696, 28224, 26233, 25110, 23608])
    ok('heroin, every year', [HEROIN[y] for y in YEARS], [4852, 6340, 5926, 5452, 5078, 4837, 3707, 2661, 1523, 922, 633])
    ok('share in percent, every year', [f'{SHARE[y]:.1f}' for y in YEARS], ['0.1', '0.2', '0.8', '2.6', '4.5', '6.4', '8.6', '11.1', '18.8', '25.1', '23.7'])
    ok('one in how many, 2014 and 2024', [round(TOTAL[2014] / FENT[2014]), f'{TOTAL[2024] / FENT[2024]:.1f}'], [953, '4.2'])
    ok('times as many fentanyl arrests', round(FENT[2024] / FENT[2014]), 180); ok('heroin, percent', round(up(HEROIN[2024], HEROIN[2014])), -87)
    ok('all opioids, 2014 and 2024, change in percent', [OPIOIDS[2014], OPIOIDS[2024], round(up(OPIOIDS[2024], OPIOIDS[2014]))], [6900, 6520, -6])
    ok('all opioids, percent of all drug arrests, every year', [f'{OSHARE[y]:.1f}' for y in YEARS], ['23.4', '26.1', '25.4', '26.6', '26.5', '27.0', '24.8', '22.7', '26.3', '30.3', '27.6'])
    ok('heroin and fentanyl alone, 2014, 2015, 2024', [HEROIN[y] + FENT[y] for y in (2014, 2015, 2024)], [4883, 6400, 6219])
    ok('all drug arrests 2014 to 2024, percent', round(up(TOTAL[2024], TOTAL[2014])), -20)
    ok('heroin arrests for one fentanyl arrest 2014, fentanyl for one heroin 2024', [f'{HEROIN[2014] / FENT[2014]:.1f}', f'{FENT[2024] / HEROIN[2024]:.1f}'], ['156.5', '8.8'])
    ok('fentanyl count and share rose every year to 2023 and fell in 2024', all(FENT[y] > FENT[y - 1] and SHARE[y] > SHARE[y - 1] for y in YEARS[1:-1]) and FENT[2024] < FENT[2023] and SHARE[2024] < SHARE[2023])
    ok('2023 to 2024, percent: fentanyl, powder cocaine, crack, all', [f'{up(A[2024][k], A[2023][k]):.1f}' for k in ('fentanyl', 'powder_cocaine', 'crack_cocaine', 'total')], ['-11.5', '7.2', '-9.6', '-6.0'])
    ok('first year with more fentanyl than heroin', min(y for y in YEARS if FENT[y] > HEROIN[y]), 2021)
    ok('meth leads in every year', all(METH[y] == max(A[y][k] for k in DRUGS) for y in YEARS)); ok('meth 2014, 2024', [METH[2014], METH[2024]], [7005, 7246])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def compare(path):
    bad = 0
    with zipfile.ZipFile(path) as z:
        for code, name in (('f04', 'fjs24f04_figure_4'), ('f05', 'fjs24f05_figure_5'), ('at04', 'fjs24at04_worksheet')):
            with zipfile.ZipFile(io.BytesIO(z.read(f'fjs24/fjs24{code}.xlsx'))) as b:
                words = [''.join(i.itertext()) for i in ET.fromstring(b.read('xl/sharedStrings.xml'))]; got = {}
                for row in ET.fromstring(b.read('xl/worksheets/sheet1.xml')).iterfind('.//{*}row'):
                    v = [words[int(c.findtext('{*}v'))] if c.get('t') == 's' else c.findtext('{*}v') for c in row if c.findtext('{*}v') is not None]
                    if v and re.fullmatch(r'20\d\d', v[0]): got[int(v[0])] = [int(x) for x in v[1:]]
            same = got == {y: list(r.values()) for y, r in rows(name).items()}; bad += not same; print('OK ' if same else 'BAD', name)
    return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--zip' in sys.argv: sys.exit(compare(sys.argv[sys.argv.index('--zip') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
