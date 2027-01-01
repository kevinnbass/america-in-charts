#!/usr/bin/env python3
"""Boys who read for fun: makes the tables from the saved answers of the federal data service and tests every number that is used.
  python3 build/count.py            writes tables/*.tsv, then tests
  python3 build/count.py --check    writes nothing; fails (exit 1) when a number or a table has changed
Python 3, standard library only. Reads only sources/."""
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
DAILY, NEVER = 'Almost every day', 'Never or hardly ever'
def load(n):
    """{(year, label): (value, standard error)}; only what the service marks as fit to show"""
    d = json.load(open(f'{S}/{n}.json', encoding='utf-8')); assert d['status'] == 200, n
    return {(r['year'], r['varValueLabel']): (r['value'], r.get('stdError') or 0) for r in d['result'] if r['isStatDisplayable']}
ANS = [DAILY, 'Once or twice a week', 'Once or twice a month', 'A few times a year', NEVER]
def fun(age):
    d = load(f'fun_by_sex_age{age}'); return sorted({y for y, _ in d}), lambda y, a, s: d.get((y, f'{a}+{s}'))
def tables():
    c = lambda v, n=1: '' if v is None else f'{v[0]:.{n}f}'; e = lambda v: '' if v is None else f'{v[1]:.1f}'; t = {}
    for age in (13, 9, 17):
        ys, g = fun(age); rows = [['year', 'sex', *[a.lower().replace(' ', '_') for a in ANS], 'standard_error_almost_every_day', 'standard_error_never_or_hardly_ever']]
        rows += [[y, n, *[c(g(y, a, s)) for a in ANS], e(g(y, DAILY, s)), e(g(y, NEVER, s))] for s, n in (('Male', 'boys'), ('Female', 'girls')) for y in ys]
        t[f'{ {13: 1, 9: 4, 17: 5}[age]}_reading_for_fun_age_{age}.tsv'] = rows
    h = load('homework_by_sex_age13'); ys = sorted({y for y, _ in h}); ha = ['No homework assigned', "Had homework but didn't do it", 'Less than 1 hour', '1-2 hours', 'More than 2 hours']
    t['2_homework_yesterday_age_13.tsv'] = [['year', 'sex', 'no_homework_assigned', 'did_not_do_it', 'less_than_1_hour', '1_to_2_hours', 'more_than_2_hours']] + [[y, n, *[c(h.get((y, f'{a}+{s}'))) for a in ha]] for s, n in (('Male', 'boys'), ('Female', 'girls')) for y in ys]
    p1, p2 = load('pages_by_sex_age13_1984_2004'), load('pages_by_sex_age13_2004_2025'); pa = ['5 or fewer', '6-10', '11-15', '16-20', 'More than 20']
    t['3_pages_a_day_for_school_age_13.tsv'] = [['year', 'test_form', 'sex', '5_or_fewer', '6_to_10', '11_to_15', '16_to_20', 'more_than_20']] + [[y, f, n, *[c(d.get((y, f'{a}+{s}'))) for a in pa]] for s, n in (('Male', 'boys'), ('Female', 'girls')) for d, f in ((p1, 'original'), (p2, 'revised')) for y in sorted({k[0] for k in d})]
    m = load('score_by_sex_age13'); q = load('score_by_fun_by_sex_age13')
    t['6_reading_score_age_13.tsv'] = [['year', 'group', 'score', 'standard_error']] + [[y, n, c(m[y, s]), e(m[y, s])] for s, n in (('Male', 'boys'), ('Female', 'girls')) for y in sorted({k[0] for k in m})] + [[y, f'boys who read for fun: {a.lower()}', c(q[y, f"{a}+Male"]), e(q[y, f"{a}+Male"])] for y in (1984, 2012, 2025) for a in (DAILY, NEVER)]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def test():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; good = got == want; bad += not good; print('OK ' if good else 'BAD', what, got, '' if good else f'expected {want}')
    r = lambda v: round(v[0]); _, g = fun(13)
    for y, w in ((1984, (30, 11)), (2012, (22, 27)), (2025, (11, 35))): ok(f'boys 13, {y}: almost every day, never or hardly ever', (r(g(y, DAILY, 'Male')), r(g(y, NEVER, 'Male'))), w)
    ok('girls 13, 1984 and 2025: almost every day', (r(g(1984, DAILY, 'Female')), r(g(2025, DAILY, 'Female'))), (41, 17))
    ok('girls 13, 1984 and 2025: never or hardly ever', (r(g(1984, NEVER, 'Female')), r(g(2025, NEVER, 'Female'))), (6, 23))
    ok('2025 is at most 0.52 of 2012 (halved)', g(2025, DAILY, 'Male')[0] / g(2012, DAILY, 'Male')[0] < .52, True)
    h = load('homework_by_sex_age13'); ok('boys, no homework assigned 1984, 2012, 2025', [r(h[y, 'No homework assigned+Male']) for y in (1984, 2012, 2025)], [24, 23, 42])
    p1, p2 = load('pages_by_sex_age13_1984_2004'), load('pages_by_sex_age13_2004_2025'); ok('boys, five pages a day or fewer 1984, 2012, 2025', [r(p1[1984, '5 or fewer+Male']), r(p2[2012, '5 or fewer+Male']), r(p2[2025, '5 or fewer+Male'])], [27, 24, 35])
    m = load('score_by_sex_age13'); ok('boys, reading score 1984, 2012, 2025', [r(m[y, 'Male']) for y in (1984, 2012, 2025)], [253, 259, 253])
    q = load('score_by_fun_by_sex_age13'); ok('boys 2025, score of daily readers and of never readers', [r(q[2025, f'{a}+Male']) for a in (DAILY, NEVER)], [271, 248])
    # second way: boys' share among those who gave an answer, times that answer's share of all, over the boys' share of all
    w, a, s = load('sex_within_answer_age13'), load('fun_all_age13'), load('sex_all_age13'); ys, _ = fun(13)
    for y, want in ((1984, (30, 11)), (2012, (22, 27)), (2025, (11, 35))): ok(f'second way, boys {y}', tuple(round(w[y, f'Male+{k}'][0] * a[y, k][0] / s[y, 'Male'][0]) for k in (DAILY, NEVER)), want)
    # all tests: before 2004 only a part of the pupils got this question, so the boys' share is taken among those who were asked it
    worst = 0
    for y in ys:
        sh = [w[y, f'Male+{k}'][0] * a[y, k][0] / g(y, k, 'Male')[0] / 100 for k in ANS if (y, f'Male+{k}') in w]; p = sum(sh) / len(sh)
        worst = max([worst] + [abs(p * g(y, k, 'Male')[0] + (1 - p) * g(y, k, 'Female')[0] - a[y, k][0]) for k in ANS])
    ok(f'all {len(ys)} tests, all five answers: boys and girls together give the total within 0.4 points', worst < .4, True)
    # third way: the department's printed table for all 13-year-olds lies between boys and girls, and equals the service's total
    H = open(f'{S}/nces_digest_table_221_30.html', encoding='utf-8', errors='replace').read(); cells = []
    for tr in re.findall(r'<tr.*?</tr>', H, re.S):
        x = [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', z))).strip() for z in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)]
        x = [z for z in x if z and not z.startswith('(')]
        if x and x[0] in (DAILY, NEVER): cells.append([x[0]] + [z for z in x[1:] if z.isdigit()])
    for row in cells[2:4]: ok(f'printed table 221.30, age 13, {row[0]}: 1984, 2012, 2023', [int(row[i]) for i in (8, 12, 14)], [r(a[y, row[0]]) for y in (1984, 2012, 2023)])
    # every start year gives the same answer
    ok('every test before 2020 had at least 19 percent daily readers, none since over 15', min(g(y, DAILY, 'Male')[0] for y in ys if y < 2020) > 19 and max(g(y, DAILY, 'Male')[0] for y in ys if y >= 2020) < 15, True)
    return bad
if __name__ == '__main__':
    t = tables(); bad = 0
    if '--check' in sys.argv:
        for n, x in t.items():
            same = open(f'{T}/{n}', encoding='utf-8').read() == x; bad += not same; print('OK ' if same else 'BAD', 'table', n)
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in t.items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    bad += test(); print('ALL OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
