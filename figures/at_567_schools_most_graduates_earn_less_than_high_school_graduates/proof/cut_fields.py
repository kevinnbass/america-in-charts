#!/usr/bin/env python3
"""cut_fields.py RAW.zip OUT.csv.xz : from the Education Department's archive College_Scorecard_Raw_Data_11022026.zip (561 MB, address in ../sources.tsv),
file Most-Recent-Cohorts-Field-of-Study.csv: the seven columns that say how many awards each school gave in each field, unchanged, for every row with an award in either year."""
import csv, io, lzma, sys, zipfile
K = ['UNITID', 'OPEID6', 'CIPCODE', 'CIPDESC', 'CREDLEV', 'IPEDSCOUNT1', 'IPEDSCOUNT2']
def n(x):
    try: return float(x)
    except ValueError: return 0
with zipfile.ZipFile(sys.argv[1]) as z, lzma.open(sys.argv[2], 'wt', encoding='utf-8', newline='', preset=9) as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(K)
    for r in csv.DictReader(io.TextIOWrapper(z.open('Most-Recent-Cohorts-Field-of-Study.csv'), encoding='utf-8-sig', newline='')):
        if n(r['IPEDSCOUNT1']) or n(r['IPEDSCOUNT2']): w.writerow([r[k] for k in K])
