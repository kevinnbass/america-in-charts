#!/usr/bin/env python3
"""Takes the rows out of the four official IPEDS files (Python 3 alone): python3 build/extract.py FOLDER_WITH_THE_FOUR_ZIPS > sources/colleges.tsv"""
import csv, io, os, sys, zipfile
def load(name, keep=None):
    z = zipfile.ZipFile(os.path.join(sys.argv[1], name)); n = [x for x in z.namelist() if x.lower().endswith('.csv')]; assert len(n) == 1, n
    rows = csv.reader(io.StringIO(z.read(n[0]).decode('utf-8-sig', 'replace'))); head = [c.strip().upper() for c in next(rows)]; out = {}
    for r in rows:
        d = dict(zip(head, (c.strip() for c in r)))
        if keep is None or d[keep[0]] == keep[1]: assert d['UNITID'] not in out; out[d['UNITID']] = d
    return out
ic, price, head, size = load('IC2024.zip'), load('IC2023_AY.zip'), load('HD2024.zip'), load('EFFY2024.zip', ('EFFYLEV', '2'))
print('unitid\tsector\tundergraduates_2023_24\tdisab\tdisabpct\ttuition2\tfee2')
for u in sorted(ic, key=int):
    if u in head and u in size and head[u]['SECTOR'] in ('1', '2', '4') and int(size[u]['EFYTOTLT'] or 0) >= 500:
        p = price.get(u, {}); print(u, head[u]['SECTOR'], size[u]['EFYTOTLT'], ic[u]['DISAB'], ic[u]['DISABPCT'], p.get('TUITION2', ''), p.get('FEE2', ''), sep='\t')
