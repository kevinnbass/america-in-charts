#!/usr/bin/env python3
"""State prisoners by offense, end of 2022: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def prison(n): return {(r['group'], r['offense']): (int(r['prisoners']), r['percent_printed']) for r in read(n)}
STATE, FED = prison('state_2022_tables_16_17.tsv'), prison('federal_2022_tables_19_20.tsv')
REL = {r['offense']: r for r in read('releases_2018_table_1.tsv')}; YEARS = read('state_shares_1991_to_2022.tsv'); SEX = read('state_2022_possession_men_and_women.tsv')
ALL, FALL = STATE['Total', 'Total'][0], FED['Total', 'Total'][0]
POS, VIO, MUR, SEXA = (STATE[k][0] for k in (('Drug', 'Possession'), ('Violent', 'Violent'), ('Violent', 'Murder'), ('Violent', 'Rape/sexual assault')))
SIX = (('Violent', 'Violent'), ('Property', 'Property'), ('Public order', 'Public order'), ('Drug', 'Other'), ('Drug', 'Possession'), ('Other/unspecified', 'Other/unspecified'))
NAMES = {('Violent', 'Other'): 'Other violent', ('Property', 'Other'): 'Other property', ('Drug', 'Other'): 'Other drug offenses, dealing included', ('Public order', 'Other'): 'Other public order', ('Drug', 'Possession'): 'Drug possession', ('Violent', 'Murder'): 'Murder (with nonnegligent manslaughter)', ('Public order', 'DUI/DWI'): 'Drunk or drugged driving'}
GROUPS = ('Violent', 'Property', 'Drug', 'Public order', 'Other/unspecified')
def share(t, k): return f'{100 * t[k][0] / t["Total", "Total"][0]:.1f}'
def stay(): return 100 * (ALL - POS) / ALL
def tables():
    T = {'1_state_prisoners_by_offense_2022.tsv': [['group', 'offense', 'prisoners', 'percent_printed', 'percent_counted_again']] + [[g, NAMES.get((g, o), o), c, p, share(STATE, (g, o))] for (g, o), (c, p) in STATE.items()],
         '2_state_and_federal_2022.tsv': [['group', 'state_prisoners', 'state_percent', 'federal_prisoners', 'federal_percent']] + [[g, STATE[g, g][0], STATE[g, g][1], FED[g, g][0], FED[g, g][1]] for g in ('Total',) + GROUPS],
         '3_in_prison_2018_and_leaving_2018.tsv': [['offense', 'percent_of_state_prisoners_end_of_2018', 'percent_of_first_releases_2018']] + [[n, next(r for r in YEARS if r['year_end'] == '2018')[k], REL[o]['percent_of_releases']] for n, k, o in (('Drug possession', 'possession_percent', 'Possession'), ('All drug offenses', 'drug_percent', 'Drug'), ('Violent', 'violent_percent', 'Violent'))],
         '4_state_shares_1991_to_2022.tsv': [['year_end', 'possession_percent', 'all_drug_percent', 'violent_percent']] + [[r['year_end'], r['possession_percent'], r['drug_percent'], r['violent_percent']] for r in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = []
    for (g, n), (c, p) in STATE.items(): b = '**' if g == n else ''; o.append(f'| {b}{NAMES.get((g, n), n)}{b} | {b}{c:,}{b} | {b}{p}%{b} |')
    o += [f'| {g} | {STATE[g, g][1]}% | {STATE[g, g][0]:,} | {FED[g, g][1]}% | {FED[g, g][0]:,} |' for g in GROUPS + ('Total',)]
    return o + [f'| {r["year_end"]} | {r["possession_percent"]}% | {r["drug_percent"]}% | {r["violent_percent"]}% |' for r in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the three tables on the page', [l for l in page.splitlines() if l.startswith('| ') and not l.startswith(('| Offense', '| Group', '| End of'))] == page_rows())
    for w in (f'{POS:,} of {ALL:,}', f'{VIO:,}', f'{MUR:,}', f'{SEXA:,}', f'{REL["Possession"]["percent_of_releases"]}%', f'{REL["Violent"]["percent_of_releases"]}%', f'{SEX[2]["possession_percent_printed"]}%', f'{SEX[1]["possession_percent_printed"]}%', f'{ALL - POS:,}'): ok('on the page: ' + w, w in page)
    for n, t in (('state', STATE), ('federal', FED)):
        ok(n + ', printed percent is the count divided by the total, every row', [k for k in t if k[0] != 'Total' and abs(float(t[k][1]) - 100 * t[k][0] / t['Total', 'Total'][0]) > .0501], [])
        ok(n + ', the groups make the total, within 5', abs(sum(t[g, g][0] for g in GROUPS) - t['Total', 'Total'][0]) <= 5)
        for g in GROUPS[:4]:
            s = [c for (a, b), (c, _) in t.items() if a == g and b != g]
            if s: ok(f'{n}, offenses make the group {g}, within 5', abs(sum(s) - t[g, g][0]) <= 5)
    ok('possession, violence, all drugs, percent', [share(STATE, k) for k in (('Drug', 'Possession'), ('Violent', 'Violent'), ('Drug', 'Drug'))], ['3.6', '62.3', '12.6'])
    ok('possession and violence, people', [POS, VIO, ALL], [37790, 647585, 1039540])
    ok('six bars of the first card make 100 percent', round(sum(float(STATE[k][1]) for k in SIX), 1), 100.0)
    ok('murder, and rape or sexual assault, against possession, times', [f'{MUR / POS:.2f}', f'{SEXA / POS:.2f}'], ['4.17', '4.32'])
    ok('left if everyone in for possession had gone, percent', f'{stay():.1f}', '96.4')
    ok('not violent, percent, under a half', f'{100 * (ALL - VIO) / ALL:.1f}', '37.7')
    ok('federal: drugs, violence, percent', [share(FED, (k, k)) for k in ('Drug', 'Violent')], ['45.9', '7.3'])
    ok('state prisoners for each federal one', f'{ALL / FALL:.1f}', '7.2')
    ok('first releases 2018: possession, violence', [REL[k]['percent_of_releases'] for k in ('Possession', 'Violent')], ['8.6', '29.8'])
    ok('men, women, percent', [f'{100 * int(r["possession"]) / int(r["prisoners"]):.1f}' for r in SEX], [r['possession_percent_printed'] for r in SEX])
    ok('possession, all years', [r['possession_percent'] for r in YEARS], '8.2 4.6 5.3 4.1 3.7 3.6 3.5 3.4 3.5 3.7 3.7 3.8 3.2 3.4 3.6'.split())
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
