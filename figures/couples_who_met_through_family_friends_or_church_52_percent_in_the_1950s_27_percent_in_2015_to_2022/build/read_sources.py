#!/usr/bin/env python3
"""Makes sources/*.tsv from Stanford's public files (addresses: sources.tsv). Needs numpy.
  python3 build/read_sources.py HCMST_ver_3.04.dta HCMST_2017_to_2022_small_public_version_2.2.dta
One row of a survey is a person who told how they met their current or latest partner. Every survey's weights are set to a mean of 1, as the newer file has them."""
import os, struct, sys
import numpy as np
S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources')
def build(m, names, kinds, wid, n, start):
    off = np.r_[0, np.cumsum(wid)]; raw = np.frombuffer(m, 'u1', n * int(off[-1]), start).reshape(n, -1); out = {}; top = {'i1': 100, 'i2': 32740, 'i4': 2147483620, 'f4': 1.7e38, 'f8': 8.9e307}
    for j, v in enumerate(names):
        if kinds[j] in top: y = raw[:, off[j]:off[j] + wid[j]].copy().view('<' + kinds[j])[:, 0].astype(float); y[y > top[kinds[j]]] = np.nan; out[v] = y
    return out
def new_stata(fn):
    m = open(fn, 'rb').read(); assert b'<release>118<' in m[:200] and b'LSF' in m[:200]; at = lambda t: m.find(t) + len(t)
    k = struct.unpack('<H', m[at(b'<K>'):][:2])[0]; n = struct.unpack('<Q', m[at(b'<N>'):][:8])[0]; i = at(b'<map>'); p = struct.unpack('<14Q', m[i:i + 112]); ty = [int(t) for t in np.frombuffer(m, '<u2', k, p[2] + 16)]
    q = p[3] + 10; names = [m[q + 129 * j:q + 129 * j + 129].split(b'\0')[0].decode() for j in range(k)]; W = {65526: (8, 'f8'), 65527: (4, 'f4'), 65528: (4, 'i4'), 65529: (2, 'i2'), 65530: (1, 'i1'), 32768: (8, None)}
    return build(m, names, [W.get(t, (0, None))[1] for t in ty], [W[t][0] if t in W else t for t in ty], n, p[9] + 6)
def old_stata(fn):
    m = open(fn, 'rb').read(); assert m[0] == 114 and m[1] == 2; k = struct.unpack('<H', m[4:6])[0]; n = struct.unpack('<i', m[6:10])[0]; o = 109; ty = list(m[o:o + k]); o += k
    names = [m[o + 33 * j:o + 33 * j + 33].split(b'\0')[0].decode() for j in range(k)]; o += 33 * k + 2 * (k + 1) + 49 * k + 33 * k + 81 * k
    while True:
        t = m[o]; l = struct.unpack('<i', m[o + 1:o + 5])[0]; o += 5
        if t == 0 and l == 0: break
        o += l
    W = {251: (1, 'i1'), 252: (2, 'i2'), 253: (4, 'i4'), 254: (4, 'f4'), 255: (8, 'f8')}; return build(m, names, [W.get(t, (0, None))[1] for t in ty], [W[t][0] if t in W else t for t in ty], n, o)
