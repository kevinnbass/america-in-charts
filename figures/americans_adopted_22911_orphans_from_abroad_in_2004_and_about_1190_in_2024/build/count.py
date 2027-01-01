#!/usr/bin/env python3
"""Orphans from abroad adopted by Americans: makes the tables from the printed rows in sources/yearbook_rows.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = list(range(1996, 2025)); FOUR = ['China', 'Russia', 'Guatemala', 'Ethiopia']
DOORS = [('Guatemala', 'December 31, 2007', 'a new adoption law took effect; adoption abroad under it was suspended in September 2008'),
         ('Russia', 'December 28, 2012', 'the president signed a law that banned adoption by Americans, in force on January 1, 2013'),
         ('Ethiopia', 'January 9, 2018', 'the parliament took adoption by foreigners out of the family code, in force on February 14, 2018'),
         ('China', 'August 28, 2024', 'the government ended adoption abroad, except by blood relatives')]
def read():
    D = {}
    with open(f'{ROOT}/sources/yearbook_rows.tsv', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            m = re.match(r"(?:Total|All countries|China, People.s Rep\w*\.?|Korea, South|[A-Z][a-z]+) ([\d,]+) ", r['printed_line']); assert m, r
            key = (int(r['fiscal_year']), r['name']); assert key not in D, key; D[key] = int(m[1].replace(',', ''))
    return D
D = read()
def total(y): return D[(y, 'Total')]
def best(c): return max((D[(y, c)], y) for y in YEARS if (y, c) in D)
def four(y): return sum(D[(y, c)] for c in FOUR)
def tables():
    show = lambda y, c: D.get((y, c), 'no line of its own')
    T = {'1_orphans_adopted_by_americans_1996_2024.tsv': [['fiscal_year', 'all_countries'] + [c.lower() for c in FOUR] + ['south_korea']] + [[y, total(y)] + [show(y, c) for c in FOUR + ['Korea']] for y in YEARS],
         '2_the_four_doors.tsv': [['country', 'day', 'what_happened', 'most_children_in_a_year', 'that_year', 'children_2004', 'children_2024']] + [[c, d, w, *best(c), D[(2004, c)], show(2024, c)] for c, d, w in DOORS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    n = lambda y, c: f'{D[(y, c)]:,}' if (y, c) in D else 'no line'
    return [f'| {y} | {total(y):,} | ' + ' | '.join(n(y, c) for c in FOUR + ['Korea']) + ' |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the rows of the years on the page', [l for l in page.splitlines() if re.match(r'\| (199|20)\d+ \|', l)] == page_rows())
    ok('every year has a total', [total(y) for y in YEARS], [11316, 12596, 14867, 16037, 18120, 19087, 21100, 21320, 22911, 22710, 20705, 19471, 17229, 12782, 11100, 9504, 8619, 6574, 5994, 5462, 5378, 4701, 4033, 3036, 1648, 1788, 1545, 1250, 1190])
    ok('the year with the most', max(YEARS, key=total), 2004)
    ok('2024 against 2004, percent', round(100 * total(2024) / total(2004), 1), 5.2)
    ok('the four countries in 2004', [four(2004), round(100 * four(2004) / total(2004))], [16440, 72])
    ok('best years', {c: best(c) for c in FOUR}, {'China': (7939, 2005), 'Russia': (5878, 2004), 'Guatemala': (4721, 2007), 'Ethiopia': (2548, 2010)})
    ok('China in 2024', D[(2024, 'China')], 30); ok('Russia, Guatemala and Ethiopia have no line in 2024', all((2024, c) not in D for c in FOUR[1:]))
    ok('before the law: Russia 2012, China 2023', [D[(2012, 'Russia')], D[(2023, 'China')]], [759, 20])
    with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: words = f.read()
    ok('numbers in the passages', all(w in words for w in ('559', '187', '164', 'forty-five', 'twenty-seven', 'Roughly three-hundred', '1 to 136', '73.49 64.65 9.00', 'n = 95', '22,884')))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
