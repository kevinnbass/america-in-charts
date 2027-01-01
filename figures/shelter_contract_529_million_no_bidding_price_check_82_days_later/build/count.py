#!/usr/bin/env python3
"""The Pecos shelter contract: makes tables/ from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
  python3 build/count.py --check pecos=FILE five=FILE   also looks up each passage in the text of the two audits (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
FIG = {r['key']: r for r in tsv('figures')}; FORE = tsv('forecasts_june_2021'); FIVE = tsv('five_other_contracts'); WORDS = {r['key']: r for r in tsv('passages')}
def n(k): return int(FIG[k]['value'])
def d(k): return date.fromisoformat(FIG[k]['value'])
def after(k): return (d(k) - d('award')).days
def tables():
    T = {'1_what_happened_when.tsv': [['day', 'days_from_the_award', 'what', 'page']] + [[FIG[k]['value'], after(k), FIG[k]['what'], FIG[k]['page']] for k in ('offer', 'proposal', 'quote', 'award', 'plan', 'check')],
         '2_contract_and_price_check.tsv': [['what', 'dollars', 'percent_of_the_contract']] + [[FIG[k]['what'], n(k), f'{100 * n(k) / n("contract"):.1f}'] for k in ('contract', 'lease', 'care', 'management', 'total')],
         '3_beds_short_in_june_2021_by_forecast.tsv': [['forecast_made', 'beds_short_in_june_2021', 'page']] + [[r['forecast_made'], r['beds_short_in_june_2021'], r['page']] for r in FORE],
         '4_five_other_contracts.tsv': [['contract', 'place', 'paid_dollars', 'what_the_audit_says_about_the_price_evaluation', 'pages']] + [[r[k] for k in ('contract', 'place', 'paid_dollars', 'what_the_audit_says_about_the_price_evaluation', 'pages')] for r in FIVE]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def plain(s): return re.sub(r'\s+', ' ', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})))
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    ok('days from proposal to award', -after('proposal'), 3); ok('days from quote to award', -after('quote'), 1); ok('days from offer to award', -after('offer'), 11)
    ok('days from award to the written price check', after('check'), 82); ok('days from award to the acquisition plan', after('plan'), 70)
    ok('the contract', n('contract'), 529533833); ok('the three parts add up to the total', n('lease') + n('care') + n('management') == n('total'))
    ok('the price check', n('total'), 244824275); ok('times as much', f'{n("contract") / n("total"):.2f}', '2.16'); ok('price check in percent of the contract', f'{100 * n("total") / n("contract"):.0f}', '46')
    ok('later numbers of the contract', [FIG[k]['value'] for k in ('beds', 'changes', 'value_after_changes', 'spent', 'bidding_months', 'waiting')], ['2000', '15', '795.4', '713.9', '3', '4000'])
    ok('forecasts for June 2021', [int(r['beds_short_in_june_2021']) for r in FORE], [3000, 4000, 6000, 8000, 8000, 9000])
    days = (d('award') - date.fromisoformat(FORE[0]['forecast_made'])).days; ok('days from the first forecast to the award, more than five months', days, 165)
    ok('five other contracts, paid', f'{sum(round(float(r["paid_dollars"]) * 100) for r in FIVE) / 100:.2f}', '2830438041.35'); ok('how many', len(FIVE), 5)
    ok('the passage on the card', '$245 million, not the $529 million' in WORDS['card']['exact_words'])
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for w in WORDS.values():
            if w['audit'] == {'pecos': 'A-03-22-00353', 'five': 'A-06-22-07000'}[k]: ok(f'page {w["page"]}: the passage is in the audit', plain(w['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check([x.split('=', 1) for x in sys.argv[1:] if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
