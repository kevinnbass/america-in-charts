#!/usr/bin/env python3
"""Who works more, mothers or fathers: every count of this page.
  python3 build/count.py           writes tables/*.tsv from sources/
  python3 build/count.py --check   counts again, compares the tables and tests the numbers of README.md
Needs nothing but Python."""
import csv, os, random, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = lambda n: list(csv.DictReader(open(f'{ROOT}/sources/{n}', encoding='utf-8'), delimiter='\t'))
D = rows('diaries_2023_2025.tsv')
KEYS = [k for k in D[0] if k not in ('year', 'sex', 'weight', 'both_work_own_job_full_time')]
def hours(R, sex, *keys):
    """average hours a week, every day and every parent counted, and its margin (95 in 100)"""
    S = [(float(r['weight']), sum(int(r[k]) for k in keys) * 7 / 60) for r in R if r['sex'] == sex]
    t = sum(a for a, _ in S); m = sum(a * b for a, b in S) / t
    return m, 1.96 * sum((a * (b - m)) ** 2 for a, b in S) ** .5 / t
WORK = ('paid_work', 'housework', 'child_care')
LINES = [(k.replace('_', ' '), (k,)) for k in KEYS if k != 'trips_and_other_help'] + [('housework and child care', WORK[1:]), ('all work', WORK), ('all work with groceries', WORK + ('groceries',)), ('all work with the way to work, shopping and care for others', WORK + ('trips_and_other_help',))]
def block(R):
    out = []
    for n, k in LINES:
        (f, a), (m, b) = hours(R, 'M', *k), hours(R, 'W', *k); out.append([n, f'{f:.2f}', f'{m:.2f}', f'{m - f:+.2f}', f'{(a * a + b * b) ** .5:.2f}'])
    return out
H = ['hours a week', 'married fathers', 'married mothers', 'mothers minus fathers', 'margin of the difference']
def fair():
    R = rows('fair_share_2022.tsv'); A = [f'r does {x} fair share' for x in ('much more than', 'a bit more than', 'roughly', 'a bit less than', 'much less than')]; t = {s: sum(float(r['weight']) for r in R if r['sex'] == s) for s in 'MW'}
    g = lambda s, L: 100 * sum(float(r['weight']) for r in R if r['sex'] == s and r['answer'] in L) / t[s]
    return [(n, g('M', L), g('W', L)) for n, L in (('more than their fair share', A[:2]), ('roughly their fair share', A[2:3]), ('less than their fair share', A[3:]))] + [('people asked', sum(r['sex'] == 'M' for r in R), sum(r['sex'] == 'W' for r in R))]
def oncall():
    R = rows('on_call_2024.tsv'); k = 'minutes_with_a_child_under_13_in_care_during_other_things'
    return [hours(R, s, k)[0] for s in 'MW']
def tables():
    y = rows('years_2003_2025.tsv'); Y = [['year', 'fathers, diaries', 'mothers, diaries', 'fathers, all work', 'mothers, all work', 'fathers, child care', 'mothers, child care', 'fathers, free time', 'mothers, free time']]
    for i in range(0, len(y), 2):
        a, b = y[i], y[i + 1]; s = lambda r: f'{sum(float(r[k]) for k in WORK):.1f}'; Y.append([a['year'], a['diaries'], b['diaries'], s(a), s(b)] + [f'{float(r[k]):.1f}' for k in ('child_care', 'free_time') for r in (a, b)])
    o = oncall()
    return {'1_hours_2023_2025.tsv': [H] + block(D) + [['diaries'] + [str(sum(r['sex'] == s for r in D)) for s in 'MW'] + ['', '']],
            '2_own_job_full_time_and_partner_works.tsv': [H] + block([r for r in D if r['both_work_own_job_full_time'] == '1']),
            '3_every_year.tsv': Y, '4_fair_share_2022.tsv': [['the person says they do', 'husbands, percent', 'wives, percent']] + [[n, f'{a:.1f}' if 'asked' not in n else str(a), f'{b:.1f}' if 'asked' not in n else str(b)] for n, a, b in fair()],
            '5_on_call_2024.tsv': [['hours a week with a child under 13 in their care while doing something else', 'hours'], ['married fathers', f'{o[0]:.2f}'], ['married mothers', f'{o[1]:.2f}']]}
text = lambda t: '\n'.join('\t'.join(r) for r in t) + '\n'
def check():
    bad = [n for n, t in tables().items() if open(f'{ROOT}/tables/{n}', encoding='utf-8').read() != text(t)]; m = open(f'{ROOT}/README.md', encoding='utf-8').read()
    for n, k in LINES[:4] + LINES[5:8] + LINES[10:]:
        f, w = hours(D, 'M', *k)[0], hours(D, 'W', *k)[0]
        if f'| {f:.1f} | {w:.1f} |' not in m: bad.append(f'README.md lacks {n} {f:.1f} {w:.1f}')
    for n, a, b in fair()[:3]:
        if f'| {a:.0f}% | {b:.0f}% |' not in m: bad.append(f'README.md lacks {n}')
    o = oncall()
    if f'| {o[0]:.1f} | {o[1]:.1f} |' not in m: bad.append('README.md lacks on call')
    print('ok, every table and number' if not bad else 'FAULT ' + '; '.join(bad)); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, t in tables().items(): open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8').write(text(t))
