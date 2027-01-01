#!/usr/bin/env python3
"""Children by sex and by attendance at religious services: makes the tables from sources/ and checks the numbers of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, gzip, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERIODS = (('1972-1978', 1972, 1978), ('1980-1989', 1980, 1989), ('1990-1998', 1990, 1998), ('2000-2008', 2000, 2008), ('2010-2018', 2010, 2018), ('2021-2024', 2021, 2024)); NOW = '2021-2024'
with gzip.open(f'{ROOT}/sources/people_40_to_59.tsv.gz', 'rt') as f: P = [{k: float(v) if v else None for k, v in q.items()} for q in csv.DictReader(f, delimiter='\t')]
SEX = {'men': 1, 'women': 2}; SPAN = {p: (a, b) for p, a, b in PERIODS}
weekly = lambda r: r['attend'] >= 7                     # 7 every week, 8 several times a week
never = lambda r: r['attend'] == 0
kids = lambda r: r['childs']                            # children ever had, born alive; 8 means eight or more
parent = lambda r: r['childs'] > 0
def people(sex, period=NOW, only=lambda r: True): a, b = SPAN[period]; return [r for r in P if r['sex'] == SEX[sex] and a <= r['year'] <= b and only(r)]
def mean(rows, what=kids, w='wtssps'): rows = [r for r in rows if r[w] is not None]; return sum(r[w] * what(r) for r in rows) / sum(r[w] for r in rows)
def pair(rows, what=kids, w='wtssps', A=weekly, B=never):
    """people asked and mean in both groups, the gap and its 95 percent margin (sampling units within strata; 1972 to 1974 have none, there each person is a unit)"""
    a, b = [r for r in rows if A(r)], [r for r in rows if B(r)]; S = {}; var = 0; out = [len(a), len(b)]
    for g, sign in ((a, 1), (b, -1)):
        m = mean(g, what, w); W = sum(r[w] for r in g); out.append(m)
        for r in g:
            z = sign * r[w] * (what(r) - m) / W
            if r['vstrat'] is None: var += z * z
            else: d = S.setdefault(r['vstrat'], (r['psus_in_stratum'], {}))[1]; d[r['vpsu']] = d.get(r['vpsu'], 0) + z
    for n, d in S.values():
        if n > 1: t = sum(d.values()) / n; var += n / (n - 1) * (sum((x - t) ** 2 for x in d.values()) + (n - len(d)) * t * t)
    return out + [out[2] - out[3], 1.96 * math.sqrt(var)]
CUTS = (('all', kids, None), ('fathers or mothers alone', kids, parent), ('share with no children', lambda r: not parent(r), None), ('share with three or more', lambda r: r['childs'] >= 3, None), ('share married now', lambda r: r['marital'] == 1, lambda r: r['marital'] is not None),
        ('married now', kids, lambda r: r['marital'] == 1), ('not married now', kids, lambda r: r['marital'] in (2, 3, 4, 5)), ('aged 45 to 59', kids, lambda r: r['age'] >= 45), ('survey of 2021', kids, lambda r: r['year'] == 2021), ('survey of 2022', kids, lambda r: r['year'] == 2022), ('survey of 2024', kids, lambda r: r['year'] == 2024),
        ('five or more counted as four', lambda r: min(r['childs'], 4), None))
FREQ = ('never', 'less than once a year', 'about once or twice a year', 'several times a year', 'about once a month', '2-3 times a month', 'nearly every week', 'every week', 'several times a week')
H = ['asked_weekly', 'asked_never', 'weekly', 'never', 'gap', 'margin_95_percent']; row = lambda p: [*p[:2], *(f'{x:.3f}' for x in p[2:])]; yes = lambda r: True
def tables():
    T = {'1_children_by_sex_and_attendance_2021_2024.tsv': [['sex', 'who'] + H] + [[s, n, *row(pair(people(s, only=c or yes), w))] for s in SEX for n, w, c in CUTS]
             + [[s, 'all, second weight of the survey (WTSSNRPS)', *row(pair(people(s), w='wtssnrps'))] for s in SEX],
         '2_children_by_sex_and_attendance_since_1972.tsv': [['sex', 'surveys', 'who'] + H] + [[s, p, n, *row(pair(people(s, p, c)))] for s in SEX for p in SPAN for n, c in (('all', yes), ('fathers or mothers alone', parent))],
         '3_every_step_of_attendance_2021_2024.tsv': [['sex', 'goes', 'asked', 'share_of_the_sex', 'children']] + [[s, FREQ[i], len(g), f'{mean(people(s), lambda r: r["attend"] == i):.3f}', f'{mean(g):.2f}'] for s in SEX for i in range(9) for g in [people(s, only=lambda r: r['attend'] == i)]]}
    at12 = [r for r in P if r['attend12'] is not None]
    T['4_by_attendance_at_age_12.tsv'] = [['sex', 'who'] + H] + [[s, 'attendance at age 12, surveys of 1991, 1998, 2008 and 2018', *row(pair([r for r in at12 if r['sex'] == SEX[s]], A=lambda r: r['attend12'] >= 8, B=lambda r: r['attend12'] == 1))] for s in SEX]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    two = lambda p: (f'{p[2]:.2f}', f'{p[3]:.2f}'); pct = lambda p: (round(100 * p[2]), round(100 * p[3])); M, W = people('men'), people('women'); m, w = pair(M), pair(W)
    ok('rows', len(P), 24601); ok('men asked, weekly and never', tuple(m[:2]), (205, 460)); ok('women asked', tuple(w[:2]), (323, 528))
    ok('men, children', two(m), ('2.84', '1.65')); ok('women, children', two(w), ('2.41', '2.03')); ok('men, three or more, percent', pct(pair(M, CUTS[3][1])), (50, 22))
    ok('men married now, percent', pct(pair(people('men', only=CUTS[4][2]), CUTS[4][1])), (77, 59)); ok('women married now, percent', pct(pair(people('women', only=CUTS[4][2]), CUTS[4][1])), (69, 49))
    q = pair(people('men', only=CUTS[5][2])); ok('married men, children', two(q), ('3.06', '1.98')); ok('married men asked', tuple(q[:2]), (145, 234))
    q = pair(people('women', only=parent)); ok('mothers, children', two(q), ('2.62', '2.59')); ok('mothers asked', tuple(q[:2]), (277, 405)); q = pair(people('men', only=parent)); ok('fathers, children', two(q), ('3.21', '2.29')); ok('fathers asked', tuple(q[:2]), (172, 310))
    ok('no children, men and women, percent', (pct(pair(M, CUTS[2][1])), pct(pair(W, CUTS[2][1]))), ((11, 28), (8, 22)))
    ok('gap of the men by period', [f'{pair(people("men", p))[4]:.1f}' for p in SPAN], ['0.2', '0.7', '0.6', '0.7', '0.7', '1.2']); ok('gap of the men, times the gap of the women', f'{m[4] / w[4]:.1f}', '3.1')
    b = [r for r in P if r['attend12'] is not None and r['sex'] == 1]; q = pair(b, A=lambda r: r['attend12'] >= 8, B=lambda r: r['attend12'] == 1); ok('men by attendance at age 12, children', two(q), ('2.34', '1.38')); ok('asked', tuple(q[:2]), (365, 73)); ok('years of that question', sorted({int(r['year']) for r in b}), [1991, 1998, 2008, 2018])
    a = pair(people('men', '1972-1978')); ok('gap of the men wider now than in the 1970s, beyond chance', m[4] - a[4] > math.hypot(m[5], a[5])); ok('gap of the men wider than the gap of the women, beyond chance', m[4] - w[4] > math.hypot(m[5], w[5]))
    ok('men weekly above never in each survey since 2021', [pair(people('men', only=lambda r: r['year'] == y))[4] > 0 for y in (2021, 2022, 2024)], [True] * 3)
    ok('people between weekly and never, percent, men and women', (round(100 * mean(M, lambda r: 0 < r['attend'] < 7)), round(100 * mean(W, lambda r: 0 < r['attend'] < 7))), (52, 54))
    mid = lambda r: 0 < r['attend'] < 7; ok('children of those between, men and women', (f'{mean([r for r in M if mid(r)]):.2f}', f'{mean([r for r in W if mid(r)]):.2f}'), ('1.97', '2.32'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
