#!/usr/bin/env python3
"""How federal criminal cases ended: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def pct(a, b): return str((D(100) * a / b).quantize(D('0.1'), rounding=ROUND_HALF_UP))
N = ('defendants', 'not_convicted', 'dismissed', 'acquitted_by_judge', 'acquitted_by_jury', 'convicted', 'pleaded_guilty', 'convicted_by_judge', 'convicted_by_jury')
COURTS = {r['period_end']: {k: int(r[k]) for k in N} for r in read('sources/courts_defendants_by_outcome.tsv')}
BJS = {(int(r['fiscal_year']), r['group']): r for r in read('sources/bjs_table_6.tsv')}
NOW = BJS[2024, 'All offenses']
def acquitted(p): return COURTS[p]['acquitted_by_judge'] + COURTS[p]['acquitted_by_jury']
def jury(p): return COURTS[p]['acquitted_by_jury'] + COURTS[p]['convicted_by_jury']
def judge(p): return COURTS[p]['acquitted_by_judge'] + COURTS[p]['convicted_by_judge']
def trial(p): return jury(p) + judge(p)
def label(p): return {'1990-06-30': 'Year to June 1990', '2026-06-30': 'Year to June 2026'}.get(p, p[:4])
def shares(p): c = COURTS[p]; n = c['defendants']; return [pct(c['pleaded_guilty'], n), pct(c['dismissed'], n), pct(trial(p), n), pct(acquitted(p), n), pct(acquitted(p), trial(p))]
def tables():
    B = ('defendants', 'pleaded_guilty_percent', 'convicted_at_trial_percent', 'dismissed_percent', 'acquitted_at_trial_percent', 'convicted_percent', 'not_convicted_percent')
    T = {'1_how_cases_ended_bjs_2019_2024.tsv': [('fiscal_year', 'group') + B] + [(y, g) + tuple(r[k] for k in B) for (y, g), r in BJS.items()],
         '2_trial_verdicts_and_acquittals_courts_1990_2026.tsv': [('period_end', 'defendants', 'trial_verdicts', 'acquitted', 'pleaded_guilty_percent', 'dismissed_percent', 'trial_verdict_percent', 'acquitted_percent', 'acquitted_percent_of_trial_verdicts')] + [[p, COURTS[p]['defendants'], trial(p), acquitted(p)] + shares(p) for p in COURTS],
         '3_judge_and_jury_courts_1990_2026.tsv': [('period_end', 'verdicts_by_judge', 'acquitted_by_judge', 'acquitted_percent_judge', 'verdicts_by_jury', 'acquitted_by_jury', 'acquitted_percent_jury')] + [(p, judge(p), COURTS[p]['acquitted_by_judge'], pct(COURTS[p]['acquitted_by_judge'], judge(p)), jury(p), COURTS[p]['acquitted_by_jury'], pct(COURTS[p]['acquitted_by_jury'], jury(p))) for p in COURTS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = []
    for (y, g), r in BJS.items():
        if g == 'All offenses' or y == 2024: o.append(f'| {y}, {g.lower()} | {int(r["defendants"]):,} | {r["pleaded_guilty_percent"]}% | {r["convicted_at_trial_percent"]}% | {r["dismissed_percent"]}% | {r["acquitted_at_trial_percent"]}% |')
    for p in COURTS: a, b, c, d, e = shares(p); o.append(f'| {label(p)} | {COURTS[p]["defendants"]:,} | {a}% | {b}% | {trial(p):,} | {c}% | {acquitted(p):,} | {d}% | {e}% |')
    return o
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for p, c in COURTS.items():
        if not (c['defendants'] == c['not_convicted'] + c['convicted'] and c['not_convicted'] == c['dismissed'] + acquitted(p) and c['convicted'] == c['pleaded_guilty'] + c['convicted_by_judge'] + c['convicted_by_jury']): ok(f'courts, {p}: the parts add up to the totals', False)
    ok('courts: number of periods whose parts add up', len(COURTS), 29)
    for k, r in BJS.items():
        v = {x: D(r[x]) for x in r if x.endswith('percent')}
        if max(abs(v['convicted_percent'] - v['pleaded_guilty_percent'] - v['convicted_at_trial_percent']), abs(v['not_convicted_percent'] - v['dismissed_percent'] - v['acquitted_at_trial_percent']), abs(100 - v['convicted_percent'] - v['not_convicted_percent'])) > D('0.1'): ok(f'bureau, {k}: shares add up within rounding', False)
    ok('bureau: felonies and misdemeanors make all, 2024', int(BJS[2024, 'Felony']['defendants']) + int(BJS[2024, 'Misdemeanor']['defendants']), int(NOW['defendants']))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith(('| 19', '| 20', '| Year to'))] == page_rows())
    ok('bureau, 2024: defendants, plea, trial conviction, dismissed, acquitted', [NOW[k] for k in ('defendants', 'pleaded_guilty_percent', 'convicted_at_trial_percent', 'dismissed_percent', 'acquitted_at_trial_percent')], ['74253', '91.0', '2.0', '6.6', '0.3'])
    a, z = '1990-06-30', '2024-09-30'
    ok('courts, trial verdicts, 1990 and 2024', [trial(a), trial(z)], [7874, 1723]); ok('percent of defendants', [shares(a)[2], shares(z)[2]], ['13.9', '2.3'])
    ok('courts, acquitted 2024, percent of verdicts', [acquitted(z), shares(z)[4]], [220, '12.8'])
    ok('acquitted under half a percent in 2010, 2015, 2020', [shares(f'{y}-09-30')[3] for y in (2010, 2015, 2020)], ['0.4', '0.4', '0.3'])
    ok('without a jury verdict, 2024, percent', pct(COURTS[z]['defendants'] - jury(z), COURTS[z]['defendants']), '98.0')
    with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: words = f.read()
    ok('suspects declined, 2024', '25.4% of 105,518' in words and '25.4% of the 105,518 suspects' in '\n'.join(page))
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: seal = [l.split(None, 1) for l in f.read().splitlines()]
    def sha(n):
        with open(f'{ROOT}/{n}', 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
    ok('files changed since the page was made', [n for h, n in seal if sha(n) != h], [])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
