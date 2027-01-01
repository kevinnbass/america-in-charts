#!/usr/bin/env python3
"""Insurance that a bank picks: makes the tables from the passages and the federal rule in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, hashlib, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def text(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(text(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('sources/passages.tsv')}; words = lambda k: PAS[k]['exact_words']
RULE_FILE = 'sources/12_cfr_1024_37_edition_2026.xml'; RULE = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', text(RULE_FILE))))
WORD = {'two': 2, 'ten': 10}
def times(k='range'): a, b = re.search(r'can be (\w+) to (\w+) times higher', words(k)).groups(); return WORD[a], WORD[b]
def percents(k): return [float(x) for x in re.findall(r'(\d+(?:\.\d+)?)%', words(k))]
def claims():
    """share of the premium that went to claims, percent, by year"""
    v = percents('ratios_2006_2011'); assert len(v) == 6; return dict(zip(range(2006, 2012), v)) | {2012: percents('ratio_2012')[0]}
def expected(): return percents('expected_ratio')[1]
def ordinary(): return int(re.search(r'around (\d+) percent', words('voluntary_ratio'))[1])
def chase(): return int(percents('chase')[0])
def penalties(): return {k: int(re.search(r'\(\$([\d,]+)\)', words('penalty_' + k))[1].replace(',', '')) for k in ('assurant', 'qbe', 'balboa')}
def days():
    """days in the federal rule: first letter before the charge, second letter after the first, second letter before the charge, cancel and refund"""
    f = lambda p: int(re.search(p, RULE)[1])
    return {'first_letter_at_least_days_before_a_charge': f(r'at least (\d+) days before a servicer assesses on a borrower such charge'), 'second_letter_at_least_days_after_the_first': f(r'until at least (\d+) days after delivering'), 'second_letter_at_least_days_before_a_charge': f(r'at least (\d+) days before a servicer assesses on a borrower a premium charge'), 'cancel_and_refund_within_days_of_the_proof': f(r'Within (\d+) days of receiving, from the borrower or otherwise, evidence')}
def tables():
    a, b = times(); T = {'1_price_against_your_own_policy.tsv': [['policy', 'times_the_price_low', 'times_the_price_high'], ['your_own', 1, 1], ['picked_by_the_bank', a, b]],
        '2_claims_share_of_the_premium_2006_2012.tsv': [['year', 'percent_of_premium']] + [[y, v] for y, v in claims().items()],
        '3_penalties_2013.tsv': [['order', 'dollars']] + [[k, v] for k, v in penalties().items()] + [['together', sum(penalties().values())]],
        '4_days_in_the_federal_rule.tsv': [['what', 'days']] + [[k, v] for k, v in days().items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    a, b = times(); p = penalties(); d = list(days().values())
    return [f'| The bank\'s pick against insurance people buy themselves | {a} to {b} times higher |', f'| Share of premium and risk that went to JPMorgan Chase\'s reinsurer | {chase()}% |', f'| Penalties: Assurant, QBE, QBE for Balboa | ${p["assurant"]:,} + ${p["qbe"]:,} + ${p["balboa"]:,} = ${sum(p.values()):,} |'] + [f'| {y} | {v}% |' for y, v in claims().items()] + [f'| First letter | at least {d[0]} days before any charge |', f'| Second letter | at least {d[1]} days after the first and {d[2]} days before any charge |', f'| Cancel and refund | within {d[3]} days of getting the proof |']
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    pin = next(r for r in tsv('sources.tsv') if r['key'] == 'rule')['sha256_of_the_official_file']
    with open(f'{ROOT}/{RULE_FILE}', 'rb') as f: ok('the rule is the official file', hashlib.sha256(f.read()).hexdigest() == pin)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    page = text('README.md').splitlines(); ok('rows on the page', [r for r in page_rows() if r not in page], [])
    ok('number rows on the page', len([l for l in page if l.startswith('| ') and re.search(r'\d', l)]), len(page_rows()))
    ok('the range, in both press releases', [times(), times('range_again')], [(2, 10), (2, 10)])
    ok('claims, percent of premium', list(claims().values()), [24.7, 19.4, 17.3, 22.8, 24.3, 24.7, 42.8])
    ok('under 25 in every year from 2006 to 2011', all(claims()[y] < 25 for y in range(2006, 2012)))
    ok('expected and ordinary', [expected(), ordinary()], [58.1, 63]); ok('Chase, percent', chase(), 75)
    ok('penalties together', sum(penalties().values()), 24000000); ok('days in the rule', list(days().values()), [45, 30, 15, 15])
    ok('edition of the rule', '2026-01-01' in text(RULE_FILE)); ok('every passage has its source', all(r['source'] in {s['key'] for s in tsv('sources.tsv')} for r in PAS.values()))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
