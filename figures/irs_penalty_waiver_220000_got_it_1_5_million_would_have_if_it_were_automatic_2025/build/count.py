#!/usr/bin/env python3
"""Takes every number out of the official passages in sources/ and makes the tables (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['id']: r for r in read('passages.tsv')}
def grab(i, pat):
    m = re.search(pat, P[i]['passage']); assert m, (i, pat); return m.group(1)
def num(i, pat):
    s = grab(i, pat); k = 1_000_000 if s.endswith('million') else 1; return round(float(s.replace(' million', '').replace(',', '')) * k)
def usd(n): return f'${n:,}'
def waiver():
    got, could = num('waiver_count', r'nearly ([\d,]+) taxpayers'), num('waiver_count', r'over ([\d.]+ million) taxpayers')
    was, would = num('waiver_memo', r'from ([\d,]+) to'), num('waiver_memo', r'to ([\d.]+ million), with')
    return got, could, was, would
def tables():
    g, c, w, a = waiver(); E = read('eitc_national.tsv')
    couple, single, off = num('gain_couple', r'\$([\d,]+) \$'), num('gain_single', r'\$([\d,]+) \$'), num('deduction_couple', r'\$([\d,]+)')
    T = {'1_the_rules.tsv': [['rule', 'the_number', 'who_can_use_it', 'the_catch', 'passages'],
        ['Rent out your own home', f"fewer than {grab('rent_irs', r'fewer than (\d+) days')} days a year: the rent isn't reported", 'whoever also uses the home as a residence', 'more than 14 days of own use that year; no rental costs deducted; from day 15 all the rent counts', 'rent_irs, rent_home, rent_15, rent_law'],
        ['Zero federal tax on long-term gains', f'2027: taxable income up to {usd(couple)} (couple) or {usd(single)} (single)', 'whoever held the stock for more than a year', f'the gain is part of the taxable income; with the standard deduction of {usd(off)} a couple comes to about {usd(couple + off)} before it', 'gain_2027, gain_couple, gain_single, gain_year, gain_zero, deduction_couple'],
        ['Tax debts run out', f"generally {grab('debt_ten', r'has (\d+) years')} years from the assessment", 'whoever owes assessed federal tax', 'bankruptcy, a request for a payment plan or an offer to settle, life abroad and more stop or lengthen the clock', 'debt_ten, debt_code, debt_plan, debt_bankrupt, debt_law'],
        ['Late penalty waived', f"{grab('waiver_three', r'with (\w+) years')} clean years before", 'taxpayers with a record of filing and paying on time', 'generally on request until 2026; automatic waivers announced in July 2026, to be phased in; tax and interest remain due', 'waiver_ask, waiver_three, waiver_count, waiver_start'],
        ["Saver's Match", f"from 2027: {grab('match_half', r'up to (\d+)%')}% of the first {usd(num('match_half', r'first \$([\d,]+)'))}, at most {usd(num('match_half', r'contribution of \$([\d,]+)'))} a person a year", f"full match up to {usd(num('match_couple', r'\$([\d,]+)'))} (couple) or {usd(num('match_single', r'\$([\d,]+)'))} (single)", 'on request, with the 2027 return filed in 2028; no full-time students, no dependents; partial above these lines, none from $71,000 and $35,500', 'match_half, match_2028, match_couple, match_single, match_who, match_dependent, match_apply'],
        ['Earned Income Tax Credit', f"2026: up to {usd(num('credit_most', r'\$([\d,]+)'))} with three or more children", 'workers with low or moderate pay', 'on request, with a tax return; income limits; less with fewer children', 'credit_most, credit_fifth, credit_file']],
      '2_the_penalty_waiver.tsv': [['what', 'number', 'unit', 'year', 'passage'],
        ['Got the waiver through the manual process', g, 'taxpayers, "nearly"', 'fiscal 2025', 'waiver_count'], ['Would have gotten relief if it had been automatic', c, 'taxpayers, "over", estimate', 'fiscal 2025', 'waiver_count'],
        ['Waived a year before automation', w, 'penalties, estimate', 'memorandum of 2017', 'waiver_memo'], ['Waived a year with automation', a, 'penalties, estimate', 'memorandum of 2017', 'waiver_memo']],
      '3_earned_income_tax_credit_2014_2023.tsv': [['tax_year', 'got_it_percent', 'did_not_percent']] + [[r['tax_year'], r['share_who_got_it_percent'], f"{100 - float(r['share_who_got_it_percent']):.1f}"] for r in E]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = []
    for n, x in tables().items():
        for l in x.splitlines()[1:]:
            v = l.split('\t'); v = v[:4] if n[0] != '3' else v
            if n[0] == '2': v[1] = f'{int(v[1]):,}'
            if n[0] == '3': v = [v[0], v[1] + '%', v[2] + '%']
            o.append('| ' + ' | '.join(v) + ' |')
    return o
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every row stands on the page', [r for r in page_rows() if r not in page], [])
    ok('the waiver', waiver(), (220000, 1500000, 350000, 1700000))
    g, c, *_ = waiver(); ok('about seven times as many', round(c / g), 7); ok('the paper says seven', 'about seven times' in P['waiver_count']['passage'])
    ok('national row of 2023 agrees with the note', round(100 - float(grab('credit_2023', r'([\d.]+)%')), 1), float(read('eitc_national.tsv')[0]['share_who_got_it_percent']))
    ok('zero rate for a couple', num('gain_couple', r'\$([\d,]+) \$'), 102100)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    print('\n'.join(page_rows()))
