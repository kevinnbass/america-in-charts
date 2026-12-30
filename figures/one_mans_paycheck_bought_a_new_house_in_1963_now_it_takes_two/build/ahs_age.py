"""Median age of recent first-time buyers, American Housing Survey national public file.
python3 -I ahs_age.py YEAR FILE.csv   prints one tab row per definition. Recent = moved in/bought in the survey year or the two years before."""
import csv, sys, collections
yr, f = int(sys.argv[1]), sys.argv[2]
def c(x):
    x = x.strip().strip("'").strip()
    try: return float(x)
    except ValueError: return None
def wmed(v):
    v.sort(); T = sum(w for _, w in v); s = 0
    for i, (a, w) in enumerate(v):
        s += w
        if s >= T / 2: return a
h = csv.reader(open(f, newline='', encoding='latin1')); H = {k.strip("'\" "): i for i, k in enumerate(next(h))}
if yr <= 1995: A, M, W, F = 'AGE1', 'MOVE1', 'WEIGHT', 'FRSTHO'
elif yr <= 2013: A, M, W, F = 'HHAGE', 'HHMOVE', 'WGT90GEO', 'FRSTHO'
else: A, M, W, F = 'HHAGE', 'HHMOVE', 'WEIGHT', 'FIRSTHOME'
FIRST = 1 if yr >= 2015 else 2  # see the value labels: the old files code 2 = first home
seen = collections.Counter(); rec = []; ownall = []; mv = collections.Counter()
for r in h:
    ten, fh, a, m, w = (c(r[H[k]]) for k in ('TENURE', F, A, M, W))
    if ten != 1: continue
    seen[fh] += 1
    if m is not None: mv[m] += 1
    if m is not None and m < 100: m += 1900
    if a is None or a < 15 or not w or m is None: continue
    if yr - 2 <= m <= yr:
        ownall.append((a, w))
        if fh == FIRST: rec.append((a, w))
print(yr, 'flag', dict(seen), 'last move years', sorted(mv.items(), key=lambda t: -t[0])[:5], sep='\t')
T = sum(w for _, w in rec)
print(yr, 'first-time', 'n', len(rec), 'median age', wmed(rec), 'under 30 %', round(100 * sum(w for a, w in rec if a < 30) / T, 1), '40+ %', round(100 * sum(w for a, w in rec if a >= 40) / T, 1), 'all recent owners', len(ownall), wmed(ownall), sep='\t')
