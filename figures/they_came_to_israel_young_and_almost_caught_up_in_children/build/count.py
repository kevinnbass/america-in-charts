#!/usr/bin/env python3
"""Reads the two secular lines off figure 1 of the study, makes the table and checks the numbers of the post (Python 3, Pillow, numpy).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   reads the figure again, compares with the table and the post; exit 1 on any difference"""
import csv, os, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TABLE = 'tables/children_per_woman_by_age_on_arrival.tsv'
GRID = {1.0: 1075.5, 1.5: 882, 2.0: 690, 2.5: 495.5, 3.0: 303.5, 3.5: 111.5}      # the axis: value and its line in the picture
X = [122.5 + i * (1225.5 - 122.5) / 25 for i in range(26)]                          # the 26 marks, born 1950-1954 to 1975-1979
K, C = np.polyfit(list(GRID.values()), list(GRID), 1)
def read():
    """(first birth year, newcomers, Israeli-born): the middle of the black square, and the middle of the yellow line at the same mark"""
    a = np.array(Image.open(f'{ROOT}/sources/figure_1_schifris_okun_2024.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    orange = (r > 200) & (g > 90) & (g < 160) & (b < 110) & (r - b > 110); yellow = (r > 220) & (g > 160) & (b < 90); dark = (r + g + b) < 200
    def line(mask, x):
        out = []
        for side in (-1, 1):
            p = [(d, np.median(np.nonzero(mask[:1100, int(round(x + side * d))])[0])) for d in range(13, 20) if 0 <= int(round(x + side * d)) < a.shape[1] and mask[:1100, int(round(x + side * d))].any()]
            if len(p) > 2: p = np.array(p); out.append(np.polyfit(p[:, 0], p[:, 1], 1)[1])
        return float(np.mean(out))
    rows = []
    for i, x in enumerate(X):
        y0 = int(line(orange, x)); best = {}
        for y in range(y0 - 16, y0 + 17): best[y] = max(dark[y - 8:y + 9, xx - 8:xx + 9].mean() for xx in range(int(x) - 4, int(x) + 5))
        top = max(best.values()); rows.append((1950 + i, K * np.mean([y for y, s in best.items() if s == top]) + C, K * line(yellow, x) + C))
    return rows
def ages(y): return 1990 - (y + 4) - 1, 1991 - y                                    # youngest and oldest possible on arrival
def table(rows):
    t = [['born', 'age_on_arrival_from', 'to', 'about', 'newcomers', 'born_in_israel', 'gap']]
    for y, n, h in rows: t.append([f'{y}-{y + 4}', *ages(y), round(1991 - (y + 2.5) - .01), f'{n:.2f}', f'{h:.2f}', f'{h - n:.2f}'])
    return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def check():
    bad = []; rows = read(); d = {y: (n, h) for y, n, h in rows}
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/{TABLE}', encoding='utf-8') as f: ok('the table is what the figure gives', f.read() == table(rows))
    with open(f'{ROOT}/sources/printed_numbers.tsv', encoding='utf-8') as f: p = [float(q['value']) for q in csv.DictReader(f, delimiter='\t')]
    ok('axis lines read back within 0.005', bool(max(abs(K * v + C - k) for k, v in GRID.items()) < .005))
    one = lambda v: f'{v:.1f}'; a, b = d[1950], d[1970]
    ok('late thirties: newcomers, Israeli-born', (one(a[0]), one(a[1])), ('1.5', '2.6')); ok('late teens: newcomers, Israeli-born', (one(b[0]), one(b[1])), ('2.2', '2.4'))
    ga, gb = a[1] - a[0], b[1] - b[0]; ok('gap, late thirties and late teens', (one(ga), one(gb)), ('1.1', '0.2')); ok('the gap the study prints for the early 1970s', p[3], float(one(gb)))
    ok('part of the change that comes from smaller Israeli-born families, percent, a quarter give or take 5', bool(abs(100 * (a[1] - b[1]) / (ga - gb) - 25) < 5)); ok('newcomers up, Israeli-born down', bool(b[0] > a[0] and b[1] < a[1]))
    ok('ages on arrival of the two groups', (ages(1950), ages(1970)), ((35, 41), (15, 21))); ok('Jewish women in Russia and Ukraine, and in Israel, late 1980s', (one(p[1]), one(p[2])), ('1.5', '2.8'))
    ok('average of all asked: newcomers, Israeli-born', (f'{p[5] / p[4]:.2f}', f'{p[7] / p[6]:.2f}'), ('1.86', '2.44'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    with open(f'{ROOT}/{TABLE}', 'w', encoding='utf-8') as f: f.write(table(read()))
