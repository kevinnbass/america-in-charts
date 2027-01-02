#!/usr/bin/env python3
"""Takes the rows and sums used on this page out of four public survey files and works out their margins.
  python3 build/read_surveys.py FOLDER OUT    FOLDER holds GSS_stata.zip, pu2025_csv.zip, rw2025_csv.zip, cps2026.zip, scf2025s.zip, scfp2025excel.zip
Needs pandas and numpy. Margins are 90 percent margins: replicate weights for the two Census files, strata and sampling units for the General Social Survey."""
import sys, zipfile, tempfile, warnings
import numpy as np, pandas as pd
from multiprocessing import Pool
warnings.simplefilter('ignore'); F, O = sys.argv[1:3]
def med(v, w, q=.5):
    i = np.argsort(v, kind='stable'); k = np.cumsum(w[i]); return v[i][np.argmax(k >= k[-1] * q)]
share = lambda f, w: 100 * (f * w).sum() / w.sum()
def rep(fn, W0, R, k=.5):
    """estimate and its 90 percent margin from replicate weights"""
    e = fn(W0); return e, 1.645 * (sum((fn(R[:, i]) - e) ** 2 for i in range(R.shape[1])) / (R.shape[1] * (1 - k) ** 2)) ** .5
out = lambda n, head, rows: open(f'{O}/{n}', 'w').write('\n'.join('\t'.join(map(str, r)) for r in [head] + rows) + '\n')
def gss():
    with tempfile.TemporaryDirectory() as t:
        z = zipfile.ZipFile(f'{F}/GSS_stata.zip'); n = next(x for x in z.namelist() if x.endswith('.dta')); p = z.extract(n, t)
        d = pd.read_stata(p, columns=['year', 'sex', 'age', 'marital', 'happy', 'sexfreq', 'wtssps', 'vstrat', 'vpsu'], convert_categoricals=False)
    d = d[(d.year >= 2010) & (d.sex == 1) & d.age.between(25, 54) & d.marital.isin([1, 3, 5])]
    K = ['year', 'age', 'marital', 'happy', 'sexfreq', 'vstrat', 'vpsu']
    out('survey_men_25_to_54_2010_2024.tsv', K + ['weight'], [[*('' if pd.isna(v) else int(v) for v in r[:7]), f'{r[7]:.6f}'] for r in d[K + ['wtssps']].itertuples(index=False)])
    R = []
    def m(y, k, c, f, name):
        x = d[d.year.isin(y) & d[c].notna()]; g = (x.marital == k).to_numpy(float); w = x.wtssps.to_numpy() * g; v = f(x[c]).to_numpy(float); e = (w * v).sum() / w.sum(); u = pd.Series(w * (v - e) / w.sum()); s = [x.year.to_numpy(), x.vstrat.to_numpy()]
        c_ = u.groupby(s + [x.vpsu.to_numpy()]).sum(); va = sum(len(q) / (len(q) - 1) * ((q - q.mean()) ** 2).sum() for _, q in c_.groupby(level=[0, 1]) if len(q) > 1)
        R.append([name, {1: 'married', 3: 'divorced', 5: 'never married'}[k], '+'.join(map(str, y)), f'{100 * e:.1f}', f'{164.5 * va ** .5:.1f}', int(g.sum())])
    for y in ([2024], [2022, 2024], [2021, 2022, 2024]):
        for k in (1, 5, 3): m(y, k, 'happy', lambda s: s == 1, 'very happy'); m(y, k, 'happy', lambda s: s == 3, 'not too happy'); m(y, k, 'sexfreq', lambda s: s >= 4, 'sex at least once a week'); m(y, k, 'sexfreq', lambda s: s == 0, 'no sex in the last year')
    return R
