#!/usr/bin/env python3
"""Theories of the baby bust and where each was tried: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
GROUPS = [('under_50k', 'Under $50,000'), ('50k_to_100k', '$50,000 to $100,000'), ('100k_to_200k', '$100,000 to $200,000'), ('200k_to_500k', '$200,000 to $500,000'), ('500k_to_1m', '$500,000 to $1 million'), ('1m_to_2m', '$1 million to $2 million'), ('2m_and_more', '$2 million and more')]
COUPLES = rows('couples_woman_40_to_54_survey_of_consumer_finances.tsv')
def couples(g, lo=1989):
    """average number of children, its 95 percent margin and the households; a household's five versions count as one"""
    R = [(float(r['weight']), float(r['weight_times_children'])) for r in COUPLES if r['income_2025_dollars'] == g and int(r['year']) >= lo]
    W = sum(w for w, _ in R); m = sum(k for _, k in R) / W; return m, 1.96 * sum((k - m * w) ** 2 for w, k in R) ** .5 / W, len(R)
BIRTHS = defaultdict(dict)
for r in rows('births_per_woman.tsv'): BIRTHS[r['country']][int(r['year'])] = (float(r['births_per_woman']), r['from'])
B = lambda c, y: BIRTHS[c][y][0]
WORK = {r['country']: (float(r['women_20_to_64_with_a_job_percent']), float(r['births_per_woman'])) for r in rows('women_at_work_and_births_27_countries_2024.tsv')}
num = lambda r: {k: float(v) if v else None for k, v in r.items()}
PEOPLE = [num(r) for r in rows('people_40_to_59_surveys_2021_2024.tsv')]
WISH = [r for r in map(num, rows('women_45_and_older_wanted_and_had.tsv')) if r['chldpref_next'] <= 7 and None not in (r['childs'], r['degree'])]
def avg(R, v, w):
    W = sum(r[w] for r in R); m = sum(r[w] * r[v] for r in R) / W; return m, 1.96 * sum((r[w] * (r[v] - m) / W) ** 2 for r in R) ** .5, len(R)
def church(sex, weekly): return avg([r for r in PEOPLE if r['sex'] == sex and r['attend'] is not None and (r['attend'] >= 7 if weekly else r['attend'] == 0)], 'childs', 'wtssps')
def work(code): return avg([r for r in PEOPLE if r['sex'] == 2 and r['wrkstat'] == code], 'childs', 'wtssps')
def wish(degree, v): return avg([r for r in WISH if (r['degree'] >= 3) == degree], v, 'wtssnrps_next')
TRIALS = [('More help from the government', 'Hungary', 'tax breaks and cheap loans for parents', (2010, 2021, 2025)), ('More help from the government', 'Mongolia', 'monthly payment for each child up fivefold in 2020', (2019, 2020, 2025)),
          ('Paid leave and day care', 'Sweden', '480 days of paid leave, day care helped by taxes', (1974, 1990, 1999, 2010, 2025)), ('Asking for more children', 'Singapore', '"Have three, or more if you can afford it", 1987', (1987, 1988, 2025)), ('(no trial)', 'United States', 'for comparison', (2007, 2024))]
def tables():
    j = lambda v: f'{v[0]:.2f}\t{v[1]:.2f}\t{v[2]}'
    t1 = ['theory\tcountry\twhat was done\tyear\tbirths_per_woman\tfrom'] + [f'{a}\t{c}\t{w}\t{y}\t{B(c, y):.2f}\t{BIRTHS[c][y][1]}' for a, c, w, Y in TRIALS for y in Y]
    t2 = ['family income, dollars of 2025\tchildren_1989_2025\tmargin\tcouples\tchildren_2010_2025\tmargin\tcouples'] + [f'{n}\t{j(couples(g))}\t{j(couples(g, 2010))}' for g, n in GROUPS]
    t3 = ['country\twomen_20_to_64_with_a_job_percent\tbirths_per_woman'] + [f'{c}\t{a}\t{b:.2f}' for c, (a, b) in sorted(WORK.items(), key=lambda x: x[1][0])]
    t4 = ['americans\tchildren_or_wish\tmargin\tpeople'] + [f'{n}\t{j(v)}' for n, v in PEOPLE_ROWS()]
    return {k: '\n'.join(v) + '\n' for k, v in {'1_births_per_woman_where_it_was_tried.tsv': t1, '2_children_of_couples_by_income.tsv': t2, '3_women_at_work_and_births_2024.tsv': t3, '4_wishes_work_and_churchgoing.tsv': t4}.items()}
