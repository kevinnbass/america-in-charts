#!/usr/bin/env python3
"""Counts the 200 records again from sources/, two ways, and checks the numbers of the page.
  python3 -IB build/count.py           writes tables/*.tsv
  python3 -IB build/count.py --check   counts again and compares; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; STATES = ('Indiana', 'Colorado')
def tsv(n): return list(csv.DictReader(open(ROOT / 'sources' / n, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
R = tsv('appendix_d.tsv'); W = {(p['key'], p['report']): p['words'] for p in tsv('passages.tsv')}
OUTRIGHT = ('documentation', 'credentials', 'diagnosis_or_referral'); MAYBE = ('not_fully_described', 'nontherapy_time', 'activities_or_care', 'group_activities'); MONEY = ('in_order_dollars', 'improper_dollars', 'potentially_improper_dollars')
PRINTED = {'Indiana': (967294, 2860, 433472, 530962), 'Colorado': (610933, 862, 189608, 420463)}      # the line of totals under Appendix D: paid, in order, improper, potentially improper
FINDINGS = [('all_100', 'Any improper or potentially improper payment', 'both'), ('not_fully_described', 'Notes did not fully describe the therapy', 'potentially improper'), ('improper', 'At least one payment found improper outright', 'improper'),
            ('documentation', 'Notes or visit records broke the documentation rules', 'improper'), ('nontherapy_time', 'Possible meal, break or nap time billed as therapy', 'potentially improper'), ('activities_or_care', 'Play, schoolwork or care that may not be covered', 'potentially improper'),
            ('group_activities', 'Possible group activity billed as one-on-one', 'potentially improper'), ('credentials', 'Staff without the appropriate credentials', 'improper'), ('notes_missing', 'Session notes missing for one or more days', 'improper'), ('diagnosis_or_referral', 'Required diagnostic evaluation or referral not documented', 'improper')]
def said(key, state):
    """the count in the auditors' sentence"""
    t = W[key, state]; m = re.search(r'\((\d+) sampled enrollee-months\)|(?:all|for) (\d+) (?:of the 100 )?sampled', t); return int(m[1] or m[2])
def marked(key, state):
    """the count in Appendix D, record by record; None where Appendix D has no column"""
    r = [x for x in R if x['state'] == state]
    if key == 'notes_missing': return None
    if key == 'improper': return sum(any(x[k] == '1' for k in OUTRIGHT) for x in r)
    if key == 'all_100': return sum(any(x[k] == '1' for k in OUTRIGHT + MAYBE) for x in r)
    return sum(x[key] == '1' for x in r)
def total(state, col): return sum(int(x[col]) for x in R if x['state'] == state)
def tables():
    F = [['finding', 'kind', 'indiana_of_100', 'colorado_of_100', 'both_of_200']] + [[name, kind, said(k, 'Indiana'), said(k, 'Colorado'), said(k, 'Indiana') + said(k, 'Colorado')] for k, name, kind in FINDINGS]
    D = [['state', 'paid_for_the_100_records', 'found_improper', 'potentially_improper', 'in_order']] + [[s, PRINTED[s][0], PRINTED[s][2], PRINTED[s][3], PRINTED[s][1]] for s in STATES] + [['both', *(sum(PRINTED[s][i] for s in STATES) for i in (0, 2, 3, 1))]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_findings.tsv', F), ('2_dollars.tsv', D))}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items(): ok('table ' + n, (ROOT / 'tables' / n).read_text(encoding='utf-8') == t, True)
    ok('records', [sum(x['state'] == s for x in R) for s in STATES], [100, 100])
    for k, _, _ in FINDINGS:
        for s in STATES:
            if marked(k, s) is not None: ok(f'{s}, {k}: sentence and Appendix D', marked(k, s), said(k, s))
    ok('the ten bars', [sum(said(k, s) for s in STATES) for k, _, _ in FINDINGS], [200, 194, 190, 188, 173, 149, 104, 44, 43, 29])
    for s in STATES:
        paid, good, wrong, maybe = PRINTED[s]; ok(f'{s}: three parts make the whole', good + wrong + maybe, paid)
        for c, v in zip(('paid_dollars',) + MONEY, PRINTED[s]): ok(f'{s}, {c}: rows against the printed total, rounding at most 6 dollars', abs(total(s, c) - v) <= 6, True)
        ok(f'{s}: improper dollars stand where a mark for improper stands', all((int(x['improper_dollars']) > 0) == any(x[k] == '1' for k in OUTRIGHT) for x in R if x['state'] == s), True)
    ok('records with a payment in order', [sum(int(x['in_order_dollars']) > 0 for x in R if x['state'] == s) for s in STATES], [17, 9])
    only = [sum(x['documentation'] == '1' and x['credentials'] == x['diagnosis_or_referral'] == '0' for x in R if x['state'] == s) for s in STATES]; ok('documentation the only outright finding', only, [53, 70]); ok('both states', sum(only), 123)
    ok('improper share of the dollars, percent', [round(100 * PRINTED[s][2] / PRINTED[s][0]) for s in STATES], [45, 31])
    print('count:', 'PASS' if not bad else f'FAIL {bad}'); return bool(bad)
if __name__ == '__main__':
    if sys.argv[1:] == ['--check']: sys.exit(check())
    if sys.argv[1:]: sys.exit(__doc__)
    for n, t in tables().items(): (ROOT / 'tables' / n).write_text(t, encoding='utf-8')
