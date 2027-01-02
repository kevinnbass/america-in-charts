#!/usr/bin/env python3
"""Fundraising stamps, and the bills for a prostate cancer stamp: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, datetime, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def words(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', f.read())))
STAMPS = sorted(rows('fundraising_stamps.tsv'), key=lambda r: -float(r['raised_million_dollars']))
ACTIONS, DEATHS = rows('bill_actions.tsv'), {r['cancer']: r for r in rows('deaths.tsv')}
BILLS = [('105', 'HR', '1585', 'breast cancer'), ('105', 'HR', '2545', 'prostate cancer'), ('105', 'S', '1389', 'prostate cancer'), ('106', 'HR', '2562', 'prostate cancer')]
def raised(name): return float(next(r for r in STAMPS if r['stamp'].startswith(name))['raised_million_dollars'])
def acts(c, k, n): return [r for r in ACTIONS if (r['congress'], r['kind'], r['number']) == (c, k, n)]
def bill(c, k, n, what):
    a = acts(c, k, n); last = max(r['date'] for r in a); end = [r['action'] for r in a if r['date'] == last and not r['action'].startswith(('Introduced', 'Sponsor', 'Signed'))][-1]
    return [c, k, n, what, min(r['date'] for r in a), last, end, 'yes' if any('Passed' in r['action'] for r in a) else 'no', 'yes' if any('Public Law' in r['action'] for r in a) else 'no']
def tables():
    T = {'1_money_raised_by_fundraising_stamps.tsv': [['stamp', 'for', 'first_sold', 'ordered_or_chosen_by', 'raised_million_dollars']] + [[r[k] for k in ('stamp', 'for', 'first_sold', 'ordered_or_chosen_by', 'raised_million_dollars')] for r in STAMPS] + [['(none)', 'prostate cancer research', '', '', '0']],
         '2_bills.tsv': [['congress', 'kind', 'number', 'stamp_for', 'introduced', 'last_action', 'what_it_was', 'passed_a_chamber', 'became_law']] + [bill(*b) for b in BILLS],
         '3_deaths.tsv': [['cancer', 'group', 'estimated_deaths_2026', 'deaths_per_100000_a_year_2020_2024']] + [[c, r['group'], r['estimated_deaths_2026'], r['deaths_per_100000_a_year_2020_2024_age_adjusted']] for c, r in DEATHS.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in STAMPS: ok('on the page: ' + r['stamp'], re.search(re.escape(f"| {r['stamp']} |") + r'.*\| ' + {'0.023': r'\$23,000', '101': r'more than \$101 million'}.get(r['raised_million_dollars'], r'.*\$' + re.escape(r['raised_million_dollars']) + ' million'), page) is not None)
    ok('fundraising stamps, and those for prostate cancer', [len(STAMPS), sum('prostate' in r['for'].lower() for r in STAMPS)], [7, 0])
    ok('amounts, million dollars', [float(r['raised_million_dollars']) for r in STAMPS], [101, 10.6, 9, 3.2, 2.5, 1.8, .023])
    ok('cents raised by one breast cancer stamp, rounded', round(raised('Breast') / 1100 * 100), 9)
    ok('bills for prostate cancer: passed a chamber, became law', [bill(*b)[7:] for b in BILLS[1:]], [['no', 'no']] * 3)
    ok('last action on each was a committee', ['eferred to' in bill(*b)[6] for b in BILLS[1:]], [True] * 3)
    ok('the breast cancer bill passed and became law', bill(*BILLS[0])[7:], ['yes', 'yes'])
    ok('House vote', any('422 - 3' in r['action'] for r in acts('105', 'HR', '1585')))
    d = [datetime.date.fromisoformat(x) for x in (bill(*BILLS[0])[5], bill(*BILLS[1])[4])]; ok('days from the breast cancer law to the first prostate cancer bill', (d[1] - d[0]).days, 43)
    for n in ('hr2545_105.htm', 's1389_105.htm', 'hr2562_106.htm'): ok('title of ' + n, 'contribute to funding for prostate cancer research through the voluntary purchase of certain specially issued United States postage stamps' in words(n))
    ok('breast cancer law', 'contribute to funding for breast cancer research' in words('plaw105_41.htm') and '70 percent' in words('plaw105_41.htm'))
    ok('animals in the law of 2010', all(x in words('plaw111_241.htm') for x in ('African Elephant Conservation Fund', 'Rhinoceros and Tiger Conservation Fund')))
    ok('deaths', [(int(r['estimated_deaths_2026']), r['deaths_per_100000_a_year_2020_2024_age_adjusted']) for r in DEATHS.values()], [(42140, '18.9'), (36320, '18.9')])
    for x in ('42,140', '36,320', '18.9', '422 to 3', '43 days'): ok('on the page: ' + x, x in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
