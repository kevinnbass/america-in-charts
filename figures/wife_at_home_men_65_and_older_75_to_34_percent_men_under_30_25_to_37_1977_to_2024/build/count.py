#!/usr/bin/env python3
"""Who agrees that the man should work and the woman take care of the home: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import csv, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/gss_answers_1977_2024.tsv', encoding='utf-8') as f:
    ROWS = [(int(r['year']), r['sex'], int(r['age']), int(r['answer']), float(r['weight']), r['stratum'], r['cluster']) for r in csv.DictReader(f, delimiter='\t')]
GROUPS = {'men under 30': ('man', 18, 29), 'men 65 and older': ('man', 65, 120), 'women under 30': ('woman', 18, 29), 'women 65 and older': ('woman', 65, 120), 'men 30 to 44': ('man', 30, 44), 'men 45 to 64': ('man', 45, 64)}
MAIN = list(GROUPS)[:4]
PAIRS = [(1977,), (1985, 1986), (1988, 1989), (1990, 1991, 1993), (1994, 1996), (1998, 2000), (2002, 2004), (2006, 2008), (2010, 2012), (2014, 2016), (2018, 2021), (2022, 2024)]
YEARS = sorted({r[0] for r in ROWS})
def name(ys): return ', '.join(map(str, ys[:-1])) + (' and ' if len(ys) > 1 else '') + str(ys[-1])
def share(ys, g, born=None):
    """percent who agree or strongly agree (weighted), its standard error from strata and clusters, people who answered"""
    s, lo, hi = GROUPS[g] if g else ('man', 18, 120)
    x = [r for r in ROWS if r[0] in ys and r[1] == s and lo <= r[2] <= hi and (not born or born[0] <= r[0] - r[2] <= born[1])]
    W = sum(r[4] for r in x); p = sum(r[4] for r in x if r[3] <= 2) / W; z = defaultdict(lambda: defaultdict(float))
    for r in x: z[r[0], r[5]][r[6]] += r[4] * ((r[3] <= 2) - p) / W
    v = 0
    for c in z.values():
        t = list(c.values()); m = sum(t) / len(t)
        if len(t) > 1: v += len(t) / (len(t) - 1) * sum((a - m) ** 2 for a in t)
    return 100 * p, 100 * v ** .5, len(x)
def cell(ys, g): p, e, n = share(ys, g); return f'{p:.1f}', f'{e:.1f}', str(n)
def tables():
    def wide(keys): return [['surveys'] + [f'{g}, {w}' for g in MAIN for w in ('percent', 'standard error', 'answered')]] + [[name(k)] + [c for g in MAIN for c in cell(k, g)] for k in keys]
    T = {'1_surveys_put_together.tsv': wide(PAIRS), '2_every_survey.tsv': wide([(y,) for y in YEARS]),
         '3_men_by_age.tsv': [['men', '1994 and 1996', 'answered', '2022 and 2024', 'answered']] + [[g] + [c for ys in ((1994, 1996), (2022, 2024)) for c in cell(ys, g)[::2]] for g in ('men under 30', 'men 30 to 44', 'men 45 to 64', 'men 65 and older')],
         '4_men_born_1947_to_1959.tsv': [['surveys', 'percent', 'standard error', 'answered']] + [[name(ys)] + [f'{a:.1f}' if i < 2 else str(a) for i, a in enumerate(share(ys, None, (1947, 1959)))] for ys in PAIRS]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f"| {name(k)} | " + ' | '.join(f'{cell(k, g)[0]} ({cell(k, g)[2]})' for g in MAIN) + ' |' for k in PAIRS]
    T = tables()
    return o + ['| ' + ' | '.join([r[0], r[1], r[3]]) + ' |' for r in (l.split('\t') for l in T['3_men_by_age.tsv'].splitlines()[1:])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = [l for l in f.read().splitlines() if l.startswith('| ') and not l.startswith(('| Surveys', '| Men |'))]
    ok('rows of the tables on the page', page == page_rows())
    r = lambda ys, g: round(share(ys, g)[0])
    a, b = (1994, 1996), (2022, 2024)
    ok('men 65 and older, then men under 30, 1994 and 1996', [r(a, 'men 65 and older'), r(a, 'men under 30')], [75, 25])
    ok('the same, 2022 and 2024', [r(b, 'men 65 and older'), r(b, 'men under 30')], [34, 37])
    ok('women under 30', [r(a, 'women under 30'), r(b, 'women under 30')], [21, 23])
    ok('men under 30 who disagreed, 2022 and 2024', round(100 - share(b, 'men under 30')[0]), 63)
    ok('surveys used, answers in the file', [len(YEARS), len(ROWS)], [24, WANT_ROWS])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
WANT_ROWS = 24108
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
