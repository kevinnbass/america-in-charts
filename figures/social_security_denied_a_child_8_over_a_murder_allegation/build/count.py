#!/usr/bin/env python3
"""The denied claim of one child, and 100 denied claims drawn at random: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --check audit=FILE law=FILE ...   also looks up each passage in a text that you saved yourself"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = tsv('passages'); EST = tsv('estimates_as_printed')
def words(key, i=0): return [p for p in PAS if p['key'] == key][i]['exact_words']
def find(key, pattern, i=0): return re.search(pattern, words(key, i)).groups()
def n(s): return int(s.replace(',', ''))
def child():
    age, filed = find('case', r'for an (\d+)-year-old child .* in (\w+ \d{4})\.'); six = find('case', r'was age (\d+) when the mother died')[0]; line = find('case', r'younger than age (\d+)')[0]
    money, a, b, adult = find('case', r'approximately \$([\d,]+) from (\w+ \d{4}) through (\w+ \d{4})\u2014.*age (\d+)', 1); return dict(age=n(age), filed=filed, six=n(six), line=n(line), money=n(money), start=a, end=b, adult=n(adult))
def sample():
    r, w, u = n(find('right', r'denied (\d+) ')[0]), n(find('wrong_12', r'denied (\d+) ')[0]), n(find('unsettled', r'denied (\d+) ')[0]); assert r + w + u == 100; return r, w, u
def groups(): return n(find('group_1', r': ([\d,]+) claims')[0]), n(find('group_2', r': ([\d,]+) claims')[0])
def estimates():
    a, b = groups(); return round(a * n(find('later_72', r'For (\d+) of 100')[0]) / 100), round(b * sample()[1] / 100)
def tables():
    c, (r, w, u), (a, b), (x, y) = child(), sample(), groups(), estimates(); tot = n(find('scope', r'([\d,]+) initial')[0]); wl = n(find('wrong', r'\$([\d,]+)')[0])
    T = {'1_the_child.tsv': [['what', 'value', 'page_of_the_report'], ['age when the claim was filed', c['age'], 'p. 4'], ['month of filing', c['filed'], 'p. 4'], ['age when the mother died', c['six'], 'p. 4'], ['age below which staff should assume no involvement, absent evidence to the contrary', c['line'], 'p. 4'], ['projected underpayment in dollars, about', c['money'], 'p. 4'], ['projected from', c['start'], 'p. 4'], ['projected through, the month before age 18', c['end'], 'p. 4']],
         '2_hundred_denied_claims.tsv': [['result', 'claims', 'page_of_the_report'], ['denied correctly', r, 'p. 3'], ['denied wrongly', w, 'p. 3'], ['of these, underpaid', 6, 'p. 4'], ['of these, not underpaid', 6, 'p. 4'], ['could not be determined', u, 'p. 3']],
         '3_estimates.tsv': [['group', 'claims', 'sample', 'wrong_in_the_sample', 'estimated_wrong', 'lower_limit_90_percent', 'upper_limit_90_percent'], ['denied first, approved by July 2023', a, 100, 72, x, EST[0]['lower_limit_90_percent'], EST[0]['upper_limit_90_percent']], ['not approved as of July 2023', b, 100, w, y, EST[1]['lower_limit_90_percent'], EST[1]['upper_limit_90_percent']], ['both', tot, 200, 72 + w, x + y, 'not printed', 'not printed']]}
    assert a + b == tot and wl == 120966; return {k: '\n'.join('\t'.join(map(str, q)) for q in v) + '\n' for k, v in T.items()}
def page_rows():
    c, (r, w, u), (a, b), (x, y) = child(), sample(), groups(), estimates()
    return [f'| Age when the claim was filed, {c["filed"]} | {c["age"]} |', f'| Age when the mother died | {c["six"]} |', f'| Staff should assume no involvement, absent evidence to the contrary | under {c["line"]} |', f'| Projected underpayment, {c["start"]} through {c["end"]} | about ${c["money"]:,} |',
            f'| Denied correctly | {r} |', f'| Denied wrongly | {w} |', f"| Couldn't be determined | {u} |",
            f'| Denied first, approved by July 2023 | {a:,} | 72 of 100 | {x:,} | 13,717 to 17,074 |', f'| Not approved as of July 2023 | {b:,} | {w} of 100 | {y:,} | 7,488 to 10,613 |', f'| Both | {a + b:,} | | {x + y:,} | |']
def plain(s): return re.sub(r'\s+([.,;)])', r'\1', ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split()))
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got is True else got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    for l in page_rows(): ok('row on the page: ' + l, l in page)
    ok('the child', list(child().values()), [8, 'August 2021', 6, 11, 94000, 'August 2021', 'July 2031', 18]); ok('the 100 claims', sample(), (50, 12, 38)); ok('the two groups', groups(), (21533, 75424))
    ok('estimates as printed', list(estimates()), [int(EST[0]['point_estimate']), int(EST[1]['point_estimate'])]); ok('estimate for both groups', f'{sum(estimates()):,}' in words('result'))
    ok('within the printed limits', all(int(e['lower_limit_90_percent']) < int(e['point_estimate']) < int(e['upper_limit_90_percent']) for e in EST))
    ok("this child's part of the six underpayments, percent", round(100 * child()['money'] / 120966), 78)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k and 'picture' not in q['place']: ok(f'{k}: {q["key"]} is in the saved text', plain(q['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check([a.split('=', 1) for a in sys.argv[1:] if '=' in a]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
