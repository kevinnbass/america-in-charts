#!/usr/bin/env python3
"""Michigan jobless pay on claims listed as under 16: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the numbers in words and README.md; exit 1 on any difference
  python3 build/count.py --check audit=FILE answer=FILE   also looks up each passage in a text that you saved yourself (pdftotext FILE.pdf)
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
K = ('claims', 'claimants', 'payments_dollars')
AGE = {r['age_range']: tuple(int(r[k]) for k in K) for r in tsv('sources/audit_page_16_ages.tsv')}
OTHER = {r['group']: r for r in tsv('sources/audit_pages_14_15_other_groups.tsv')}
PAS = {r['number']: r for r in tsv('sources/passages.tsv')}
SRC = {r['key']: r for r in tsv('sources.tsv')}
YOUNG, OLD = ('Under 14', '14 to 15'), ('80 to 84', '85 to 99', '100 and over')
def add(names): return tuple(sum(AGE[n][i] for n in names) for i in range(3))
def words(n): return PAS[str(n)]['exact_words']
def dollars(g): return int(OTHER[g]['dollars'])
def groups():
    a = [('Listed as under 16', add(YOUNG)[1], add(YOUNG)[2], '16'), ('Listed as 80 or older', add(OLD)[1], add(OLD)[2], '16')]
    return sorted(a + [(g, int(r['claimants']), int(r['dollars']), r['page']) for g, r in OTHER.items()], key=lambda r: -r[2])
def tables():
    row = lambda n, t: [n, *t, round(t[2] / t[1])]
    t = {'1_by_listed_age.tsv': [['listed_age', *K, 'average_dollars_per_claimant']] + [row(n, AGE[n]) for n in YOUNG] + [row('Under 16 (our sum)', add(YOUNG))] + [row(n, AGE[n]) for n in OLD] + [row('80 and older (our sum)', add(OLD))],
         '2_flagged_by_group.tsv': [['group', 'claimants', 'flagged_dollars', 'audit_page']] + [list(r) for r in groups()],
         '3_who_said_what.tsv': [['date', 'who', 'exact_words', 'page', 'address']] + [[r['date'], r['who'], r['exact_words'], r['page'], SRC[r['source_key']]['address']] for r in PAS.values()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    y, o = add(YOUNG), add(OLD)
    ok('under 16: claims, claimants, dollars', y, (5932, 5913, 90924104)); ok('80 and older', o, (7161, 5357, 86795124))
    ok('claims and claimants add up to the printed total', tuple(y[i] + o[i] for i in (0, 1)), AGE['Total as printed'][:2])
    ok('the rows add up to one dollar more than the printed total', y[2] + o[2] - AGE['Total as printed'][2], 1)
    ok('average per claimant under 16', round(y[2] / y[1]), 15377)
    three = sum(dollars(g) for g in ('Incarcerated', 'Deceased', 'Long-term care facility residents'))
    ok('prisoners, dead and long-term care residents together', three, 61900000); ok('under 16 is more than those three together', y[2] > three)
    ok('all groups in millions, as on the audit\'s summary page', f'{sum(r[2] for r in groups()) / 1e6:.1f}', '245.1')
    ok('under 16 is the largest group', groups()[0][0], 'Listed as under 16'); ok('claimants outside PUA', '13 claimants under 16' in words(5))
    page = read('README.md')
    for v in [f'{n:,}' for r in groups() for n in r[1:3]] + [f'{n:,}' for a in list(YOUNG + OLD) for n in AGE[a]] + ['15,377', '61.9', '245.1', '$90.9 million']: ok('README has ' + v, v in page)
    for r in PAS.values(): ok(f'README has passage {r["number"]}', r['exact_words'] in page)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for r in PAS.values():
            if r['source_key'] == k: ok(f'{k}: passage {r["number"]} is in the saved text', plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
