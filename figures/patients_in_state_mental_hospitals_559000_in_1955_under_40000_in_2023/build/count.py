#!/usr/bin/env python3
"""Patients in state and county mental hospitals, 1950 to 2023: makes the tables from the printed numbers in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = read('patients_as_printed.tsv'); W = read('waiting_in_jail_2023_as_printed.tsv')
LINE = {int(r['year']): r for r in P if r['use'] == 'line'}; N = {y: int(r['patients']) for y, r in LINE.items()}
def printed(year, source): return [int(r['patients']) for r in P if r['year'] == str(year) and r['source'] == source][0]
CENTERS = (('needed to cover the country', 1500, 'about', 'NIMH estimate in GAO 1977, page 68'), ('running in July 1975', 507, '', 'GAO 1977, page 68'), ('funded by 1980', 700, 'more than', 'Mechanic and Rochefort 1990, page 305'))
MEN, WOMEN, MEN_SHARE = 628620, 91551, 25.5
M55, M80 = printed(1955, 'Mechanic and Rochefort'), printed(1980, 'Mechanic and Rochefort'); G63, G74 = printed(1963, 'GAO 1977'), printed(1974, 'GAO 1977')
def facts():
    return [('patients, end of 1955', f'{M55:,}', 'Mechanic and Rochefort 1990, Table 1'), ('patients, 2023', 'fewer than 40,000', 'NRI 2025, slides 7 and 23'),
            ('fall from 1955 to 2023, at least', f'{100 * (1 - 40000 / M55):.1f}%', 'worked out'), ('fall from 1963 to June 30, 1974', f'{100 * (1 - G74 / G63):.1f}%', f'worked out from {G63:,} and {G74:,}, GAO 1977, page 8'),
            ('fall from 1955 to the end of 1980', f'{100 * (1 - M80 / M55):.1f}%', f'worked out from {M55:,} and {M80:,}'), ('centers running in July 1975, of about 1,500 needed', f'{100 * 507 / 1500:.0f}%', 'worked out'),
            ('cases taken on by centers in 1974 that public mental hospitals had sent', f'{100 * 29300 / 780400:.1f}%', 'about 29,300 of 780,400, GAO 1977, page 69'), ('pages of the budget law of August 13, 1981', str(933 - 357 + 1), '95 Stat. 357 to 933'),
            ('page of that law with the repeal', str(560 - 357 + 1), '95 Stat. 560'), ('jail inmates waiting for a state hospital, 2023, states that answered', f'{sum(int(r["people_on_the_waiting_list"]) for r in W):,} in {len(W)} states', 'Treatment Advocacy Center 2024, Table 7'),
            ('men among adults in jail, 2011', f'{100 * MEN / (MEN + WOMEN):.1f}%', f'{MEN:,} men and {WOMEN:,} women, Bureau of Justice Statistics 2017, methodology'), ('men in jail over the mark for serious psychological distress, 2011-12', f'{MEN_SHARE}%', 'the same report, Table 2')]
def tables():
    T = {'1_patients_1950_2023.tsv': [['year', 'patients', 'printed_as', 'day', 'source', 'place']] + [[y, N[y]] + [LINE[y][k] for k in ('printed_as', 'day', 'source', 'place')] for y in sorted(N)],
         '2_centers.tsv': [['what', 'word', 'centers', 'source']] + [[a, w, n, s] for a, n, w, s in CENTERS],
         '3_waiting_in_jail_2023.tsv': [['state', 'people_waiting', 'days_as_printed']] + [list(r.values()) for r in sorted(W, key=lambda r: -int(r['people_on_the_waiting_list']))],
         '4_every_other_number.tsv': [['what', 'number', 'from']] + [list(f) for f in facts()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | {"fewer than " if LINE[y]["printed_as"] == "fewer than" else ""}{N[y]:,} | {LINE[y]["source"]}, {LINE[y]["place"]} |' for y in sorted(N)] + [f'| {a} | {b} | {c} |' for a, b, c in facts()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'got {got}, wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page_rows() if l not in page], [])
    ok('every year from 1950 to 1970 is on the line', all(y in N for y in range(1950, 1971)))
    ok('the Census, rounded, agrees with the other prints except in 1954 and 1970', sorted({int(r['year']) for r in P if r['use'] == 'compare' and int(r['year']) <= 1970 and abs(int(r['patients']) - N[int(r['year'])]) > 1000}), [1954, 1970])
    ok('the number of 1970 that differs is the one of 1969', printed(1969, 'NRI 2017') == printed(1970, 'NRI 2017'))
    ok('every year after 1955 is below the one before, until 2014', all(N[b] < N[a] for a, b in zip(sorted(N), sorted(N)[1:]) if 1955 <= a < 2014))
    ok('the numbers in the text', [f[1] for f in facts()], ['558,922', 'fewer than 40,000', '92.8%', '57.3%', '76.4%', '34%', '3.8%', '577', '204', '5,576 in 33 states', '87.3%', '25.5%'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
