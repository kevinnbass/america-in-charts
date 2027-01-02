#!/usr/bin/env python3
"""read_census.py cc-est2025-agesex-all.csv OUT.tsv.gz : takes from the Census Bureau's county file what this page needs: every county on April 1, 2020 (the bureau's YEAR 1) and on July 1, 2025 (YEAR 7)."""
import csv, gzip, sys
AGES = '04 59 1014 1519 2024 2529 3034 3539 4044 4549 5054 5559 6064 6569 7074 7579 8084 85PLUS'.split(); n = 0
with open(sys.argv[1], encoding='latin-1', newline='') as f, gzip.GzipFile(sys.argv[2], 'wb', mtime=0) as o:
    o.write(('\t'.join(['date', 'fips', 'county', 'state', 'people', 'under_5', 'under_18', 'aged_65_plus', 'median_age'] + ['age_' + a for a in AGES]) + '\n').encode())
    for r in csv.DictReader(f):
        if r['YEAR'] not in ('1', '7'): continue
        young = int(r['UNDER5_TOT']) + int(r['AGE513_TOT']) + int(r['AGE1417_TOT']); assert young == int(r['POPESTIMATE']) - int(r['AGE18PLUS_TOT']); n += 1
        o.write(('\t'.join(['2020-04-01' if r['YEAR'] == '1' else '2025-07-01', r['STATE'] + r['COUNTY'], r['CTYNAME'], r['STNAME'], r['POPESTIMATE'], r['UNDER5_TOT'], str(young), r['AGE65PLUS_TOT'], r['MEDIAN_AGE_TOT']] + [r[f'AGE{a}_TOT'] for a in AGES]) + '\n').encode())
print(n, 'rows')
