"""Degrees 2024 again, straight from the raw files, leaving out the territories by their letters and not by their numbers.
python3 build/second_count.py FOLDER     FOLDER holds C2024_A.zip and HD2024.zip (addresses: sources.tsv)"""
import collections, csv, io, sys, zipfile
def rd(n):
    z = zipfile.ZipFile(f'{sys.argv[1]}/{n}'); m = sorted(z.namelist(), key=lambda q: 'rv' in q.lower())[-1]
    return csv.DictReader(io.StringIO(z.read(m).decode('utf-8-sig', 'replace')))
OUT = ('PR', 'GU', 'VI', 'AS', 'MP', 'FM', 'MH', 'PW')
st = {r['UNITID']: r['STABBR'] for r in rd('HD2024.zip')}; d = collections.Counter()
for r in rd('C2024_A.zip'):
    if r['MAJORNUM'].strip() == '1' and r['AWLEVEL'].strip() == '18' and st[r['UNITID']] not in OUT:
        for k, c in (('m', 'CTOTALM'), ('w', 'CTOTALW')): d[r['CIPCODE'].strip(), k] += int(r[c] or 0)
bad = 0
for c, n, want in (('22.0101', 'law', (16990, 22039)), ('51.1201', 'medicine M.D.', (9461, 10900)), ('51.1202', 'medicine D.O.', (4049, 4416)), ('51.0401', 'dentistry', (3055, 3800))):
    v = d[c, 'm'], d[c, 'w']; bad += v != want; print(n, *v, f'{100 * v[1] / sum(v):.2f}%', 'SAME' if v == want else 'DIFFERENT')
sys.exit(1 if bad else 0)
