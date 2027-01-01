#!/usr/bin/env python3
"""Makes sources/gss_*.tsv from the official file (address: sources.tsv). Needs numpy.
  python3 build/read_sources.py gss7224_r3a.dta
Counts men and women by survey year, age, the kind of place they lived in at 16 and whether they go hunting (HUNT), weighted with WTSSPS."""
import mmap, os, struct, sys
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
    d = load(sys.argv[1], ['year', 'hunt', 'sex', 'age', 'res16', 'wtssps', 'wtssnrps', 'vstrat', 'vpsu']); y, h, s, g, r, w = (d[k] for k in ('year', 'hunt', 'sex', 'age', 'res16', 'wtssps'))
    ag = np.where(g < 35, '18 to 34', np.where(g < 55, '35 to 54', np.where(g < 90, '55 and older', 'no answer'))); pl = np.select([(r == 1) | (r == 2), r == 3, (r >= 4) & (r <= 6)], ['open country or farm', 'town under 50,000', 'city of 50,000 or more, or suburb'], 'no answer')
    v = (h >= 1) & (h <= 4); yes = (h == 1) | (h == 3); sex = {1: 'men', 2: 'women'}; rows = []
    for Y in np.unique(y[v]):
        for c, n in sex.items():
            for A in ('18 to 34', '35 to 54', '55 and older', 'no answer'):
                for P in ('open country or farm', 'town under 50,000', 'city of 50,000 or more, or suburb', 'no answer'):
                    m = v & (y == Y) & (s == c) & (ag == A) & (pl == P)
                    if m.any(): rows.append([Y, n, A, P, int(m.sum()), f'{w[m].sum():.4f}', int((m & yes).sum()), f'{w[m & yes].sum():.4f}'])
    write('gss_hunting_counts.tsv', ['year', 'sex', 'age', 'place_at_16', 'people_asked', 'weighted_people', 'go_hunting', 'weighted_go_hunting'], rows)
    wn = d['wtssnrps']; rows = []
    for Y in (1977, 2018, 2021, 2022, 2024):
        for n, q in (('men', s == 1), ('men under 35', (s == 1) & (g < 35)), ('men 55 and older', (s == 1) & (g >= 55) & (g < 90)), ('women', s == 2)):
            i = np.where(v & (y == Y) & q)[0]; W = w[i]; x = yes[i].astype(float); p = (W * x).sum() / W.sum(); z = W * (x - p) / W.sum(); V = 0
            for t in np.unique(d['vstrat'][i]):
                u = d['vpsu'][i][d['vstrat'][i] == t]; e = z[d['vstrat'][i] == t]; c = np.array([e[u == b].sum() for b in np.unique(u)])
                if len(c) > 1: V += len(c) / (len(c) - 1) * ((c - c.mean()) ** 2).sum()
            rows.append([Y, n, len(i), f'{100 * p:.1f}', f'{196 * V ** .5:.1f}', f'{100 * (wn[i] * x).sum() / wn[i].sum():.1f}' if Y >= 2004 else ''])
    write('gss_margins_and_second_weight.tsv', ['year', 'who', 'people_asked', 'go_hunting_percent', 'margin_points_95', 'percent_with_weight_WTSSNRPS'], rows)
