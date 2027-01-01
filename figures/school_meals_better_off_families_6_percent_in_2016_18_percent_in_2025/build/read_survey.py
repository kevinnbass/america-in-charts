#!/usr/bin/env python3
"""Reads the official Stata files of the National Survey of Children's Health and writes the two small files that count.py uses.
  python3 build/read_survey.py FOLDER     FOLDER holds 16.zip to 25.zip, the ten official files named in sources.tsv (needs numpy)
sources/survey_sums_2016_2025.tsv: for every year, income version, income group, age and answer: children asked and sum of their weights.
sources/standard_errors.tsv: sampling error of the shares (state by stratum, children outside the group kept in the design, six income versions combined)."""
import os, re, struct, sys, zipfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIND = {65526: '<f8', 65527: '<f4', 65528: '<i4', 65529: '<i2', 65530: 'i1'}
GROUPS = (('under_100', 0, 99), ('100_to_199', 100, 199), ('200_to_399', 200, 399), ('400_or_more', 400, 400))
def table(folder, year):
    with zipfile.ZipFile(f'{folder}/{year % 100}.zip') as z: b = z.read(f'nsch_{year}e_topical.dta')
    assert re.match(rb'<stata_dta><header><release>11[78]</release><byteorder>LSF</byteorder>', b)
    at = b.index(b'<map>') + 5; m = struct.unpack('<14Q', b[at:at + 112])   # the file's own list of where each part begins
    k = struct.unpack('<H', b[b.index(b'<K>') + 3:][:2])[0]; p = b.index(b'<N>') + 3; n = int.from_bytes(b[p:b.index(b'</N>')], 'little')
    t = struct.unpack(f'<{k}H', b[m[2] + 16:][:2 * k]); s = m[3] + 10; w = (m[4] - m[3] - 21) // k
    names = [b[s + i * w:s + (i + 1) * w].split(b'\0')[0].decode().lower() for i in range(k)]
    d = np.dtype([(a, KIND.get(c, f'S{c}')) for a, c in zip(names, t)]); assert b[m[9]:m[9] + 6] == b'<data>' and m[9] + 6 + n * d.itemsize + 7 == m[10]
    return np.frombuffer(b, d, n, m[9] + 6)
def main(folder):
    out, err = ['year\tincome_version\tincome_percent_of_poverty_line\tage\tanswer\tchildren_asked\tsum_of_weights'], ['year\tincome_percent_of_poverty_line\tstandard_error_points']
    for year in range(2016, 2026):
        q = table(folder, year); age, a, w = q['sc_age_years'].astype(int), q['k11q62'].astype(int), q['fwc'].astype(float)
        assert len(np.unique(q['hhid'])) == len(q) and np.isfinite(w).all() and w.min() > 0
        code = np.where(a == 1, 0, np.where(a == 2, 1, 2)); kids = (age >= 6) & (age <= 17); inc = [q[f'fpl_i{v}'].astype(int) for v in range(1, 7)]
        st = np.unique(np.char.add(np.char.add(q['fipsst'].astype(str), '/'), q['stratum'].astype(str)), return_inverse=True)[1]; nh = np.bincount(st)
        for v, f in enumerate(inc, 1):
            assert f.min() >= 0 and f.max() == 400
            for g, lo, hi in GROUPS:
                e = kids & (f >= lo) & (f <= hi)
                cell = (age[e] - 6) * 3 + code[e]; c, s = np.bincount(cell, minlength=36), np.bincount(cell, w[e], 36)
                out += [f"{year}\t{v}\t{g}\t{6 + i // 3}\t{('yes', 'no', 'no_answer')[i % 3]}\t{c[i]}\t{s[i]:.4f}" for i in range(36)]
        for g, lo, hi in (GROUPS[0], GROUPS[3]):
            share, var = [], []
            for f in inc:
                e = kids & (f >= lo) & (f <= hi) & (code < 2); W = w[e].sum(); r = w[e & (code == 0)].sum() / W
                z = np.where(e, w * ((code == 0) - r) / W, 0); h1, h2 = np.bincount(st, z), np.bincount(st, z * z); var.append(((nh * h2 - h1 ** 2) / (nh - 1)).sum()); share.append(r)
            err.append(f'{year}\t{g}\t{100 * (np.mean(var) + 7 / 6 * np.var(share, ddof=1)) ** .5:.4f}')
        print(year, len(q), 'children read', flush=True)
    for n, x in (('survey_sums_2016_2025.tsv', out), ('standard_errors.tsv', err)):
        with open(f'{ROOT}/sources/{n}', 'w', encoding='utf-8') as f: f.write('\n'.join(x) + '\n')
if __name__ == '__main__': main(sys.argv[1])
