#!/usr/bin/env python3
"""Cousins in China and the United States: makes the tables from sources/ (Python 3; numpy only for the second count).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = ('1950-1955', '2020-2025', '2095-2100'); AGES = ('0-4', '35-39', '65-69'); NAMES = {'CHN': 'China', 'USA': 'United States'}
KIN = {'c': 'cousins', 'a': 'aunts and uncles', 's': 'brothers and sisters', 'gm': 'grandparents', 'ggm': 'great-grandparents'}
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS = {(r['country'], r['age_of_the_woman'], r['years']): r for r in read('appendix_rows_china_usa.tsv')}
def val(c, age, y, k='c'): return float(ROWS[c, age, y][k])
def second():
    """The same kind of model, written anew and run on the United Nations numbers of 2024: cousins by country, age and middle year"""
    import numpy as np
    A = 21; T = list(range(1952, 2098, 5)); f, L, P = {}, {}, {}
    for r in read('un_2024_rows_china_usa.tsv'):
        c, t, a, v = r['country'], int(r['year']), int(r['age_from']) // 5, float(r['value'])
        if r['what'].startswith('births'): f.setdefault((c, t), np.zeros(A))[a] = v / 1000
        else: (L if r['what'].startswith('years') else P).setdefault((c, t, r['sex']), np.zeros(A))[min(a, 20)] += v
    def rates(c, t):
        sex = ('Female', 'Male'); S = np.zeros((2, A)); born = np.mean([L[c, t, x][0] / 500000 for x in sex]); F = np.zeros((2, A)); pi = np.zeros((2, A))
        for i, x in enumerate(sex):
            l = L[c, t, x]; S[i, :-1] = l[1:] / l[:-1]; S[i, -2] = S[i, -1] = l[20] / (l[19] + l[20])
            g = f[c, t].copy(); g[3:10] = (g[3:10] + g[4:11] * S[i, 3:10]) / 2; F[i] = g * born * 5; w = P[c, t, x] * F[i]; pi[i] = w / w.sum()
        return S, F, pi
    b = np.array([1, 1.04]) / 2.04; kin = ('d', 'nd', 'm', 'os', 'ys', 'n', 'a', 'c', 'gm')
    def step(p, now, new):
        S, F, _ = now; pi = new[2]; q = {k: np.zeros((A, 2, A)) for k in kin}
        def older(v): w = np.zeros_like(v); w[:, :, 1:] = v[:, :, :-1] * S[:, :-1]; w[:, :, -1] += v[:, :, -1] * S[:, -1]; return w
        def births(v): w = np.zeros_like(v); w[:, :, 0] = np.outer((v * F).sum((1, 2)), b); return w
        def women(v): w = v.copy(); w[:, 1] = 0; return w   # brothers and sisters are counted through the mother alone
        self_ = np.zeros((A, 2, A)); self_[range(A), 0, range(A)] = 1
        source = {'d': self_, 'nd': p['d'], 'ys': women(p['m']), 'n': p['os'] + p['ys'], 'a': women(p['gm']), 'c': p['a']}
        for k in kin: q[k][1:] = (older(p[k]) + (births(source[k]) if k in source else 0))[:-1]
        at = lambda v, i: np.tensordot(pi[i], v, 1)
        q['m'][0] = pi; q['os'][0] = at(q['d'], 0); q['gm'][0] = at(q['m'], 0) + at(q['m'], 1)
        sib = q['os'] + q['ys']; q['a'][0] = at(sib, 0) + at(sib, 1); q['c'][0] = at(q['n'], 0) + at(q['n'], 1); return q
    out = {}
    for c in NAMES:
        s = {k: np.zeros((A, 2, A)) for k in kin}; r = rates(c, T[0])
        for _ in range(90): s = step(s, r, r)          # the rates of the first years are taken to have held before, as in the study
        for i, t in enumerate(T):
            if i: s = step(s, rates(c, T[i - 1]), rates(c, t))
            for age, x in zip(AGES, (0, 7, 13)): out[c, age, t] = float(s['c'][x].sum())
    return out
def tables():
    S = second(); mid = dict(zip(YEARS, (1952, 2022, 2097)))
    T = {'1_cousins_china_usa.tsv': [['country', 'age_of_the_woman', 'years', 'cousins_in_the_study', 'cousins_counted_again_with_un_numbers_of_2024']] + [[NAMES[c], a, y, f'{val(c, a, y):.2f}', f'{S[c, a, mid[y]]:.1f}'] for c in NAMES for a in AGES for y in YEARS],
         '2_relatives_of_a_newborn.tsv': [['country', 'relative'] + list(YEARS)] + [[NAMES[c], n] + [f'{val(c, "0-4", y, k):.2f}' for y in YEARS] for c in NAMES for k, n in KIN.items()],
         '3_cousins_every_five_years_counted_again.tsv': [['years_around'] + [f'{NAMES[c]}_{a}' for c in NAMES for a in AGES]] + [[t] + [f'{S[c, a, t]:.1f}' for c in NAMES for a in AGES] for t in range(1952, 2098, 5)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(T):
    o = [l.split('\t') for l in T['1_cousins_china_usa.tsv'].splitlines()[1:]]; p = []
    who = {'0-4': 'a newborn girl', '35-39': 'a woman aged 35 to 39', '65-69': 'a woman aged 65 to 69'}
    for i in range(0, len(o), 3): a = o[i:i + 3]; p.append(f'| {a[0][0]}, {who[a[0][1]]} | ' + ' | '.join(r[3] for r in a) + ' | ' + ' | '.join(r[4] for r in a) + ' |')
    return p + ['| ' + ' | '.join([f'{a}, {b}'] + r) + ' |' for a, b, *r in (l.split('\t') for l in T['2_relatives_of_a_newborn.tsv'].splitlines()[1:])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    T = tables()
    for n, x in T.items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: ok('rows of the two tables on the page', [l for l in f.read().splitlines() if l.startswith(('| China,', '| United States,'))] == page_rows(T))
    for (c, a), w in {('CHN', '0-4'): [10.67, 2.30, 1.12], ('USA', '0-4'): [4.49, 2.08, 1.50], ('USA', '35-39'): [15.29, 9.69, 5.83]}.items(): ok(f'cousins, {NAMES[c]}, {a}', [val(c, a, y) for y in YEARS], w)
    ok('figures on the first card', [round(val('CHN', '0-4', y)) for y in YEARS], [11, 2, 1]); ok('figures on the second card', [round(val('USA', '35-39', y)) for y in YEARS], [15, 10, 6])
    ok('great-grandparents of a newborn in China', [val('CHN', '0-4', y, 'ggm') for y in YEARS], [1.71, 4.57, 5.36])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True); T = tables()
    for n, x in T.items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    print('\n'.join(page_rows(T)))
