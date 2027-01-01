#!/usr/bin/env python3
"""FEMA's fiscal 2023 money for migrants and its quarterly reports: makes tables/*.tsv from the word-for-word passages in sources/passages.tsv.
  python3 build/count.py           writes the tables
  python3 build/count.py --check   counts again, compares with the tables, the README and the texts of the cards; exit 1 on any difference
  python3 build/count.py --check ig2026=FILE ig2023=FILE   also looks up each passage in a text made with pdftotext -layout from the official file
                                   (the passages of ig2026 p. 17 and ig2023 p. 18 and 19 are scans: read them in the pictures in sources/)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import datetime
from decimal import Decimal
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = tsv('sources/passages'); P = {r['key']: r for r in ROWS}
def words(k): return P[k]['exact_words']
def where(k): return f"{P[k]['source_key']} p. {P[k]['page']}".replace('p. answer', 'answer')
def mil(k, i=0): return Decimal(re.findall(r'\$([\d.]+)', words(k))[i])
def day(k): return datetime.strptime(re.search(r'[A-Z][a-z]+ \d+, \d{4}', words(k))[0], '%B %d, %Y').date()
def months(a, b): return (b.year - a.year) * 12 + b.month - a.month
def show(d): d = Decimal(d); return f'{d:.1f}' if d % 1 else f'{d:.0f}'
COLLECTED = 0 if 'did not collect any quarterly reports' in words('zero') else None
def tables():
    u, i, t = (mil('questioned_efsp', n) for n in range(3)); su, si, st = (mil('questioned_ssp', n) for n in range(3))
    T = {'1_what_was_required_and_what_was_collected.tsv': [['what', 'number', 'where'],
            ['Awarded for fiscal 2023, million dollars', show(mil('award_efsp_2023')), where('award_efsp_2023')],
            ['  of it under the December 2022 stopgap law, million dollars', show(mil('cr')), where('cr')],
            ['  of it out of the law for the year, million dollars', show(mil('annual')), where('annual')],
            ['Quarterly spending reports collected by FEMA and the board', COLLECTED, where('zero')],
            ['Called unsupported, million dollars', show(u), where('questioned_efsp')],
            ['Called ineligible, million dollars', show(i), where('questioned_efsp')],
            ['Months from the end of the spending to the planned end of the review', months(day('paid_out'), day('review_end')), where('paid_out') + ' and ' + where('review_end')]],
         '2_both_migrant_funds.tsv': [['fund', 'fiscal_year', 'awarded_million_dollars', 'where'],
            ['Emergency Food and Shelter Program, humanitarian relief', 2023, show(mil('award_efsp_2023')), where('award_efsp_2023')],
            ['Shelter and Services Program', 2023, show(mil('award_ssp_2023')), where('award_ssp_2023')],
            ['Shelter and Services Program', 2024, show(mil('award_ssp_2024')), where('award_ssp_2024')],
            ['Together', '2023 and 2024', show(mil('award_efsp_2023') + mil('award_ssp_2023') + mil('award_ssp_2024')), 'sum']],
         '3_what_the_auditors_questioned.tsv': [['fund', 'unsupported_million_dollars', 'ineligible_million_dollars', 'together', 'where'],
            ['Emergency Food and Shelter Program, humanitarian relief', show(u), show(i), show(t), where('questioned_efsp')],
            ['Shelter and Services Program', show(su), show(si), show(st), where('questioned_ssp')]],
         '4_the_audit_of_2023.tsv': [['what', 'million_dollars', 'where'],
            ['Spending the groups had reported', show(mil('earlier_sample')), where('earlier_sample')],
            ['Spending the auditors checked', show(mil('earlier_sample', 1)), where('earlier_sample')],
            ['Questioned, because the documents were missing', show(mil('earlier_questioned')), where('earlier_questioned')],
            ['Labor costs in it that the board found to be in line with the contract', show(mil('earlier_fema')), where('earlier_fema')]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def readme_rows(): return ['| ' + ' | '.join(c.strip() for c in l.split('\t')) + ' |' for x in tables().values() for l in x.splitlines()[1:]]
def plain(s):
    s = ' '.join(s.translate({0x2019: "'", 0x2018: "'", 0x201c: '"', 0x201d: '"'}).split()); return re.sub(r'(?<=[A-Za-z\])])\d{1,2}(?=[ .,])', '', s)
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('passages', len(ROWS), 31); ok('quarterly reports collected', COLLECTED, 0); ok('the award', mil('award_efsp_2023'), Decimal(425))
    ok('the two parts add up to the award', mil('cr') + mil('annual'), mil('award_efsp_2023'))
    ok('the whole award is called unsupported', mil('questioned_efsp') == mil('award_efsp_2023') == mil('cannot_verify')); ok('called ineligible', mil('questioned_efsp', 1), Decimal(0))
    ok('unsupported and ineligible add up', all(mil(k) + mil(k, 1) == mil(k, 2) for k in ('questioned_efsp', 'questioned_ssp')))
    ok('both funds, million dollars', mil('award_efsp_2023') + mil('award_ssp_2023') + mil('award_ssp_2024'), Decimal('1429.7'))
    ok('days', [str(day(k)) for k in ('paid_out', 'review_end', 'target')], ['2024-12-31', '2026-09-30', '2026-12-31']); ok('months', months(day('paid_out'), day('review_end')), 21)
    ok('the audit of 2023', [show(mil('earlier_sample')), show(mil('earlier_sample', 1)), show(mil('earlier_questioned')), show(mil('earlier_fema'))], ['35.3', '12.9', '7.4', '7.3'])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: R = f.read()
    for l in readme_rows(): ok('in the README', l if l in R else 'missing: ' + l, l)
    for k in ('zero', 'cannot_verify', 'own_word', 'rule', 'promise', 'ask_close', 'final_reports'): ok('quoted whole in the README: ' + k, words(k) in R)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for r in ROWS:
            if r['source_key'] == k and (k, r['page']) not in (('ig2026', '17'), ('ig2023', '18'), ('ig2023', '19')): ok(f"{k}: {r['key']} is in the text", plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
