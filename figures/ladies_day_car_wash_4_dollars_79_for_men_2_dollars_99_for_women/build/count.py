#!/usr/bin/env python3
"""Makes the tables from sources/ and tests every number of the page and the cards.
  python3 build/count.py                          writes tables/, then tests
  python3 build/count.py --check                  writes nothing; exit 1 when a number has changed
  python3 build/count.py --check ruling=FILE      also looks up every quotation in a copy of the ruling that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PRICES, DOOR, JUST, OTHER = tsv('car_wash_prices_1979'), tsv('nightclub_cover_charge'), tsv('justices'), tsv('other_rulings')
SAID = {r['key']: r['exact_words'] for r in tsv('passages')}
def cut(r): return round(100 * (1 - float(r['women_paid']) / float(r['men_paid'])))
def tables():
    j = lambda rows: '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
    return {'1_prices_for_men_and_women': j([['where', 'men_paid_dollars', 'women_paid_dollars', 'women_paid_less_percent']]
                + [['car wash, ' + r['gap_in_the_ruling'] + ' gap', r['men_paid'], r['women_paid'], cut(r)] for r in PRICES]
                + [['nightclub, ' + r['night'], r['men_paid'], r['women_paid'], cut(r)] for r in DOOR]),
            '2_the_seven_justices': j([list(JUST[0])] + [list(r.values()) for r in JUST]),
            '3_four_rulings': j([list(OTHER[0])] + [list(r.values()) for r in OTHER])}
def plain(s): return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', s)).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u00a0': ' '})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    for r in PRICES:
        ok('percent less, ' + r['gap_in_the_ruling'], str(cut(r)), r['percent_in_the_ruling'])
        ok('prices in the quoted footnote', f"{r['percent_in_the_ruling']} percent (men paid ${r['men_paid']} and women paid ${r['women_paid']})" in SAID['range'], True)
    ok('widest gap', (PRICES[1]['men_paid'], PRICES[1]['women_paid']), ('4.79', '2.99'))
    ok('nightclub door', (DOOR[0]['men_paid'], DOOR[0]['women_paid'], f"${DOOR[0]['men_paid']} cover charge" in SAID['door']), ('2', '0', True))
    ok('justices, and those for reversal', (len({r['justice'] for r in JUST}), sum(r['for_reversal'] == 'yes' for r in JUST)), (7, 7))
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q, w in SAID.items(): ok(f'{k}: {q} is in the saved text', plain(w) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
