#!/usr/bin/env python3
"""Makes the three tables out of sources/passages.tsv (Python 3 alone).
  python3 build/count.py                 writes tables/*.tsv
  python3 build/count.py --check         makes them again, compares them with the files and the page; exit 1 on any difference
  python3 build/count.py --check KEY=FILE ...   also looks the passage KEY up in a text that you saved yourself"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p):
    with open(f'{ROOT}/{p}', encoding='utf-8') as f: return f.read()
P = {r['key']: r for r in csv.DictReader(read('sources/passages.tsv').splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE)}
W = lambda k: P[k]['words']
def num(k, pat): return float(re.sub(r'\D(?=\d{3})', '', re.search(pat, W(k)).group(1)))
NO, YES = num('swiss_vote', r'mit ([\d ]+) Nein'), num('swiss_vote', r'gegen ([\d ]+) Ja')
MEN, WOMEN = num('poland_men', r'(.+)'), num('poland_women', r'(.+)')
AGE_W, AGE_M = num('poland_age', r'(\d+) lat dla kobiet'), num('poland_age', r'(\d+) lat dla mę')
# country, what the law says of a man, of a woman, keys of the passages
FIVE = [('Russia', 'Can get life in prison', "Can't get life in prison", 'russia_code'),
       ('Poland', 'Can retire at 65', 'Can retire at 60', 'poland_age'),
       ('Japan', "Widowed at 54: no survivor's pension", 'Widowed at 30: a pension for life', 'japan_husband, japan_wife'),
       ('Switzerland', "Doesn't serve: pays a 3% tax", "Doesn't serve: pays nothing", 'swiss_levy, swiss_women, swiss_tax'),
       ('Germany', "Can't vote for the equality officer", 'Votes, and can be elected', 'germany_vote')]
def tables():
    t1 = [['country', 'a_man', 'a_woman', 'passages']] + [list(r) for r in FIVE]
    t2 = [['number', 'value', 'passage'],
          ['Ages at which men could be called up under the treaty of 1930', '18 to 45', 'treaty_who'], ['Most days a year', '60', 'treaty_days'], ['Most of the able-bodied men of a place at one time', '25 percent', 'treaty_share'],
          ['Years from the treaty to the protocol', str(2014 - 1930), 'treaty_who, protocol'],
          ['Votes that there was no discrimination by sex, and against', '10 to 7', 'russia_court_vote'],
          ['Swiss tax, share of yearly net income', '3 percent, at least 400 francs', 'swiss_tax'], ['Years of the Swiss tax', '11', 'swiss_years'],
          ['Swiss votes against a duty to serve for every citizen', f'{NO:,.0f}', 'swiss_vote'], ['Swiss votes for it', f'{YES:,.0f}', 'swiss_vote'], ['Share against', f'{100 * NO / (NO + YES):.2f} percent', 'swiss_vote'],
          ['Age at which a Japanese widower has a claim', '55, paid from 60', 'japan_husband, japan_sixty'], ['Age from which a Japanese widow keeps it for life', '30', 'japan_wife'],
          ['Pension age in Poland, men and women', f'{AGE_M:.0f} and {AGE_W:.0f}', 'poland_age'], ['Life expectancy at birth in Poland in 2024, men and women', f'{MEN} and {WOMEN}', 'poland_men, poland_women'],
          ['Years that Polish men live less', f'{WOMEN - MEN:.1f}', 'poland_men, poland_women'], ['Years that Polish men wait longer', f'{AGE_M - AGE_W:.0f}', 'poland_age']]
    t3 = [['country', 'what_it_promises', 'where']] + [[c, P[k]['translation'] or W(k), P[k]['place']] for c, k in (('Switzerland', 'swiss_equal'), ('Poland', 'poland_equal'), ('Germany', 'germany_equal'), ('Japan', 'japan_equal'), ('Russia', 'russia_equal'))]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('1_five_countries.tsv', t1), ('2_every_number.tsv', t2), ('3_what_they_promise.tsv', t3))}
def check(files):
    bad = []
    def ok(what, v): print('OK ' if v else 'BAD', what); v or bad.append(what)
    page = read('README.md')
    for n, x in tables().items():
        ok('table ' + n, read('tables/' + n) == x)
        for r in x.splitlines()[1:]: c = r.split('\t'); ok('on the page: ' + c[0], f'| {c[0]} | {c[1]} |' in page)
    for k, w in (('treaty_who', 'not less than 18 and not more than 45'), ('treaty_days', 'sixty'), ('treaty_share', '25 per cent'), ('russia_court_vote', 'ten votes to seven'), ('swiss_tax', '3%'), ('swiss_tax', 'CHF 400'), ('swiss_years', '11 years'), ('japan_husband', '五十五歳以上'), ('japan_sixty', '六十歳'), ('japan_wife', '三十歳未満')): ok(f'{k} has "{w}"', w in W(k))
    ok('the vote', (NO, YES) == (2014886, 379638)); ok('Poland', (MEN, WOMEN, AGE_M, AGE_W) == (74.8, 82.2, 65, 60) and 7 <= WOMEN - MEN < 8)
    flat = lambda s: re.sub(r'\s+', '', re.sub(r'-\n\s*', '', s))
    for a in files:
        k, f = a.split('=', 1)
        with open(f, encoding='utf-8', errors='replace') as g: t = g.read()
        ok(f'{k} stands word for word in the saved text', flat(W(k)) in flat(t) or flat(W(k)) in re.sub(r'\s+', '', t))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(sys.argv[sys.argv.index('--check') + 1:]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
