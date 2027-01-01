#!/usr/bin/env python3
"""Medicaid payments to health plans for people who had died: makes the tables from the rows in sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
num = lambda s: int(s) if s else ''
BANDS = tsv('audit_sample_by_size_band.tsv'); TOTAL = BANDS.pop()
EST = {r['what'].split(',')[0]: (int(r['total_dollars']), int(r['federal_dollars'])) for r in tsv('audit_estimate.tsv')}
OUT = tsv('audit_outcome_of_the_100.tsv'); WHY = tsv('audit_reasons_for_the_49.tsv'); AUDITS = tsv('earlier_audits.tsv')
WORDS = {r['key']: r['words'] for r in tsv('passages.tsv')}
def project(col): return sum(int(b['payments_flagged']) / int(b['payments_drawn']) * int(b[col]) for b in BANDS)
def room(): return sum(int(b['payments_flagged']) / int(b['payments_drawn']) * .5 for b in BANDS)
def before(): return [a for a in AUDITS if a['kind'] == 'audit' and a['issued'] < '2021-07-01']
def tables():
    T = {'1_the_estimate.tsv': [['what', 'total_dollars', 'federal_dollars', 'state_and_other_dollars', 'federal_share_percent']] + [[k, t, f, t - f if k == 'point estimate' else '', f'{100 * f / t:.1f}' if k == 'point estimate' else ''] for k, (t, f) in EST.items()],
         '2_the_100_payments.tsv': [['outcome', 'payments', 'dollars', 'federal_dollars']] + [[r['outcome'], r['payments'], r['dollars'], r['federal_dollars']] for r in OUT],
         '3_why_the_49_were_paid.tsv': [['reason', 'payments', 'dollars', 'federal_dollars']] + [[r['reason'], r['payments'], r['dollars'], r['federal_dollars']] for r in WHY],
         '4_from_49_payments_to_the_estimate.tsv': [['band', 'payments_flagged', 'payments_drawn', 'flagged_per_payment_drawn', 'dollars_used', 'projected_dollars']] + [[b['band'], b['payments_flagged'], b['payments_drawn'], f"{int(b['payments_flagged']) / int(b['payments_drawn']):.2f}", b['dollars_used'], f"{int(b['payments_flagged']) / int(b['payments_drawn']) * int(b['dollars_used']):.0f}"] for b in BANDS] + [['all', TOTAL['payments_flagged'], TOTAL['payments_drawn'], '', TOTAL['dollars_used'], f"{project('dollars_used'):.0f}"]],
         '5_earlier_audits.tsv': [['place_audited', 'report_number', 'issued', 'kind', 'issued_before_july_2021']] + [[a['place_audited'], a['report_number'], a['issued'], a['kind'], 'yes' if a in before() else 'no'] for a in sorted(AUDITS, key=lambda a: a['issued'])]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('estimate and its 90 percent range', EST, {'point estimate': (207501380, 138645710), 'lower limit': (170890166, 113597808), 'upper limit': (244112594, 163693612)})
    ok('the middle of the range is the estimate', [(EST['lower limit'][i] + EST['upper limit'][i]) / 2 == EST['point estimate'][i] for i in (0, 1)], [True, True])
    ok('the estimate stands in the sentence on the card', all(f'${v:,}' in WORDS['estimate'] for v in EST['point estimate']))
    ok('federal share, percent; the rest in dollars', [f"{100 * EST['point estimate'][1] / EST['point estimate'][0]:.1f}", EST['point estimate'][0] - EST['point estimate'][1]], ['66.8', 68855670])
    for c in ('payments_flagged', 'payments_drawn', 'payments_used_for_the_estimate'): ok('bands add up, ' + c, sum(int(b[c]) for b in BANDS), int(TOTAL[c]))
    for c in ('dollars_flagged', 'dollars_drawn', 'dollars_used', 'federal_dollars_used'): ok('bands add up within rounding, ' + c, abs(sum(int(b[c]) for b in BANDS) - int(TOTAL[c])) <= 2)
    ok('totals as printed', [int(TOTAL[c]) for c in ('payments_flagged', 'dollars_flagged', 'payments_drawn', 'dollars_drawn', 'payments_used_for_the_estimate', 'dollars_used', 'federal_dollars_used')], [409862, 408465511, 100, 257547, 49, 74039, 47873])
    ok('projected again from the three bands', [round(project(c)) for c in ('dollars_used', 'federal_dollars_used')], [207497062, 138645811]); ok('within the rounding of the printed dollars', all(abs(project(c) - EST['point estimate'][i]) <= room() for i, c in enumerate(('dollars_used', 'federal_dollars_used'))))
    ok('what became of the 100', [int(r['payments']) for r in OUT], [50, 5, 44, 1]); ok('dead before the month', sum(int(r['payments']) for r in OUT[:3]), 99); ok('not recovered when the list was sent, payments and dollars', [sum(num(r[c]) for r in OUT[1:3]) for c in ('payments', 'dollars', 'federal_dollars')], [49, 74039, 47873])
    ok('the five recovered later', [int(OUT[1][c]) for c in ('dollars', 'federal_dollars')], [6144, 4428])
    ok('reasons for the 49', [[int(r[c]) for c in ('payments', 'dollars', 'federal_dollars')] for r in WHY], [[29, 25068, 17313], [14, 36928, 23245], [4, 4936, 3158], [2, 7107, 4158]]); ok('reasons add up', [sum(int(r['payments']) for r in WHY), sum(int(r['dollars']) for r in WHY)], [49, 74039])
    ok('audits since 2016, and those issued before July 2021', [sum(a['kind'] == 'audit' for a in AUDITS), len(before())], [18, 13])
    ok('the 13 places', sorted(a['place_audited'] for a in before()), ['California', 'Florida', 'Georgia', 'Illinois', 'Indiana', 'Michigan', 'Minnesota', 'New York', 'North Carolina', 'Ohio', 'Tennessee', 'Texas', 'Wisconsin'])
    ok('earlier money and number of audits in the sentence', all(w in WORDS['earlier_money'] for w in ('18 audits', '$289 million', '$202 million'))); ok('Colorado, months between', (2019 - 2017) * 12 + 1 - 11 if 'November 2017' in WORDS['colorado_died'] and 'January 2019' in WORDS['colorado_died'] else None, 14)
    ok('status of the two recommendations', [r['status'] for r in tsv('recommendations_december_2026.tsv')], ['Closed Implemented', 'Open Unimplemented'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
