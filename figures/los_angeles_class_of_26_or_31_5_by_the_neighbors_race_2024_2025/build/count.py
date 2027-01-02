#!/usr/bin/env python3
"""Sets the two kinds of schools side by side and counts the students: tables/ out of sources/.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; CLS = tsv('sources/class_size_table_2024_2025'); OTH = {r['key']: r for r in tsv('sources/other_numbers')}
QUO = tsv('sources/quotations'); SCH = tsv('sources/los_angeles_unified_schools_2024_25')
def num(k): return float(OTH[k]['number'])
def size(grades, other, col='class_size_average'): return float(next(r[col] for r in CLS if r['grade_levels'] == grades and r['type_of_school'].startswith('Non-') == other))
def white(kind=None):
    s = [r for r in SCH if kind in (None, r['kind'])]; n = sum(int(r['students']) for r in s); w = sum(int(r['white']) for r in s); return len(s), n, w, 100 * w / n
GRADES = ['TK-3', '4-5 (6)', '(6) 7-8', '9-10']
def tables():
    a = [['grades', 'average_if_more_than_70_percent_non_white', 'average_if_not', 'difference', 'largest_if_more_than_70_percent_non_white', 'largest_if_not']]
    for g in GRADES:
        x, y = size(g, False), size(g, True); a.append([g, f'{x:g}', f'{y:g}', f'{y - x:g}', f"{size(g, False, 'class_size_maximum'):g}", f"{size(g, True, 'class_size_maximum'):g}"])
    al, left = num('schools_all'), num('schools_left')
    b = [['what', 'schools', 'percent'], ['All schools, kindergarten to grade 12', f'{al:g}', '100.0'], ['Count as non-white', f'{al - left:g}', f'{100 * (al - left) / al:.1f}'], ['The others', f'{left:g}', f'{100 * left / al:.1f}']]
    c = [['when', 'white_percent', 'white_students', 'all_students', 'what_is_counted'], ['1968', f"{num('white_1968'):g}", '', '', 'the district, as quoted in the order of 1981'], ['October 1980', f"{num('white_1980'):g}", '', '', 'the district, as quoted in the order of 1981']]
    for k, t in ((None, 'all schools under the district, charter schools included'), ('district', 'without charter schools')):
        n, s, w, p = white(k); c.append(['2024-25', f'{p:.1f}', w, s, f'{n} schools, {t}'])
    q = [['who', 'about', 'exact_words', 'place', 'source', 'address']] + [[r['who'], r['about'], r['exact_words'], r['place'], SRC[r['source_key']]['source'], SRC[r['source_key']]['address']] for r in QUO]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('class_sizes', a), ('schools', b), ('white_students', c), ('quotations', q))}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('a fifth grader: 26 and 31.5', (size('4-5 (6)', False), size('4-5 (6)', True)), (26.0, 31.5))
    ok('at most 29 and 35', (size('4-5 (6)', False, 'class_size_maximum'), size('4-5 (6)', True, 'class_size_maximum')), (29.0, 35.0))
    ok('the same up to grade 3', size('TK-3', False) == size('TK-3', True), True)
    ok('schools on each side', (num('schools_all') - num('schools_left'), num('schools_left')), (701.0, 82.0))
    ok('1968: more than half white', num('white_1968') > 50, True)
    ok('2024-25: schools, students, white', white()[:3], (1001, 515376, 49957)); ok('fewer than 1 in 10', white()[3] < 10, True)
    ok('each school once', len({r['cds_code'] for r in SCH}), len(SCH))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
