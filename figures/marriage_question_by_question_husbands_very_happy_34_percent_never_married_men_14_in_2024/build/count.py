#!/usr/bin/env python3
"""Marriage, question by question: every number of this page.
  python3 build/count.py           writes tables/*.tsv from sources/*.tsv
  python3 build/count.py --check   makes the tables again, compares them and tests the numbers of the page
Needs nothing but Python. The rows in sources/ come out of the public survey files with build/read_surveys.py."""
import os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
read = lambda p: open(p, encoding='utf-8').read()
rows = lambda n: [l.split('\t') for l in read(f'{S}/{n}').split('\n')[1:] if l]
def mid(x):
    """the middle value: half of the weight lies at or below it"""
    x = sorted(x); h = sum(w for _, w in x) / 2; s = 0
    for v, w in x:
        s += w
        if s >= h * (1 - 1e-12): return v
pc = lambda x: 100 * sum(w for f, w in x if f) / sum(w for _, w in x)
WHO = {'1': 'husbands', '3': 'divorced', '5': 'never married', '13': 'husbands and divorced men together'}
def tables():
    t = {}; P = {r[0]: r[1] for r in rows('papers.tsv')}; M = {(r[0], r[1], r[2]): r[4] for r in rows('estimates_and_margins.tsv')}
    g = rows('survey_men_25_to_54_2010_2024.tsv'); a = [['surveys', 'men_25_to_54', 'very_happy_percent', 'answers_happy', 'sex_weekly_or_more_percent', 'no_sex_in_a_year_percent', 'answers_sex']]; A = {}
    for ys in (['2010', '2012', '2014'], ['2016', '2018'], ['2021', '2022', '2024'], ['2024']):
        for k in ('1', '5', '3', '13'):
            h = [(r[3] == '1', float(r[7])) for r in g if r[0] in ys and r[2] in k and r[3]]; s = [(int(r[4]), float(r[7])) for r in g if r[0] in ys and r[2] in k and r[4]]
            q = [pc(h), pc([(v >= 4, w) for v, w in s]), pc([(v == 0, w) for v, w in s])]; A[ys[0], ys[-1], k] = q; a.append([', '.join(ys), WHO[k], f'{q[0]:.1f}', len(h), f'{q[1]:.1f}', f'{q[2]:.1f}', len(s)])
    t['1_happy_and_sex.tsv'] = a
    f = rows('men_by_year_of_first_marriage_2025.tsv'); b = [['first_married', 'ended_in_divorce_percent', 'margin_90', 'still_together_percent', 'separated_percent', 'wife_died_percent', 'men_asked']]; D = {}
    for y in range(1970, 2020, 5):
        x = [(r[1], float(r[2])) for r in f if y <= int(r[0]) <= y + 4]; q = [pc([(v == k, w) for v, w in x]) for k in ('divorced', 'together', 'separated', 'widowed')]; D[y] = q[0]; b.append([f'{y} to {y + 4}', f'{q[0]:.1f}', M['first marriage ended in divorce', f'men first married {y} to {y + 4}', '2025'], *(f'{v:.1f}' for v in q[1:]), len(x)])
    t['2_first_marriages_that_ended_in_divorce_2025.tsv'] = b
    n = rows('net_worth_men_55_to_64_2025.tsv'); c = [['men_55_to_64', 'middle_net_worth_dollars', 'margin_90', 'men_asked', 'second_survey_dollars', 'second_survey_men']]; N = {}; E = {(r[0][:12], r[1]): r for r in rows('estimates_and_margins.tsv')}
    for k, k2 in (('husband', 'husband, half of the couple'), ('divorced', 'divorced'), ('never married', 'never married')):
        x = [(int(r[1]), float(r[2])) for r in n if r[0] == k]; N[k] = mid(x); z = E['second count', f'men 55 to 64, {k2}']; c.append([k, N[k], M['middle net worth, his own share, dollars', f'men 55 to 64, {k}', '2025'], len(x), z[3], z[5]])
    t['3_net_worth_near_60.tsv'] = c
    p = rows('pay_2025_by_age_and_marriage.tsv'); d = [['men_aged', 'husbands_dollars', 'margin_90', 'divorced_dollars', 'margin_90', 'never_married_dollars', 'margin_90']]; Y = {}
    for ag in ('25 to 34', '35 to 44', '45 to 54', '55 to 64'):
        l = [ag]
        for k in ('husband', 'divorced', 'never married'): Y[ag, k] = mid([(int(r[2]), float(r[3])) for r in p if r[0] == ag and r[1] == k]); l += [Y[ag, k], M['middle pay in 2025, men without pay included, dollars', f'men {ag}, {k}', '2026']]
        d.append(l)
    t['4_pay_2025.tsv'] = d
    e = [['the_parent_at_home_is', 'children_with_mother', 'children_with_father', 'with_mother_percent', 'margin_90']]; C = {}
    x = [(int(r[1]), float(r[2])) for r in n if r[0] != 'never married']; c.append(['every man who ever married', mid(x), '', len(x), '', '']); N['ever'] = mid(x)
    for k, m, w in rows('children_with_one_parent_2026.tsv'): C[k] = 100 * int(m) / (int(m) + int(w)); e.append([k, m, w, f'{C[k]:.1f}', M['children with one parent at home who live with the mother', f'parent is {k}', '2026']])
    t['5_children_with_one_parent_2026.tsv'] = e
    u = A['2021', '2024', '1'], A['2021', '2024', '5']; v = A['2024', '2024', '1'], A['2024', '2024', '5']
    t['6_every_answer.tsv'] = [['question', 'husbands_or_answer', 'never_married_or_other'], ['ended in divorce, first married 1985 to 1989 and 2000 to 2004, percent', f'{D[1985]:.0f}', f'{D[2000]:.0f}'], ['divorces wanted by the wife, percent', P['wife_wanted'], ''], ['years left at 65, married and unmarried', P['years_married'], f"{float(P['years_married']) - float(P['years_more_than_unmarried']):.1f}"],
        ['middle pay at 45 to 54 in 2025, dollars', Y['45 to 54', 'husband'], Y['45 to 54', 'never married']], ['very happy at 25 to 54 in 2024, percent', f'{v[0][0]:.0f}', f'{v[1][0]:.0f}'], ['middle net worth at 55 to 64, dollars', N['husband'], N['never married']], ['middle net worth at 55 to 64, divorced, dollars', N['divorced'], ''], ['very happy at 25 to 54 in 2024, husbands and divorced men together, percent', f"{A['2024', '2024', '13'][0]:.0f}", ''], ['middle net worth at 55 to 64, every man who ever married, dollars', N['ever'], ''],
        ['children of one divorced parent with the mother, percent', f"{C['divorced']:.0f}", ''], ['divorces of 2010 to 2014 with shared custody, percent', P['shared_custody'], ''], ['no sex in a year at 25 to 54, surveys of 2021, 2022 and 2024, percent', f'{u[0][2]:.0f}', f'{u[1][2]:.0f}'], ['divorce within a year, he works full time and he does not, percent', P['risk_full_time'], P['risk_not']]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
ANSWERS = lambda: {r[0]: r[1:] for r in (l.split('\t') for l in tables()['6_every_answer.tsv'].split('\n')[1:] if l)}
WANT = [['49', '37'], ['69', ''], ['18.6', '16.4'], ['80000', '39800'], ['34', '14'], ['312305', '40100'], ['57840', ''], ['32', ''], ['235780', ''], ['75', ''], ['34', ''], ['2', '23'], ['2.5', '3.3']]
def check():
    bad = 0; new = tables()
    for n, x in new.items(): ok = os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x; bad += not ok; print('OK  ' if ok else 'BAD ', n)
    for (k, v), w in zip(ANSWERS().items(), WANT, strict=True): bad += v != w; print('OK  ' if v == w else 'BAD ', k, v)
    Q = {r[0]: r for r in rows('passages.tsv')}
    for k, v, p in ((r[0], r[1], r[2]) for r in rows('papers.tsv')): ok = v in Q[p][2]; bad += not ok; print('OK  ' if ok else 'BAD ', 'passage has', k, v)
    print('ALL OK' if not bad else f'{bad} WRONG'); return bad > 0
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print(n)