def sipp():
    U = ['SSUID', 'PNUM', 'MONTHCODE', 'WPFINWGT', 'ESEX', 'TAGE', 'EMS', 'EXMAR', 'EWIDIV1', 'TMAR1_YR', 'TNETWORTH', 'THNETWORTH']
    rd = lambda z, n, c, t: pd.concat(x[x.MONTHCODE == 12] for x in pd.read_csv(zipfile.ZipFile(f'{F}/{z}').open(n), sep='|', usecols=c, chunksize=60000, dtype=t))
    d = rd('pu2025_csv.zip', 'pu2025.csv', U, {'SSUID': str}); d = d[(d.ESEX == 1) & (d.TAGE >= 15) & (d.WPFINWGT > 0)]
    rw = [f'REPWGT{i}' for i in range(1, 241)]; n = 'rw2025.csv'; z = zipfile.ZipFile(f'{F}/rw2025_csv.zip'); sep = '|' if b'|' in z.open(n).readline() else ','; H = {c: c.upper() for c in pd.read_csv(z.open(n), sep=sep, nrows=0).columns}; N = {'SSUID', 'PNUM', 'MONTHCODE', *rw}
    r = pd.concat(x[x.MONTHCODE == 12] for x in (y.rename(columns=H) for y in pd.read_csv(z.open(n), sep=sep, usecols=[c for c in H if H[c] in N], chunksize=60000, dtype={c: str if H[c] == 'SSUID' else 'float32' for c in H if H[c] in N and H[c] not in ('PNUM', 'MONTHCODE')})))
    d = d.merge(r, on=['SSUID', 'PNUM', 'MONTHCODE'], how='left'); assert d.REPWGT1.notna().all()
    first = np.where(d.EXMAR >= 2, d.EWIDIV1.map({1: 'widowed', 2: 'divorced'}), d.EMS.map({1: 'together', 2: 'together', 3: 'widowed', 4: 'divorced', 5: 'separated', 6: 'never married'}))
    now = d.EMS.map({1: 'husband', 2: 'husband', 3: 'widowed', 4: 'divorced', 5: 'separated', 6: 'never married'}); d = d.assign(first=first, now=now)
    a = d[d.TMAR1_YR.between(1970, 2019) & d['first'].notna()]; out('men_by_year_of_first_marriage_2025.tsv', ['year_of_first_marriage', 'first_marriage', 'weight'], [[int(x), y, f'{w:.3f}'] for x, y, w in zip(a.TMAR1_YR, a['first'], a.WPFINWGT)])
    b = d[d.TAGE.between(55, 64)]; out('net_worth_men_55_to_64_2025.tsv', ['now', 'net_worth', 'weight'], [[y, int(x), f'{w:.3f}'] for x, y, w in zip(b.TNETWORTH, b.now, b.WPFINWGT)])
    R = []
    for s in range(1970, 2020, 5):
        x = a[a.TMAR1_YR.between(s, s + 4)]; f = (x['first'] == 'divorced').to_numpy(float); e, m = rep(lambda w: share(f, w), x.WPFINWGT.to_numpy(), x[rw].to_numpy('f8')); R.append(['first marriage ended in divorce', f'men first married {s} to {s + 4}', 2025, f'{e:.1f}', f'{m:.1f}', len(x)])
    E = {}
    for n in ('husband', 'never married', 'divorced'):
        x = b[b.now == n]; v = x.TNETWORTH.to_numpy('f8'); e, m = rep(lambda w: med(v, w), x.WPFINWGT.to_numpy(), x[rw].to_numpy('f8')); E[n] = (v, x); R.append(['middle net worth, his own share, dollars', f'men 55 to 64, {n}', 2025, f'{e:.0f}', f'{m:.0f}', len(x)])
    i, j = E['divorced'], E['never married']; R0 = [med(i[0], i[1][c].to_numpy('f8')) - med(j[0], j[1][c].to_numpy('f8')) for c in ['WPFINWGT'] + rw]; R.append(['divorced less never married, dollars', 'men 55 to 64', 2025, f'{R0[0]:.0f}', f'{1.645 * (sum((q - R0[0]) ** 2 for q in R0[1:]) / 60) ** .5:.0f}', ''])
    return R
