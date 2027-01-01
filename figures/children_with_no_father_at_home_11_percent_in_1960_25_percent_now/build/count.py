#!/usr/bin/env python3
"""Children with no father at home: makes the tables from the saved Census rows and tests every number that is used.
  python3 build/count.py                  writes tables/*.tsv, then tests
  python3 build/count.py --check          writes nothing; fails (exit 1) when a number or a table has changed
  python3 build/count.py --papers FOLDER  reads the original files again and compares: ch1.xls, ch5.xls and c3_2023.xls (needs xlrd)
                                          and asec2026_pubuse.dat.gz, the 2026 survey file (addresses in sources.tsv)
The first two need only Python 3. No father at home = lives with the mother only, or with neither parent."""
import collections, gzip, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8')]
GONE = ('mother_only', 'no_parent')
def ch1():
    """one row a year: the upper one where the Census Bureau prints a year twice (the revised or newer count)"""
    o = {}
    for r in rd(f'{S}/ch1_rows.tsv')[1:]: o.setdefault(int(r[0][:4]), [r[0]] + [int(x) for x in r[1:]])
    return dict(sorted(o.items()))
def share(r): return 100 * (r[4] + r[6] + r[7]) / r[1]
def kids():
    d = collections.Counter(); n = collections.Counter()
    for a, s, k, c, w in rd(f'{S}/boys_girls_2026.tsv')[1:]: d[int(a), s, k] += int(w); n[s] += int(c)
    return d, n
def part(d, sexes, lo=0, hi=17, ks=GONE):
    t = sum(v for (a, s, k), v in d.items() if s in sexes and lo <= a <= hi); g = sum(v for (a, s, k), v in d.items() if s in sexes and lo <= a <= hi and k in ks)
    return g / 1e5, t / 1e5, 100 * g / t
def c3(): return {r[0]: [int(x) for x in r[1:]] for r in rd(f'{S}/c3_2023_rows.tsv')[1:]}
def widows(): return {r[0]: (int(r[1]), int(r[2])) for r in rd(f'{S}/widowed_mothers.tsv')[1:]}
def tables():
    t = {'1_children_with_no_father_at_home_1960_2026.tsv': [['year', 'row_in_the_census_table', 'children_thousands', 'mother_only_thousands', 'neither_parent_thousands', 'no_father_at_home_thousands', 'no_father_at_home_percent']]
         + [[y, r[0], r[1], r[4], r[6] + r[7], r[4] + r[6] + r[7], f'{share(r):.1f}'] for y, r in ch1().items()]}
    d, _ = kids(); rows = [['group', 'age', 'children_thousands', 'mother_only_thousands', 'neither_parent_thousands', 'no_father_at_home_thousands', 'no_father_at_home_percent']]
    for n, s in (('boys', ('boy',)), ('girls', ('girl',)), ('all', ('boy', 'girl'))):
        for lo, hi in ((0, 17), (0, 5), (6, 11), (12, 17)):
            g, a, p = part(d, s, lo, hi); rows.append([n, f'{lo} to {hi}', round(a), round(part(d, s, lo, hi, ('mother_only',))[0]), round(part(d, s, lo, hi, ('no_parent',))[0]), round(g), f'{p:.1f}'])
    t['2_boys_and_girls_by_age_2026.tsv'] = rows
    t['3_boys_and_girls_2023_as_printed.tsv'] = [['group', 'children_thousands', 'mother_only_thousands', 'neither_parent_thousands', 'no_father_at_home_percent']] + [[g, r[0], r[3], r[5], f'{100 * (r[3] + r[5]) / r[0]:.1f}'] for g, r in c3().items()]
    t['4_children_with_mother_only_and_widowed_mothers.tsv'] = [['year', 'mother_only_thousands', 'of_these_mother_widowed_thousands', 'percent']] + [[y, a, b, f'{100 * b / a:.1f}'] for y, (a, b) in widows().items()]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
bad = 0
def ok(what, got, want):
    global bad; g = got == want; bad += not g; print('OK ' if g else 'BAD', what, got, '' if g else f'expected {want}')
