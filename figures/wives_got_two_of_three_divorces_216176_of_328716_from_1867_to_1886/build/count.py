#!/usr/bin/env python3
"""Who was granted the divorce: makes tables/ from sources/ and tests every number of the cards and the page.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when a digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PARTY, YEARS, CAUSES, FILED, QUO = tsv('divorces_by_party'), tsv('each_year_1887_to_1906'), tsv('causes_1887_to_1906'), tsv('who_filed_1975_to_1987'), tsv('quotations')
n = lambda r, k: int(r[k])
def row(y): return next(r for r in PARTY if r['years'] == y)
def cause(c): return next(r for r in CAUSES if r['cause'] == c)
def share(r, k='wife'): return 100 * n(r, k) / n(r, 'all')
def tables():
    h = ['years', 'divorces', 'granted to the husband', 'granted to the wife', 'husband, percent', 'wife, percent']
    f = lambda key, rows: [[r[key], r['all'], r['husband'], r['wife'], f"{share(r, 'husband'):.1f}", f'{share(r):.1f}'] for r in rows]
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in {
        '1_divorces_by_who_got_them_1867_to_1924': [h] + f('years', PARTY),
        '2_each_year_1887_to_1906': [['year'] + h[1:]] + f('year', YEARS[::-1]),
        '3_by_cause_1887_to_1906': [['cause'] + h[1:]] + f('cause', CAUSES),
        '4_who_filed_1975_to_1987_percent': [['year', 'husband', 'wife', 'both together']] + [[r['year'], r['husband'], r['wife'], r['both']] for r in FILED[::-1]]}.items()}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}')
        if got != want: bad.append(what)
    for k, t in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok('table ' + k, f.read() == t, True)
    for name, rows in (('periods', PARTY), ('years', YEARS), ('causes', CAUSES)): ok(f'husband and wife make the total in all {name}', all(n(r, 'husband') + n(r, 'wife') == n(r, 'all') for r in rows), True)
    tot = lambda rows: [sum(n(r, k) for r in rows) for k in ('all', 'husband', 'wife')]
    ok('four five-year periods make 1867 to 1886', tot(PARTY[:4]), [328716, 112540, 216176]); ok('and so does its own row', tot([row('1867 to 1886')]), [328716, 112540, 216176])
    ok('20 single years make 1887 to 1906', tot(YEARS), [945625, 316149, 629476]); ok('seven causes make 1887 to 1906', tot(CAUSES), [945625, 316149, 629476]); ok('and so does its own row', tot([row('1887 to 1906')]), [945625, 316149, 629476])
    ok('1906 in both tables', tot([row('1906')]), tot(YEARS[:1])); ok('1924', tot([row('1924')]), [168312, 52984, 115328])
    ok('shares of the wife', [f'{share(row(y)):.1f}' for y in ('1867 to 1871', '1867 to 1886', '1887 to 1906', '1916', '1924')], ['64.3', '65.8', '66.6', '68.9', '68.5'])
    ok('lowest and highest single year', [(r['year'], f'{share(r):.1f}') for r in (min(YEARS, key=share), max(YEARS, key=share))], [('1891', '64.9'), ('1906', '67.5')])
    ok('neglect to provide', [n(cause('Neglect to provide'), k) for k in ('husband', 'wife')], [6, 34664]); ok('wives for one husband, cruelty', round(n(cause('Cruelty'), 'wife') / n(cause('Cruelty'), 'husband')), 5)
    ok('1987', [FILED[0][k] for k in ('year', 'husband', 'wife', 'both')], ['1987', '32.7', '60.7', '6.5']); ok('1975 is the highest year', max(FILED, key=lambda r: float(r['wife']))['year'], '1975')
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in PARTY: s = f"| {r['years']} | {n(r, 'all'):,} | {n(r, 'husband'):,} ({share(r, 'husband'):.1f}%) | {n(r, 'wife'):,} ({share(r):.1f}%) |"; ok('page: ' + s, s in page, True)
    for r in CAUSES: s = f"| {r['cause']} | {n(r, 'husband'):,} | {n(r, 'wife'):,} |"; ok('page: ' + s, s in page, True)
    for s in (q['exact_words'] for q in QUO if q['order'] != '6'): ok('page has the words: ' + s[:50], s in page, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for k, t in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