def cps():
    z = zipfile.ZipFile(f'{F}/cps2026.zip'); U = ['PH_SEQ', 'PPPOS', 'A_LINENO', 'PEPAR1', 'PEPAR2', 'A_AGE', 'A_SEX', 'MARSUPWT', 'PEARNVAL', 'A_MARITL']
    p = pd.read_csv(z.open('pppub26.csv'), usecols=U); n = 'asec_csv_repwgt_2026.csv'; h = pd.read_csv(z.open(n), nrows=0).columns; rw = [c for c in h if c.upper().startswith('PWWGT') and c.upper() != 'PWWGT0']; assert len(rw) == 160
    ks = [next(c for c in h if c.upper() == 'H_SEQ'), next(c for c in h if c.upper() == 'PPPOS')]; r = pd.read_csv(z.open(n), dtype={k: 'float32' for k in rw}).rename(columns={ks[0]: 'PH_SEQ', ks[1]: 'PPPOS'}); p = p.merge(r, on=['PH_SEQ', 'PPPOS'], how='left'); assert p[rw[0]].notna().all(); p['w'] = p.MARSUPWT / 100
    R = []; T = []
    for a, b in ((25, 34), (35, 44), (45, 54), (55, 64)):
        for who, k in (('husband', [1, 2]), ('never married', [7]), ('divorced', [5])):
            x = p[(p.A_SEX == 1) & p.A_AGE.between(a, b) & p.A_MARITL.isin(k)]; v = x.PEARNVAL.to_numpy('f8'); e, m = rep(lambda w: med(v, w), x.w.to_numpy(), x[rw].to_numpy('f8')); R.append(['middle pay in 2025, men without pay included, dollars', f'men {a} to {b}, {who}', 2026, f'{e:.0f}', f'{m:.0f}', len(x)])
            g = x.groupby('PEARNVAL').w.sum(); T += [[f'{a} to {b}', who, int(i), f'{w:.2f}'] for i, w in g.items()]
    out('pay_2025_by_age_and_marriage.tsv', ['age', 'who', 'pay', 'men'], T)
    k = p[p.A_AGE < 18].copy(); k = k[(k.PEPAR1 > 0) ^ (k.PEPAR2 > 0)]; k['A_LINENO_P'] = k[['PEPAR1', 'PEPAR2']].max(axis=1); q = p[['PH_SEQ', 'A_LINENO', 'A_SEX', 'A_MARITL']].rename(columns={'A_LINENO': 'A_LINENO_P', 'A_SEX': 'ps', 'A_MARITL': 'pm'}); k = k.merge(q, on=['PH_SEQ', 'A_LINENO_P']); C = []
    for n, m in (('divorced', 5), ('separated', 6), ('never married', 7), ('widowed', 4)):
        x = k[k.pm == m]; f = (x.ps == 2).to_numpy(float); e, g = rep(lambda w: share(f, w), x.w.to_numpy(), x[rw].to_numpy('f8')); R.append(['children with one parent at home who live with the mother', f'parent is {n}', 2026, f'{e:.1f}', f'{g:.1f}', len(x)]); C.append([n, f'{x.w[x.ps == 2].sum():.0f}', f'{x.w[x.ps == 1].sum():.0f}'])
    out('children_with_one_parent_2026.tsv', ['the_parent_is', 'children_with_mother', 'children_with_father'], C)
    return R
def scf():
    with tempfile.TemporaryDirectory() as t:
        p = zipfile.ZipFile(f'{F}/scf2025s.zip').extract('p25i6.dta', t); L = list(pd.io.stata.StataReader(p).variable_labels()); up = {k.lower(): k for k in L}; x = pd.read_stata(p, columns=[up[k] for k in ('y1', 'x8023', 'x103', 'x19')]); x.columns = ['Y1', 'x8023', 'x103', 'x19']
    z = zipfile.ZipFile(f'{F}/scfp2025excel.zip'); d = pd.read_csv(z.open(z.namelist()[0]), usecols=['Y1', 'WGT', 'HHSEX', 'AGE', 'MARRIED', 'NETWORTH']).merge(x, on='Y1'); R = []
    h = d[(d.x8023 == 1) & (((d.HHSEX == 1) & (d.x103 == 2)) | ((d.HHSEX == 2) & (d.x103 == 1)))].copy(); h['a'] = np.where(h.HHSEX == 1, h.AGE, h.x19); h['NETWORTH'] /= 2; s = d[(d.HHSEX == 1) & (d.MARRIED == 2)].assign(a=lambda q: q.AGE)
    for n, x in (('husband, half of the couple', h), ('never married', s[s.x8023 == 6]), ('divorced', s[s.x8023 == 4])):
        x = x[x.a.between(55, 64)]; R.append(['second count: middle net worth, Survey of Consumer Finances, dollars', f'men 55 to 64, {n}', 2025, f"{med(x.NETWORTH.to_numpy('f8'), x.WGT.to_numpy('f8')):.0f}", '', len(x) // 5])
    return R
if __name__ == '__main__':
    with Pool(4) as p: R = [r for q in [p.apply_async(f) for f in (gss, sipp, cps, scf)] for r in q.get()]
    out('estimates_and_margins.tsv', ['what', 'who', 'survey', 'estimate', 'margin_90', 'answers'], R)