def test():
    c = ch1(); s = {y: share(r) for y, r in c.items()}; d, n = kids()
    ok('no father at home, percent 1960, 1996, 2026', [round(s[y]) for y in (1960, 1996, 2026)], [11, 28, 25])
    ok('one in 1960, one in 2026', [round(100 / s[y]) for y in (1960, 2026)], [9, 4])
    ok('children in a class of 30, 1960 and 2026', [round(.3 * s[y]) for y in (1960, 2026)], [3, 7])
    ok('the highest year is 1996', max(s, key=s.get), 1996); ok('lowest since 1996 is over 24 percent', min(v for y, v in s.items() if y >= 1996) > 24, True)
    ok('every year since 1968 is above 1960', min(v for y, v in s.items() if y > 1960) > s[1960], True)
    ok('the parts of each year add up to the total within 2 thousand', max(abs(r[2] + r[4] + r[5] + r[6] + r[7] - r[1]) for r in c.values()) <= 2, True)
    g, a, p = part(d, ('boy',)); ok('boys 2026: thousands with no father at home, percent', (round(g), round(p)), (8950, 24)); ok('nearly 9 million boys', 8900 <= g < 9000, True)
    ok('girls 2026, percent', round(part(d, ('girl',))[2]), 25); ok('boys 12 to 17, percent', round(part(d, ('boy',), 12, 17)[2]), 27)
    # second way: the survey file against the printed table CH-1 of 2026, which rounds to four digits
    r = c[2026]
    for k, w in ((('mother_only',), r[4]), (('father_only',), r[5]), (('no_parent',), r[6] + r[7]), (('mother_and_father', 'two_mothers', 'two_fathers'), r[2])): ok(f'survey file against CH-1, {k[0]}', abs(part(d, ('boy', 'girl'), ks=k)[0] - w) <= 6, True)
    # third way: the printed table of 2023 by sex, and its total against CH-1 of 2023
    x = c3(); ok('2023 as printed: boys thousands, percent', (x['boys'][3] + x['boys'][5], round(100 * (x['boys'][3] + x['boys'][5]) / x['boys'][0])), (9003, 24)); ok('2023: the two tables agree', abs(x['all'][3] - c[2023][4]) <= 2 and abs(x['all'][5] - c[2023][6] - c[2023][7]) <= 2, True)
    w = widows(); ok('mother widowed, percent of children with mother only, 1960 and 2023', [round(100 * b / a) for a, b in w.values()], [26, 4]); ok('the totals agree with CH-1 and C3', (w['1960'][0], w['2023'][0]), (c[1960][4], x['all'][3]))
def papers(f):
    import xlrd
    sh = xlrd.open_workbook(f'{f}/ch1.xls').sheet_by_index(0); o = []
    for i in range(sh.nrows):
        v = sh.row_values(i); y = str(v[0]).replace('.0', '').strip()
        if y[:4].isdigit() and isinstance(v[1], float): o.append([y] + [str(int(v[j])) for j in (1, 2, 4, 5, 6, 8, 9)])
    sh = xlrd.open_workbook(f'{f}/c3_2023.xls').sheet_by_index(0); q = []
    for i, g in ((7, 'all'), (8, 'boys'), (9, 'girls')):
        v = [int(x) for x in sh.row_values(i)[1:]]; q.append([g] + [str(x) for x in (v[0], v[1], v[2], sum(v[3:8]), sum(v[8:13]), v[13])])
    v = sh.row_values(7); m23 = ['2023', str(int(sum(v[4:9]))), str(int(v[5]))]; s5 = xlrd.open_workbook(f'{f}/ch5.xls').sheet_by_index(0)
    m60 = next(['1960', str(int(r[3])), str(int(r[6]))] for r in map(s5.row_values, range(s5.nrows)) if str(r[0]).startswith('1960'))
    n = lambda l, p, w: int(l[p - 1:p - 1 + w]); sex = {}; k = []; A = collections.defaultdict(lambda: [0, 0])
    with gzip.open(f'{f}/asec2026_pubuse.dat.gz', 'rt', encoding='latin1') as h:   # record layout: persfmt.txt beside the file
        for l in h:
            if l[0] != '3': continue
            p = n(l, 36, 5); sex[p, n(l, 2, 2)] = n(l, 92, 1)
            if n(l, 79, 2) < 18 and n(l, 84, 1) not in (1, 2) and n(l, 85, 1) != 2: k.append((p, n(l, 79, 2), n(l, 92, 1), n(l, 51, 2), n(l, 53, 2), n(l, 71, 8)))
    nm = {(): 'no_parent', (1,): 'father_only', (2,): 'mother_only', (1, 1): 'two_fathers', (2, 2): 'two_mothers', (1, 2): 'mother_and_father'}
    for p, a, s, x, y, w in k: z = A[a, s, nm[tuple(sorted(sex[p, j] for j in (x, y) if j > 0))]]; z[0] += 1; z[1] += w
    m = [[str(a), 'boy' if s == 1 else 'girl', j, str(c), str(w)] for (a, s, j), (c, w) in sorted(A.items())]
    return {'ch1_rows.tsv': [['year', 'children', 'two_parents', 'one_parent', 'mother_only', 'father_only', 'other_relatives', 'nonrelatives']] + o,
            'c3_2023_rows.tsv': [['group', 'children', 'two_married_parents', 'two_unmarried_parents', 'mother_only', 'father_only', 'neither_parent']] + q,
            'widowed_mothers.tsv': [['year', 'mother_only', 'mother_widowed'], m60, m23],
            'boys_girls_2026.tsv': [['age', 'sex', 'parents_at_home', 'children_in_survey', 'weighted_hundredths']] + m}
def main():
    if '--papers' in sys.argv:
        for n, r in papers(sys.argv[sys.argv.index('--papers') + 1]).items():
            if '--write' in sys.argv: open(f'{S}/{n}', 'w', encoding='utf-8').write('\n'.join('\t'.join(x) for x in r) + '\n')
            ok(f'original file against sources/{n}', rd(f'{S}/{n}') == r, True)
    for n, x in tables().items():
        if '--check' in sys.argv or '--papers' in sys.argv and '--write' not in sys.argv: ok(f'table {n}', open(f'{T}/{n}', encoding='utf-8').read() == x, True)
        else: open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
if __name__ == '__main__': main()
