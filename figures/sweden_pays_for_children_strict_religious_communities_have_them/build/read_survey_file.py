#!/usr/bin/env python3
"""Takes the women of this page out of the public General Social Survey file (Stata format).
  python3 build/read_survey_file.py GSS_FILE.dta      writes three small files into sources/
Needs numpy. The file: https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip (release 3a, July 2026)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = sys.argv[1]; raw = np.memmap(path, dtype='u1', mode='r'); head = raw[:2000].tobytes()
cols = int.from_bytes(head[head.index(b'<K>') + 3:][:2], 'little'); rows = int.from_bytes(head[head.index(b'<N>') + 3:][:8], 'little')
place = [int(x) for x in np.frombuffer(head[head.index(b'<map>') + 5:][:112], '<u8')]
types = np.frombuffer(raw[place[2] + 16:place[2] + 16 + 2 * cols].tobytes(), '<u2'); text = raw[place[3] + 10:place[3] + 10 + 129 * cols].tobytes()
names = [text[129 * i:129 * i + 129].split(b'\0')[0].decode() for i in range(cols)]
KIND = {65526: '<f8', 65527: '<f4', 65528: '<i4', 65529: '<i2', 65530: 'i1'}; BLANK = {'i1': 101, '<i2': 32741, '<i4': 2147483621, '<f4': 1e35, '<f8': 1e300}
data = np.memmap(path, dtype=np.dtype([(n, KIND.get(int(t), 'V%d' % t)) for n, t in zip(names, types)]), mode='r', offset=place[9] + 6, shape=(rows,))
def column(n):
    """numbers of one column; no answer = nan"""
    v = np.array(data[n]); k = KIND[int(types[names.index(n)])]; f = v.astype(float); f[v >= BLANK[k]] = np.nan; return f
year, stratum, unit, weight, sex, age, children, faith, denom, other, tradition = (column(n) for n in 'year vstrat vpsu wtssps sex age childs relig denom other reltrad'.split())
whole = lambda x: '' if np.isnan(x) else str(int(x))
def write(name, header, lines):
    with open(f'{HERE}/sources/{name}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(l) for l in [header] + lines) + '\n')
def women(name, mask, column_name, group):
    write(name, ['year', 'stratum', 'unit', 'weight', 'age', 'children_born', column_name], [[whole(year[i]), whole(stratum[i]), whole(unit[i]), repr(float(weight[i])), whole(age[i]), whole(children[i]), 'yes' if group[i] else 'no'] for i in np.flatnonzero(mask)])
base = (sex == 2) & (children >= 0) & (children <= 8)
# evangelical = the survey's own grouping of churches (RELTRAD 1); the others are all women it can group
women('women_40_to_49_in_2021_2022_2024.tsv', base & (age >= 40) & (age <= 49) & np.isin(year, [2021, 2022, 2024]) & ~np.isnan(tradition), 'evangelical', tradition == 1)
# Mormon = their own answer (OTHER 60 or 64); out: no answer on religion, and "other denomination" without a name; the detail ends in 2022
mormon = np.isin(other, [60, 64]); known = mormon | (~np.isnan(faith) & ((denom != 6) | (other < 1000)))
women('women_40_to_59_in_1972_to_2022.tsv', base & (age >= 40) & (age <= 59) & (year <= 2022) & known, 'mormon', mormon)
# how many sampling units each stratum has in the whole survey: needed for the margins
ok = ~np.isnan(stratum) & ~np.isnan(unit); u = np.unique(np.stack([year[ok], stratum[ok], unit[ok]], 1), axis=0); s, n = np.unique(u[:, :2], axis=0, return_counts=True)
write('sampling_units_per_stratum.tsv', ['year', 'stratum', 'units'], [[str(int(a)), str(int(b)), str(int(c))] for (a, b), c in zip(s, n)])
