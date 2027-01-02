#!/usr/bin/env python3
"""Counts the two groups of children in San Francisco in February 2021 and the days between the dates (Python 3, nothing else needed).

Reads sources/counts.tsv and sources/dates.tsv and writes the tables.
--check counts again and stops if one character of a table differs."""
import csv, os, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SQUARE = 200  # children for one square on the card

def read(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))

def count():
    C = read('counts.tsv'); total = sum(int(r['children']) for r in C); schools = sum(int(r['schools']) for r in C)
    rows = [['group', 'how_taught', 'schools', 'children', 'percent_of_these_children', 'squares_on_the_card']]
    for r in C:
        n = int(r['children']); assert n % SQUARE == 0
        rows.append([r['group'], r['how_taught'], r['schools'], str(n), f'{100 * n / total:.1f}', str(n // SQUARE)])
    rows.append(['Together', '', str(schools), str(total), '100.0', str(total // SQUARE)])
    D = read('dates.tsv'); start = date(2020, 10, 30); line = [['date', 'what', 'days_after_october_30_2020']]
    for r in D: line.append([r['date'], r['what'], str((date.fromisoformat(r['date']) - start).days) if len(r['date']) == 10 else ''])
    study = [['what', 'number'], ['percentage points fewer with a diagnosis, abstract', '1.2'], ['children in every 1,000', f'{1.2 * 10:.0f}'], ['percent with a diagnosis before, Harvard', '2.8'], ['1.2 of 2.8, in percent', f'{100 * 1.2 / 2.8:.0f}']]
    return {'children.tsv': rows, 'time_line.tsv': line, 'study.tsv': study}

if __name__ == '__main__':
    bad = 0
    for name, rows in count().items():
        text = ''.join('\t'.join(r) + '\n' for r in rows); path = f'{ROOT}/tables/{name}'
        if '--check' in sys.argv:
            same = open(path, encoding='utf-8').read() == text; bad += not same; print('ok  ' if same else 'DIFFERS', name)
        else: open(path, 'w', encoding='utf-8').write(text); print('written', name)
    sys.exit(1 if bad else 0)
