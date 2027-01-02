#!/usr/bin/env python3
"""python3 -IB build/read_line.py fof.pdf [OUT.tsv]
Reads the blue line "Reimbursements (in Millions)" of Exhibit 2.1 (page 14 of the auditor's report, PDF page 22) out of the PDF: its 41 corner points, August 2018 to December 2021,
and the eight ruled lines behind it, $0 to $35 million. Writes them to OUT.tsv, or compares them with sources/reimbursements_line.tsv. Python 3, standard library only."""
import os, re, sys, zlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONTHS = 'January February March April May June July August September October November December'.split()
NUM = r'-?[\d.]+'

def read(pdf):
    with open(pdf, 'rb') as f: b = f.read()
    pages = []
    for m in re.finditer(rb'(?<!end)stream\r?\n', b):
        try: s = zlib.decompressobj().decompress(b[m.end():]).decode('latin1')
        except zlib.error: continue
        lines = list(re.finditer(rf'1 0 0 1 ({NUM}) ({NUM}) cm\s+0\.063 0\.29 0\.722 RG\s[^\n]*\n((?:{NUM} {NUM} [ml]\s+){{41}})S', s))      # the blue line, 41 points
        if lines: pages.append((s, lines))
    (s, (line,)), = pages
    up = float(line[2]); points = [up + float(y) for y in re.findall(rf'{NUM} ({NUM}) [ml]', line[3])]
    ruled = []
    for g in list(re.finditer(rf'1 0 0 1 {NUM} ({NUM}) cm\s+0\.851 G\s[^\n]*\n((?:{NUM} {NUM} [ml]\s+)+)S', s[:line.start()]))[-2:]:      # the two drawings of grey lines just before it
        ruled += [float(g[1]) + float(y) for y in re.findall(rf'{NUM} ({NUM}) m', g[2])]
    ruled.sort(); assert len(points) == 41 and len(ruled) == 8, (len(points), len(ruled))
    out = [['what', 'height_on_the_page']] + [[f'${5 * i} million', f'{y:.2f}'] for i, y in enumerate(ruled)]
    out += [[f'{MONTHS[(7 + i) % 12]} {2018 + (7 + i) // 12}', f'{y:.2f}'] for i, y in enumerate(points)]
    return ''.join('\t'.join(r) + '\n' for r in out)

if __name__ == '__main__':
    if len(sys.argv) not in (2, 3) or sys.argv[1].startswith('-'): sys.exit(__doc__)
    t = read(sys.argv[1])
    if len(sys.argv) == 3:
        with open(sys.argv[2], 'w', encoding='utf-8') as f: f.write(t)
    else:
        with open(f'{ROOT}/sources/reimbursements_line.tsv', encoding='utf-8') as f: same = f.read() == t
        print('the line in the PDF:', 'PASS' if same else 'FAIL, other points than in sources/reimbursements_line.tsv'); sys.exit(not same)
