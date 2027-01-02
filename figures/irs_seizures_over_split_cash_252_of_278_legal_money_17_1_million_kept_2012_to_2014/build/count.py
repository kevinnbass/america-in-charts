#!/usr/bin/env python3
"""IRS seizures over split cash: makes the tables from the passages in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   reads the passages again, compares with the tables and the page; exit 1 on any difference"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return [l.rstrip('\n').split('\t') for l in f][1:]
P = {r[0]: r[3] for r in rows('passages.tsv')}
WORD = {'five': 5, 'six': 6, 'nine': 9}
def get(key, pattern):
    """the numbers that the pattern marks in a passage"""
    m = re.search(pattern, P[key]); assert m, (key, pattern)
    o = [WORD[g] if g in WORD else float(g) if '.' in g else int(g.replace(',', '')) for g in m.groups()]; return o[0] if len(o) == 1 else o
DRAWN, = [get('sample', r'total of (\d+) investigations')]; DROPPED = get('dropped', r'dropped (\w+) of'); UNCLEAR = get('split', r'For (\d+) investigations, we could not')
CASES, LEGAL, CRIME = get('split', r'For the (\d+) remaining investigations, we determined that (\d+) involved legal source funds and (\d+) involved'); TAX = get('split', r'identified by CI in (\d+) cases')
CLEAN, KEPT = get('kept', r'In these (\d+) cases, \$([\d.]+) million')
def pct(a, b): return round(100 * a / b)
def tables():
    biz, ind, sav, loan, oth = get('who', r'(\d+) \(83 percent\) were from a business and (\d+) .*?(\d+) from savings; (\d+) from loan.*?and (\w+) other'); dep, wd, both = get('how', r'(\d+) \(81.*?(\d+) \(16.*?and (\w+) \(3')
    allp, adm, jud, gi, rec = get('petitions_irs', r'total of (\d+) petitions, of which (\d+) .*?and (\d+) were.*?respect to (\d+) admin.*?respect to (\d+) judicial'); gd, md = get('petitions_doj', r'granted (\d+) petitions, and returned \$([\d.]+)'); dn, nd = get('petitions_doj', r'denied (\d+) petitions, declining to return \$([\d.]+)')
    y = re.findall(r'(20\d\d): (\d+)(?: investigations)?, (\d+)(?: assets)?, \$([\d.]+) million', P['by_year'])
    T = {'1_the_278_cases.tsv': [['group', 'cases', 'percent_of_278'], ['money legal, no other crime found', LEGAL, pct(LEGAL, CASES)], ['of these: tax violation established', TAX, pct(TAX, CASES)], ['of these: no evidence of hidden income', CLEAN, pct(CLEAN, CASES)], ['crime behind the money', CRIME, pct(CRIME, CASES)], ['all cases that could be judged', CASES, 100]],
         '2_the_252_cases_with_legal_money.tsv': [['what', 'cases', 'percent_of_252'], ['money of a business', biz, pct(biz, LEGAL)], ['money of an individual', ind, pct(ind, LEGAL)], ['  from savings', sav, pct(sav, LEGAL)], ['  from a loan, gift or inheritance', loan, pct(loan, LEGAL)], ['  other', oth, pct(oth, LEGAL)], ['cash paid in', dep, pct(dep, LEGAL)], ['cash taken out', wd, pct(wd, LEGAL)], ['both, or not determined', both, pct(both, LEGAL)]],
         '3_civil_seizures_over_split_cash_by_fiscal_year.tsv': [['fiscal_year', 'investigations', 'assets_seized', 'million_dollars_of_the_year']] + [list(r) for r in y],
         '4_petitions_for_the_money_2016_to_2018.tsv': [['decided_by', 'petitions', 'granted', 'denied', 'million_dollars_returned'], ['IRS', adm, gi, adm - gi, 9.9], ['Justice Department', jud, gd, dn, md], ['all', allp, gi + gd, adm - gi + dn, round(9.9 + md, 1)]]}
    assert biz + ind == dep + wd + both == LEGAL and sav + loan + oth == ind and adm + jud == allp and gd + dn == jud
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('drawn, dropped, not judged, judged', [DRAWN, DROPPED, UNCLEAR, CASES], [306, 5, 23, 278]); ok('they add up', DRAWN - DROPPED - UNCLEAR, CASES)
    ok('legal money and crime', [LEGAL, CRIME, LEGAL + CRIME], [252, 26, CASES]); ok('percent, as the report prints it', [pct(LEGAL, CASES), pct(CRIME, CASES)], [91, 9])
    ok('tax violation, none, kept', [TAX, CLEAN, KEPT], [21, 231, 17.1]); ok('231 is 252 without 21', LEGAL - TAX, CLEAN)
    shown = ' '.join(r[5] for r in rows('report_words_on_the_pictures.tsv')); ok('the sentence stands on the picture of page 9', P['sentence'] in shown); ok('the sentence stands on the picture of page 10', P['kept'].split('structuring). ')[1] in shown)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    want = []
    for n, x in tables().items():
        L = [l.split('\t') for l in x.splitlines()][1:]
        want += ['| ' + ' | '.join(c.strip() for c in l) + ' |' for l in L]
    for w in want: ok('on the page: ' + w, w in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
