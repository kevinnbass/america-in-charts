#!/usr/bin/env python3
"""Passports and tax debt: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --check law=FILE irs=FILE ...   also looks up each passage in a text that you saved yourself (keys: sources.tsv)"""
import csv, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LINE = {int(r['year']): int(r['threshold_dollars']) for r in tsv('irs_thresholds')}
FIG = [(r['reason_as_printed'], int(r['taxpayers']), r['group_here']) for r in tsv('inspector_general_figure_1')]
PAS = tsv('passages'); OFF = sum(n for _, n, _ in FIG)
def words(key, about): return next(p['exact_words'] for p in PAS if p['key'] == key and p['about'] == about)
def groups():
    g = {}
    for _, n, k in FIG: g[k] = g.get(k, 0) + n
    return sorted(g.items(), key=lambda x: (x[0] == 'All other reasons', -x[1]))
def listed(): return int(re.match(r'[\d,]+', words('tigta', 'count')).group().replace(',', ''))
def owed(): return float(re.search(r'\$([\d.]+) billion', words('tigta', 'count')).group(1))
def pct(n): return f'{100 * n / OFF:.1f}'
def tables():
    T = {'1_line_by_year.tsv': [['year', 'debt_must_be_more_than_dollars']] + [[y, v] for y, v in LINE.items()],
         '2_how_taxpayers_got_off_the_list_by_may_17_2019.tsv': [['reason', 'taxpayers', 'percent']] + [[k, n, pct(n)] for k, n in groups()] + [['All', OFF, '100.0']],
         '3_the_words_of_the_papers.tsv': [['about', 'exact_words', 'paper', 'place']] + [[p['about'], p['exact_words'], p['key'], p['place']] for p in PAS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | ${v:,} |' for y, v in LINE.items()] + [f'| {k} | {n:,} | {pct(n)}% |' for k, n in groups()] + [f'| All | {OFF:,} | 100.0% |']
def flat(s): return re.sub(r'\W+', '', s.lower())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    rows = page_rows(); ok('rows of the two tables on the page', [l for l in page.splitlines() if l in rows] == rows); ok('table rows with a number on the page', len(re.findall(r'(?m)^\| .*\d.* \|$', page)), len(rows))
    ok('the line for 2027', LINE[2027], 68000); ok('all who got off', OFF, 99867); ok('on the list, May 17, 2019', listed(), 264306)
    ok('paid in full', dict(groups())['Paid in full'], 6815); ok('percent', round(100 * 6815 / OFF), 7)
    ok('average debt, dollars, to the nearest thousand', round(owed() * 1e9 / listed(), -3), 187000.0)
    for w in ('264,306', '388,701', '$49.4 billion', '6,815', '99,867', '$187,000'): ok('on the page: ' + w, w in page)
    for p in PAS:
        if p['key'] in files:
            with open(files[p['key']], encoding='utf-8') as f: ok(f'{p["key"]}: {p["about"]}', flat(p['exact_words']) in flat(f.read()))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check(dict(x.split('=', 1) for x in a if '=' in x)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
