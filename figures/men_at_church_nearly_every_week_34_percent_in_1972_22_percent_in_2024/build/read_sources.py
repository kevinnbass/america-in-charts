#!/usr/bin/env python3
"""Makes sources/*.tsv from the official file (address: sources.tsv). Needs numpy.
  python3 build/read_sources.py gss7224_r3a.dta
Counts men and women by survey year, age and how often they go to religious services (ATTEND), weighted with WTSSPS."""
import mmap, os, re, struct, sys
import numpy as np
S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources')
def load(fn, want):
    f = open(fn, 'rb'); m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); assert b'<release>118<' in m[:200] and b'LSF' in m[:200]
    k = struct.unpack('<H', m[m.find(b'<K>') + 3:][:2])[0]; n = struct.unpack('<Q', m[m.find(b'<N>') + 3:][:8])[0]; i = m.find(b'<map>') + 5; p = struct.unpack('<14Q', m[i:i + 112])
    ty = np.frombuffer(m, '<u2', k, p[2] + 16); q = p[3] + 10; names = [m[q + 129 * j:q + 129 * j + 129].split(b'\0')[0].decode() for j in range(k)]
    W = {65526: (8, 'f8'), 65527: (4, 'f4'), 65528: (4, 'i4'), 65529: (2, 'i2'), 65530: (1, 'i1'), 32768: (8, 'i8')}; wid = [W[t][0] if t in W else int(t) for t in map(int, ty)]; off = np.concatenate([[0], np.cumsum(wid)])
    raw = np.frombuffer(m, 'u1', n * int(off[-1]), p[9] + 6).reshape(n, -1); out = {}
    for v in want: j = names.index(v); out[v] = raw[:, off[j]:off[j] + wid[j]].copy().view('<' + W[int(ty[j])][1])[:, 0]
    return out
def write(name, head, rows):
    with open(f'{S}/{name}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(map(str, r)) for r in [head] + rows) + '\n')
if __name__ == '__main__':
    d = load(sys.argv[1], ['year', 'attend', 'sex', 'age', 'marital', 'wtssps', 'wtssnrps', 'vstrat', 'vpsu']); y, a, s, g, w = (d[k] for k in ('year', 'attend', 'sex', 'age', 'wtssps'))
    grp = np.where(g < 30, '18 to 29', np.where(g < 35, '30 to 34', np.where(g < 90, '35 and older', 'no answer'))); sex = {1: 'men', 2: 'women'}; rows = []
    for Y in np.unique(y):
        for c, n in sex.items():
            for G in ('18 to 29', '30 to 34', '35 and older', 'no answer'):
                for A in range(9):
                    m = (y == Y) & (s == c) & (grp == G) & (a == A)
                    if m.any(): rows.append([Y, n, G, A, int(m.sum()), f'{w[m].sum():.4f}'])
    write('gss_attendance_counts.tsv', ['year', 'sex', 'age', 'attend_code', 'people_asked', 'weighted_people'], rows)
    rows = []
    for Y in (1972, 2024):
        for n, q in (('married', d['marital'] == 1), ('not married', (d['marital'] > 1) & (d['marital'] < 6))):
            m = (y == Y) & (s == 1) & q & (a < 9); rows.append([Y, n, int(m.sum()), f'{w[m].sum():.4f}', f'{w[m & (a > 5)].sum():.4f}'])
    write('gss_men_by_marriage.tsv', ['year', 'men', 'people_asked', 'weighted_people', 'weighted_every_week_or_nearly'], rows)
    wn = d['wtssnrps']; rows = []
    for Y in (2018, 2021, 2022, 2024):
        for n, q in (('men', s == 1), ('women', s == 2), ('men under 35', (s == 1) & (g < 35))):
            i = np.where((y == Y) & q & (a < 9))[0]; W = w[i]; x = (a[i] > 5).astype(float); p = (W * x).sum() / W.sum(); z = W * (x - p) / W.sum(); v = 0
            for t in np.unique(d['vstrat'][i]):
                u = d['vpsu'][i][d['vstrat'][i] == t]; r = z[d['vstrat'][i] == t]; c = np.array([r[u == b].sum() for b in np.unique(u)])
                if len(c) > 1: v += len(c) / (len(c) - 1) * ((c - c.mean()) ** 2).sum()
            rows.append([Y, n, len(i), f'{100 * p:.1f}', f'{196 * v ** .5:.1f}', f'{100 * (wn[i] * x).sum() / wn[i].sum():.1f}'])
    write('gss_margins_and_second_weight.tsv', ['year', 'who', 'people_asked', 'every_week_or_nearly_percent', 'margin_points_95', 'percent_with_weight_WTSSNRPS'], rows)
