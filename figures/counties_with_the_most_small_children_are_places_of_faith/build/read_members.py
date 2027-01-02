#!/usr/bin/env python3
"""read_members.py 2020_USRC_Group_Detail.xlsx counties_2020_and_2025.tsv.gz OUT.tsv : takes from the U.S. Religion Census workbook (sheet "2020 Group by County") what this page needs and nothing else:
for every county with at least 250,000 people on July 1, 2025 that has members there, the members and their children of all groups together, of Orthodox Judaism, of the Latter-day Saints and of the Catholic Church, and the sum for the country.
Standard library only."""
import csv, gzip, re, sys, zipfile
import xml.etree.ElementTree as E
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z = zipfile.ZipFile(sys.argv[1]); S = [''.join(t.text or '' for t in s.iter(N + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
book = E.fromstring(z.read('xl/workbook.xml')); rid = next(s.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id') for s in book.iter(N + 'sheet') if s.get('name') == '2020 Group by County')
path = next(r.get('Target') for r in E.fromstring(z.read('xl/_rels/workbook.xml.rels')) if r.get('Id') == rid); path = path.lstrip('/') if path.startswith('/') else 'xl/' + path
with gzip.open(sys.argv[2], 'rt', encoding='utf-8') as f: BIG = {r['fips']: r for r in csv.DictReader(f, delimiter='\t') if r['date'] == '2025-07-01' and int(r['people']) >= 250000}
GROUPS = ('Orthodox Judaism', 'Church of Jesus Christ of Latter-day Saints', 'Catholic Church'); M = {}; total = 0; head = None
for _, row in E.iterparse(z.open(path)):
    if row.tag != N + 'row': continue
    v = {}
    for c in row: x = c.find(N + 'v'); v[re.match('[A-Z]+', c.get('r'))[0]] = '' if x is None else S[int(x.text)] if c.get('t') == 's' else x.text
    row.clear()
    if head is None: head = {n: k for k, n in v.items()}; continue
    f = (v.get(head['FIPS']) or '').zfill(5); n = int(float(v.get(head['Adherents']) or 0)); g = v.get(head['Group Name'])
    if not f.isdigit(): continue
    total += n
    if f in BIG: m = M.setdefault(f, {'all': 0}); m['all'] += n; m[g] = n
with open(sys.argv[3], 'w', encoding='utf-8') as o:
    o.write('fips\tcounty\tstate\tall_groups\torthodox_judaism\tlatter_day_saints\tcatholic_church\n')
    for f in sorted(M): o.write('\t'.join([f, BIG[f]['county'], BIG[f]['state'], str(M[f]['all'])] + [str(M[f].get(g, 0)) for g in GROUPS]) + '\n')
    o.write(f'00000\tUnited States, every county\t\t{total}\t\t\t\n')
print(len(M), 'counties,', total, 'members and their children in the country')
