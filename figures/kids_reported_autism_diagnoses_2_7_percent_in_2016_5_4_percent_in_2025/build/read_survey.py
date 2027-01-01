#!/usr/bin/env python3
"""Adds up the answers of one official survey file, so that they fit on this page.
  python3 -I build/read_survey.py ZIP YEAR OUTFOLDER    (needs numpy; ZIP is the Census Bureau's Stata file of that year, addresses in sources.tsv)
writes OUTFOLDER/answers_YEAR.tsv (every age, sex and answer: children asked and the sum of their weights)
and OUTFOLDER/strata_YEAR.tsv (the same by sampling stratum with the sum of the squared weights, for the sampling error)."""
import sys, zipfile
import numpy as np
KINDS = {65526: '<f8', 65527: '<f4', 65528: '<i4', 65529: '<i2', 65530: 'i1'}
def table(path):
    """the data block of a Stata file of release 117 or 118, as a numpy table"""
    with zipfile.ZipFile(path) as z: b = z.read(next(n for n in z.namelist() if n.endswith('_topical.dta')))
    release = int(b[b.index(b'<release>') + 9:][:3]); wide, name = {117: (4, 33), 118: (8, 129)}[release]
    assert b[b.index(b'<byteorder>') + 11:][:3] == b'LSF'
    k = int.from_bytes(b[b.index(b'<K>') + 3:][:2], 'little'); n = int.from_bytes(b[b.index(b'<N>') + 3:][:wide], 'little')
    at = b.index(b'<variable_types>') + 16; kinds = np.frombuffer(b, '<u2', k, at)
    at = b.index(b'<varnames>') + 10; names = [b[at + i * name:at + (i + 1) * name].split(b'\0')[0].decode().lower() for i in range(k)]
    row = np.dtype([(v, KINDS.get(int(t), f'S{t}')) for v, t in zip(names, kinds)]); at = b.index(b'<data>') + 6
    assert b[at + n * row.itemsize:][:7] == b'</data>'
    return np.frombuffer(b, row, n, at)
def answer(a): return np.where(a == 1, 'yes', np.where(a == 2, 'no', 'none'))
def main(path, year, out):
    t = table(path); w = t['fwc'].astype('f8'); told, now = answer(t['k2q35a']), answer(t['k2q35b']); sex = np.where(t['sc_sex'] == 1, 'boy', 'girl'); age = t['sc_age_years'].astype(int)
    assert set(np.unique(t['sc_sex'])) == {1, 2} and age.min() == 0 and age.max() == 17 and w.min() > 0 and len(np.unique(t['hhid'])) == len(t)
    def groups(keys, squares):
        g = {}
        for *k, x in zip(*(c.tolist() for c in keys), w.tolist()): g.setdefault(tuple(k), []).append(x)
        return [[year, *k, len(v), f'{sum(v):.6f}', *([f'{sum(x * x for x in v):.4f}'] if squares else [])] for k, v in sorted(g.items())]
    def write(n, head, rows):
        with open(f'{out}/{n}_{year}.tsv', 'w') as f: f.writelines('\t'.join(map(str, r)) + '\n' for r in [head, *rows])
    write('answers', ['year', 'age', 'sex', 'ever_told_autism', 'has_it_now', 'children_asked', 'sum_of_weights'], groups((age, sex, told, now), False))
    stratum = np.array([f'{int(a)}-{s.decode().strip(chr(0)) if isinstance(s, bytes) else s}' for a, s in zip(t['fipsst'].tolist(), t['stratum'].tolist())]); who = np.where(age < 3, 'under_3', told)
    write('strata', ['year', 'state_and_stratum', 'sex', 'ever_told_autism', 'children_asked', 'sum_of_weights', 'sum_of_squared_weights'], groups((stratum, np.where(age < 3, 'any', sex), who), True))
if __name__ == '__main__': main(*sys.argv[1:4])
