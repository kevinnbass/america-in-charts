#!/usr/bin/env python3
"""The Patriot Act's secret searches: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, datetime, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = tsv('delayed_notice_reports_2007_2024.tsv')
KEYS = [k for k in ROWS[0] if k not in ('fiscal_year', 'report', 'table_2')]
D = {int(r['fiscal_year']): {k: int(r[k]) for k in KEYS} for r in ROWS}
YEARS = sorted(D)
DRUGS, TERROR, ALL = ({y: D[y][k] for y in YEARS} for k in ('warrants_drugs', 'warrants_terrorism', 'warrant_requests'))
SUM = {k: sum(D[y][k] for y in YEARS) for k in KEYS if k != 'court_districts_reporting'}
WORDS = {int(q['number']): q['words'] for q in tsv('quotations.tsv')}
STEPS = tsv('the_clause_step_by_step.tsv')
share = lambda a, b: f'{100 * a / b:.1f}'
def days(a, b): return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
def tables():
    T = {'1_warrant_requests_every_year.tsv': [['fiscal_year', 'warrant_requests', 'drugs', 'drugs_percent', 'terrorism', 'terrorism_percent', 'refused_by_a_judge', 'court_districts_reporting']]
         + [[y, ALL[y], DRUGS[y], share(DRUGS[y], ALL[y]), TERROR[y], share(TERROR[y], ALL[y]), D[y]['warrants_refused'], D[y]['court_districts_reporting']] for y in YEARS]
         + [['2007-2024', SUM['warrant_requests'], SUM['warrants_drugs'], share(SUM['warrants_drugs'], SUM['warrant_requests']), SUM['warrants_terrorism'], share(SUM['warrants_terrorism'], SUM['warrant_requests']), SUM['warrants_refused'], '']],
         '2_with_requests_to_extend_the_secrecy.tsv': [['fiscal_year', 'warrants_and_extensions', 'drugs', 'drugs_percent', 'terrorism', 'terrorism_percent']]
         + [[y, D[y]['all_requests'], D[y]['all_drugs'], share(D[y]['all_drugs'], D[y]['all_requests']), D[y]['all_terrorism'], share(D[y]['all_terrorism'], D[y]['all_requests'])] for y in YEARS]
         + [['2007-2024', SUM['all_requests'], SUM['all_drugs'], share(SUM['all_drugs'], SUM['all_requests']), SUM['all_terrorism'], share(SUM['all_terrorism'], SUM['all_requests'])]],
         '3_the_clause_before_and_after_september_11.tsv': [['day', 'days_from_september_11_2001', 'what_happened', 'is_the_clause_in_it']] + [[s['day'], days('2001-09-11', s['day']), s['what_happened'], s['is_the_clause_in_it']] for s in STEPS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year from 2007 to 2024 is there', YEARS, list(range(2007, 2025)))
    ok('warrants and extensions add up, every year, all, drugs, terrorism', all(D[y][a] == D[y][b] + D[y][c] for y in YEARS for a, b, c in (('all_requests', 'warrant_requests', 'extension_requests'), ('all_drugs', 'warrants_drugs', 'extensions_drugs'), ('all_terrorism', 'warrants_terrorism', 'extensions_terrorism'))))
    ok('granted, granted with changes and refused add up to the requests, every year', all(D[y]['warrants_granted'] + D[y]['warrants_granted_changed'] + D[y]['warrants_refused'] == ALL[y] for y in YEARS))
    ok('warrant requests, drugs, terrorism, refused', [SUM[k] for k in ('warrant_requests', 'warrants_drugs', 'warrants_terrorism', 'warrants_refused')], [186847, 135783, 1328, 406])
    ok('drugs, every year', [DRUGS[y] for y in YEARS], [300, 474, 844, 1764, 2693, 4321, 5191, 5982, 7173, 7059, 10431, 11496, 13067, 13822, 13827, 13021, 12278, 12040])
    ok('terrorism, every year', [TERROR[y] for y in YEARS], [6, 3, 6, 21, 11, 34, 39, 28, 76, 66, 107, 124, 127, 176, 126, 88, 145, 145])
    ok('of every 100', [share(SUM['warrants_drugs'], SUM['warrant_requests']), share(SUM['warrants_terrorism'], SUM['warrant_requests'])], ['72.7', '0.7'])
    ok('one in how many: terrorism, refused', [round(SUM['warrant_requests'] / SUM[k]) for k in ('warrants_terrorism', 'warrants_refused')], [141, 460])
    s = {y: 100 * DRUGS[y] / ALL[y] for y in YEARS}; t = {y: 100 * TERROR[y] / ALL[y] for y in YEARS}
    ok('smallest and largest share of drugs', [(f'{s[y]:.0f}', y) for y in (min(s, key=s.get), max(s, key=s.get))], [('62', 2008), ('80', 2013)])
    ok('largest share of terrorism', [(f'{t[y]:.1f}', y) for y in sorted(t, key=t.get)[-2:]], [('0.9', 2020), ('1.4', 2007)])
    ok('with extensions', [SUM['all_requests'], SUM['all_drugs'], SUM['all_terrorism'], share(SUM['all_drugs'], SUM['all_requests'])], [300787, 234631, 1733, '78.0'])
    ok('2007 and 2024: requests, districts', [ALL[2007], ALL[2024], D[2007]['court_districts_reporting'], D[2024]['court_districts_reporting']], [419, 17475, 48, 93])
    ok('most requests', max((v, y) for y, v in ALL.items()), (19666, 2021))
    ok('2024: granted, changed, refused, share of drugs', [D[2024][k] for k in ('warrants_granted', 'warrants_granted_changed', 'warrants_refused')] + [share(DRUGS[2024], ALL[2024])], [17424, 26, 25, '68.9'])
    ok('days after September 11: the hearing, the law', [days('2001-09-11', d) for d in ('2001-09-24', '2001-10-26')], [13, 45])
    ok('before April 2003 and after, by the Justice Department', 47 + 108, 155)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