def PEOPLE_ROWS(): return [('Men 40 to 59, at services every week', church(1, True)), ('Men 40 to 59, never', church(1, False)), ('Women 40 to 59, at services every week', church(2, True)), ('Women 40 to 59, never', church(2, False)), ('Women 40 to 59, full-time job', work(1)), ('Women 40 to 59, keeping house', work(7)),
    ('Women 45 and older with a degree, would have liked', wish(True, 'chldpref_next')), ('Women 45 and older with a degree, had', wish(True, 'childs')), ('Women 45 and older without one, would have liked', wish(False, 'chldpref_next')), ('Women 45 and older without one, had', wish(False, 'childs'))]
def page_rows():
    """the rows of the page's tables, made from the counts"""
    o = [f'| {a} | {c}: {w} | ' + ', '.join(f'{B(c, y):.2f} in {y}' for y in Y) + ' |' for a, c, w, Y in TRIALS]
    o += ['| {} | {:.2f} ± {:.2f} | {:,} | {:.2f} ± {:.2f} |'.format(n, *couples(g), *couples(g, 2010)[:2]) for g, n in GROUPS]
    return o + ['| {} | {:.2f} ± {:.2f} | {:,} |'.format(n, *v) for n, v in PEOPLE_ROWS()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); ok('rows on the page, in order', [l for l in page if l.startswith('| ') and l.rstrip(' |')[-1:].isdigit() and not l.startswith('| Family income')], want)
    ok('births per woman in the post and on the card', [f'{B(c, y):.2f}' for c, y in (('United States', 2007), ('United States', 2024), ('Hungary', 2010), ('Hungary', 2021), ('Hungary', 2025), ('Mongolia', 2019), ('Mongolia', 2025), ('Sweden', 1974), ('Sweden', 2025), ('Singapore', 1987), ('Singapore', 2025))], ['2.12', '1.63', '1.25', '1.61', '1.31', '2.99', '2.40', '1.87', '1.42', '1.62', '0.87'])
    ok('couples, low and high income', [f'{couples(g)[0]:.1f}' for g in ('under_50k', '200k_to_500k')], ['3.3', '2.5']); ok('couples in all', len({(r['year'], r['household']) for r in COUPLES}), 13900)
    ok('fewest women at work of 27', (min(WORK, key=lambda c: WORK[c][0]), len(WORK)), ('Italy', 27)); ok('Italy and Sweden 2024', (WORK['Italy'], WORK['Sweden']), ((57.4, 1.18), (79.9, 1.43)))
    X, Y = zip(*WORK.values()); mx, my = sum(X) / 27, sum(Y) / 27; ok('women at work and births hardly go together, 27 countries', f'{sum((a - mx) * (b - my) for a, b in zip(X, Y)) / (sum((a - mx) ** 2 for a in X) * sum((b - my) ** 2 for b in Y)) ** .5:.2f}', '0.12')
    ok('churchgoing', [f'{church(s, w)[0]:.2f}' for s in (1, 2) for w in (True, False)], ['2.84', '1.65', '2.41', '2.03']); ok('wanted and had', [f'{wish(True, v)[0]:.1f}' for v in ('chldpref_next', 'childs')], ['2.3', '1.7'])
    ok('Sweden 2025 is the lowest since 1968', min(BIRTHS['Sweden'], key=lambda y: B('Sweden', y)), 2025)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--rows' in sys.argv: print('\n'.join(page_rows())); sys.exit()
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