PER = [('1940s', 1940, 1949), ('1950s', 1950, 1959), ('1960s', 1960, 1969), ('1970s', 1970, 1979), ('1980s', 1980, 1989), ('1990s', 1990, 1999), ('2000s', 2000, 2009), ('2010 to 2014', 2010, 2014), ('2015 to 2022', 2015, 2022)]
WAYS = ['family', 'friends', 'church', 'school', 'college', 'coworkers', 'neighbors', 'bar_or_restaurant', 'online']
def rows(a, b):
    def side(d, pre, *w): return (sum(d[f'{pre}{s}_{x}'] for s in 'RP' for x in w) > 0) * 1.
    out = []; n = np.nan
    def add(survey, d, pre, year, w, same, age, now, who):
        old = survey == 2009; f = d[pre + 'R_friend']
        c = [side(d, pre, 'family'), side(d, pre, 'friend'), d[pre + 'church'], d[pre + 'school'], d[pre + 'college'], side(d, pre, 'cowork'), side(d, pre, 'neighbor'), d[pre + 'bar_restaurant'], d[pre + 'met_online']]
        ok = np.isfinite(f) & np.isfinite(year) & np.isfinite(w); out.append(np.column_stack([np.full(len(f), survey), who, year, w, same, age, now] + c)[ok])
    w = a['weight2'] / np.nanmean(a['weight2']); y = a['how_long_ago_first_met']; add(2009, a, 'q24_', 2009 - y, w, a['same_sex_couple'], a['ppage'] - y, np.ones(len(y)), np.arange(len(y)))
    i = 10000 + np.arange(len(b['w1_ppage'])); add(2017, b, 'w1_q24_', b['w1_q21a_year'], b['w1_weight_combo'], b['w1_same_sex_couple'], b['w1_age_when_met'], (b['w1_partnership_status'] < 3) * 1., i)
    for s, k, yr, ws in ((2020, 'w2', 'w2_q21a_year', 'w2_combo_weight'), (2022, 'w3', 'w3_Q21A_year', 'w3_combo_weight')): add(s, b, k + '_q24_', b[yr], b[ws], b[k + '_same_sex_couple'], b['w1_ppage'] - (2017 - b[yr]), np.ones(len(i)), i)
    return np.concatenate(out)
def write(name, head, rs):
    with open(f'{S}/{name}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(map(str, r)) for r in [head] + rs) + '\n')
if __name__ == '__main__':
    d = rows(old_stata(sys.argv[1]), new_stata(sys.argv[2])); sv, who, y, w, same, age, now = d[:, :7].T; c = d[:, 7:]; three = (c[:, :3].sum(1) > 0) * 1.; x = np.column_stack([three, c]); rng = np.random.default_rng(1)
    print('stories', len(d), 'people', len(np.unique(who)))
    out = []
    for s in (2009, 2017, 2020, 2022):
        for n, l, h in PER:
            for g, q in (('before 30', age < 30), ('at 30 or later', age >= 30)):
                m = (sv == s) & (y >= l) & (y <= h) & q
                if m.any(): out.append([s, n, g, int(m.sum()), f'{w[m].sum():.5f}'] + [f'{v:.5f}' for v in w[m] @ x[m]])
    write('stories_by_survey_period_and_age.tsv', ['survey', 'years_they_met', 'person_met_partner', 'people', 'weighted_people', 'family_friends_or_church'] + WAYS, out)
    out = []
    for g, q in (('all', y > 0), ('before 30', age < 30)):
        for n, l, h in PER:
            i = np.where((y >= l) & (y <= h) & q)[0]; r = rng.integers(0, len(i), (4000, len(i))); W = w[i][r]
            for k, nm in ((0, 'family, friends or church'), (1, 'family'), (2, 'friends'), (9, 'online')): lo, hi = np.percentile(100 * (W * x[i, k][r]).sum(1) / W.sum(1), [2.5, 97.5]); out.append([g, n, nm, f'{lo:.1f}', f'{hi:.1f}'])
    write('margins_95_percent.tsv', ['person_met_partner', 'years_they_met', 'way', 'from_percent', 'to_percent'], out)
    out = []
    for nm, q, ww in (('man and woman only', same == 0, w), ('partner of today only', now == 1, w), ('no weights', y > 0, np.ones(len(w)))):
        for n, l, h in PER: m = (y >= l) & (y <= h) & q; out.append([nm, n, int(m.sum())] + [f'{100 * v:.1f}' for v in (ww[m] @ x[m][:, [0, 1, 2, 9]]) / ww[m].sum()])
    write('other_ways_to_count.tsv', ['count', 'years_they_met', 'people', 'family_friends_or_church_percent', 'family_percent', 'friends_percent', 'online_percent'], out)
