#!/usr/bin/env python3
"""Writes tables/ from sources/. With --check it counts again and stops on one changed digit. Python alone."""
import csv, io, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS = [('Zero EFC', 'Rated at $0'), ('Pell Eligible', 'Above $0, poor enough for a Pell Grant'), ('Not Pell Eligible Bottom 50 Percent', 'No Pell Grant, below the 50th percentile'),
          ('Not Pell Eligible 50th to 75th Percential', 'No Pell Grant, 50th to 75th percentile'), ('Not Pell Eligible 75th Perctile Or Greater', 'No Pell Grant, above the 75th percentile'), ('EFC Not Found', 'No rating on file')]
def series():
    rows = {r['efc_cat_desc']: r for r in csv.DictReader(open(os.path.join(ROOT, 'sources', 'new_america_figure_1_data.csv'), encoding='utf-8'))}
    return [(k, l, [int(rows[k][f'Year {y}'].rstrip('%')) for y in range(1, 15)]) for k, l in GROUPS]
def other():
    return {r['key']: r for r in csv.DictReader(open(os.path.join(ROOT, 'sources', 'other_numbers.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
def tables():
    s = series(); n = other(); v = {k: float(r['value']) for k, r in n.items()}
    assert len(s) == 6 and all(a <= b for _, _, x in s for a, b in zip(x, x[1:])), 'a share that had ever defaulted cannot fall'
    assert v['checks_refused'] + v['checks_passed'] == v['checks_all'], 'credit checks do not add up'
    whole = sum(v[k] for k in ('parent_loans_billion', 'stafford_billion', 'grad_plus_billion', 'perkins_billion', 'consolidation_billion'))
    t1 = [['group', 'name_in_the_source'] + [f'year_{y}' for y in range(1, 15)]] + [[l, k] + x for k, l, x in s]
    t2 = [['number', 'what', 'where']] + [[r['value'], r['what'], r['where']] for r in n.values()]
    t2 += [[f"{100 * v['would_pass'] / v['checks_refused']:.1f}", 'percent of the refused checks of 2012-13 that would pass under the rule proposed in 2014', 'worked out here'],
           [f"{100 * v['checks_refused'] / v['checks_all']:.1f}", 'percent of all credit checks of 2012-13 that were refused', 'worked out here'],
           [f'{whole:.1f}', 'billion dollars owed on all five loan types, September 30, 2026', 'worked out here'],
           [f"{100 * v['parent_loans_billion'] / whole:.1f}", 'percent of that owed on Parent PLUS loans', 'worked out here']]
    return {'1_share_ever_defaulted_2007_group_by_year.tsv': t1, '2_the_other_numbers.tsv': t2}
def text(rows):
    b = io.StringIO(); csv.writer(b, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, quotechar=None, escapechar='\\').writerows(rows); return b.getvalue()
if __name__ == '__main__':
    bad = 0
    for name, rows in tables().items():
        p = os.path.join(ROOT, 'tables', name)
        if '--check' in sys.argv:
            same = os.path.exists(p) and open(p, encoding='utf-8').read() == text(rows); bad += not same; print('ok ' if same else 'CHANGED', name)
        else: open(p, 'w', encoding='utf-8').write(text(rows)); print('wrote', name)
    sys.exit(1 if bad else 0)
