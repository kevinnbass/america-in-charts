#!/usr/bin/env python3
"""Makes sources/records_grouped.tsv from the Census Bureau's public records (Python 3 alone, a few minutes).
  python3 build/extract.py asecpub26csv.zip [OUTPUT]      address of the zip: sources.tsv
Every person aged 18 or over in the official poverty universe is put into one cell; each line of the output is one cell: how many
records it holds and the sum of their weights, first the full weight, then the bureau's 160 replicate weights for margins of error."""
import csv, io, os, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = ['age', 'work', 'reason', 'school', 'poor_official', 'poor_supplemental']
def cell(r):
    a, h, w, s = (int(r[k]) for k in ('A_AGE', 'HRSWK', 'WKSWORK', 'A_HGA'))
    if int(r['POV_UNIV']) != 1 or a < 18: return None
    assert (h == 0) == (w == 0)
    work = 'none' if w == 0 else 'part_time' if h < 35 else 'full_time_all_year' if w >= 50 else 'full_time_part_of_year'
    school = 'no_diploma' if s < 39 else 'high_school' if s == 39 else 'some_college' if s < 43 else 'college_graduate'
    return ('18-24' if a < 25 else '25-64' if a < 65 else '65+', work, int(r['RSNNOTW']), school, int(int(r['PERLIS']) == 1), int(r['SPM_POOR']))
def main(zf, out):
    z = zipfile.ZipFile(zf); who, cells = {}, {}
    for r in csv.DictReader(io.TextIOWrapper(z.open('pppub26.csv'), 'ascii')):
        c = cell(r)
        if c: who[(int(r['PH_SEQ']), int(r['PPPOS']))] = (c, int(r['MARSUPWT']) / 100)
    rd = csv.reader(io.TextIOWrapper(z.open('asec_csv_repwgt_2026.csv'), 'ascii')); h = [x.lower() for x in next(rd)]
    i, j, at = h.index('h_seq'), h.index('pppos'), [h.index(f'pwwgt{n}') for n in range(161)]; seen = 0
    for r in rd:
        k = (int(r[i]), int(r[j]))
        if k not in who: continue
        c, w = who[k]; v = [float(r[n]) for n in at]; assert abs(v[0] - w) < .02, (k, v[0], w); v[0] = w; seen += 1
        t = cells.setdefault(c, [0] + [0.0] * 161); t[0] += 1
        for n in range(161): t[n + 1] += v[n]
    assert seen == len(who)
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\t'.join(KEY + ['records', 'weight'] + [f'r{n}' for n in range(1, 161)]) + '\n')
        for c in sorted(cells): t = cells[c]; f.write('\t'.join(map(str, c)) + f'\t{t[0]}\t{t[1]:.2f}\t' + '\t'.join(f'{x:.0f}' for x in t[2:]) + '\n')
    print(seen, 'people in', len(cells), 'cells')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else f'{ROOT}/sources/records_grouped.tsv')
