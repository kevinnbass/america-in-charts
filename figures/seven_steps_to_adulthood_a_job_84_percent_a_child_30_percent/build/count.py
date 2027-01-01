#!/usr/bin/env python3
"""The seven steps to adulthood and the question on standing: makes the tables from sources/ and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEPS = [('eddone', 'Completed their formal schooling'), ('ftwork', 'Employed full-time'), ('supfam', 'Capable of supporting a family financially'), ('finind', 'Financially independent from their parents/guardians'), ('ownhh', "No longer living in their parents' household"), ('getmar', 'Get married'), ('havchld', 'Have a child')]
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = tsv('survey_answers_2002_2012_2022.tsv')
def shares(year, q):
    """people who answered, and the weighted percent of each of the five answers"""
    a = [(int(r[q]), float(r['wtssps'])) for r in ROWS if r['year'] == str(year) and r[q] != '0']; w = sum(x for _, x in a)
    return len(a), [100 * sum(x for k, x in a if k == i) / w for i in range(1, 6)]
def census(): return {r['item']: {k: float(r[k]) for k in ('extremely_important', 'somewhat_important', 'not_important')} for r in tsv('census_report_2017_table_1.tsv')}
def tables():
    f = lambda x: f'{x:.1f}'; c = census(); o = {}
    t = [['step', 'people_who_answered', 'extremely', 'quite', 'somewhat', 'not_too', 'not_at_all', 'extremely_or_quite']]; u = [['step', 'extremely_2002', 'extremely_2012', 'quite_or_somewhat_2002', 'quite_or_somewhat_2012', 'not_important_2002', 'not_important_2012']]
    for q, l in STEPS:
        n, s = shares(2002, q); t.append([l, n] + [f(x) for x in s] + [f(s[0] + s[1])]); d = c[q]; u.append([l, f(s[0]), d['extremely_important'], f(s[1] + s[2]), d['somewhat_important'], f(s[3] + s[4]), d['not_important']])
    v = [['year', 'people_who_answered', 'strongly_agree', 'agree', 'neither', 'disagree', 'strongly_disagree', 'agree_together', 'disagree_together']]
    for y in (2012, 2022): n, s = shares(y, 'kidsocst'); v.append([y, n] + [f(x) for x in s] + [f(s[0] + s[1]), f(s[3] + s[4])])
    o['1_seven_steps_to_adulthood_2002.tsv'], o['2_the_same_question_2002_and_2012.tsv'], o['3_children_raise_social_standing_2012_2022.tsv'] = t, u, v
    return {k: '\n'.join('\t'.join(map(str, r)) for r in x) + '\n' for k, x in o.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    a = {q: shares(2002, q) for q, _ in STEPS}; top = [round(a[q][1][0] + a[q][1][1], 1) for q, _ in STEPS]; c = census()
    ok('extremely or quite important, 2002, in order', top, [90.4, 84.4, 82.9, 81.0, 57.7, 34.3, 30.5]); ok('the post rounds them to', [round(a[q][1][0] + a[q][1][1]) for q, _ in STEPS], [90, 84, 83, 81, 58, 34, 30])
    ok('the order is from the top down', top, sorted(top, reverse=True)); ok('people, fewest and most', (min(x[0] for x in a.values()), max(x[0] for x in a.values())), (1346, 1377))
    ok('having a child not important, 2002 and 2012', (round(sum(a['havchld'][1][3:]), 1), c['havchld']['not_important']), (47.2, 55.1)); ok('a full-time job not important, 2002 and 2012', (round(sum(a['ftwork'][1][3:]), 1), c['ftwork']['not_important']), (4.5, 5.4))
    ok('the Census rows add up to 100', all(99.8 < sum(v.values()) < 100.2 for v in c.values()), True); ok('a child is last in 2012 too', min(c, key=lambda q: c[q]['extremely_important']), 'havchld')
    for y, want in ((2012, (1248, 32.4, 30.6, 37.0)), (2022, (1080, 26.9, 40.1, 33.0))): n, s = shares(y, 'kidsocst'); ok(f'children raise standing, {y}', (n, round(s[0] + s[1], 1), round(s[2], 1), round(s[3] + s[4], 1)), want)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
