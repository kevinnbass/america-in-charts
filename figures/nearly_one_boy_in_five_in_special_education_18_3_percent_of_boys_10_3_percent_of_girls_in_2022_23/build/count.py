#!/usr/bin/env python3
"""Boys and girls in special education: makes the tables from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards and the post; exit 1 on any difference"""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS, OTHER, SURVEY = read('table_204_50_by_sex.tsv'), read('other_school_tables_by_sex.tsv'), read('parents_survey_by_sex.tsv')
YEARS = list(dict.fromkeys(r['school_year'] for r in ROWS)); LAST = YEARS[-1]; ALL = 'All disabilities'
KINDS = [r['kind'] for r in ROWS if r['school_year'] == LAST and r['kind'] != ALL]
NAMES = {'Autism': 'Autism', 'Deaf-blindness': 'Both deaf and blind', 'Developmental delay': 'Developmental delay', 'Emotional disturbance': 'Emotional disturbance', 'Hearing impairment': 'Hearing loss', 'Intellectual disability': 'Intellectual disability', 'Multiple disabilities': 'Multiple disabilities', 'Orthopedic impairment': 'Bones and movement', 'Other health impairment': 'Attention and other health', 'Specific learning disability': 'Learning disability', 'Speech or language impairment': 'Speech or language', 'Traumatic brain injury': 'Brain injury', 'Visual impairment': 'Poor sight or blindness'}
BIG = ['Specific learning disability', 'Speech or language impairment', 'Other health impairment', 'Autism']
def row(kind, year=LAST): return next(r for r in ROWS if r['school_year'] == year and r['kind'] == kind)
def n(kind, year=LAST): r = row(kind, year); return int(r['boys']), int(r['girls'])
def pct(kind, year=LAST): r = row(kind, year); return r['boys_percent_of_enrollment'], r['girls_percent_of_enrollment']
def per_girl(kind, year=LAST): b, g = n(kind, year); return b / g
def gap(year): b, g = pct(ALL, year); return f'{float(b) - float(g):.1f}'
def parts():
    """the two bars of CARD.png: percent of all boys and of all girls, in the four big kinds and in all the others together"""
    o = []
    for i in (0, 1):
        whole, top = n(ALL)[i], float(pct(ALL)[i]); rest = whole - sum(n(k)[i] for k in BIG); o.append([top * n(k)[i] / whole for k in BIG] + [top * rest / whole])
    return o
ORDER = sorted(KINDS, key=lambda k: -per_girl(k))
def other(measure, year, table=''): r = next(r for r in OTHER if r['measure'] == measure and r['school_year'] == year and table in r['table']); return r['boys'], r['girls']
def survey(q, year): return tuple(next(r['percent'] for r in SURVEY if q in r['question'] and r['year'] == year and r['sex'] == s) for s in ('boys', 'girls'))
SYEARS = sorted({r['year'] for r in SURVEY})
def tables():
    T = {'1_boys_and_girls_in_special_education_by_year.tsv': [['school_year', 'edition', 'boys', 'girls', 'boys_percent', 'girls_percent', 'gap_points']] + [[y, row(ALL, y)['edition'], *n(ALL, y), *pct(ALL, y), gap(y)] for y in YEARS],
         '2_by_kind_2022_23.tsv': [['kind_in_the_table', 'boys', 'girls', 'boys_per_girl', 'boys_percent_of_enrollment', 'girls_percent_of_enrollment']] + [[k, *n(k), f'{per_girl(k):.2f}', *pct(k)] for k in ORDER],
         '3_parents_survey.tsv': [['year', 'attention_diagnosis_boys_percent', 'attention_diagnosis_girls_percent', 'special_education_boys_percent', 'special_education_girls_percent']] + [[y, *survey('hyperactivity', y), *survey('special education', y)] for y in SYEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return ([f'| {y} | {n(ALL, y)[0]:,} | {n(ALL, y)[1]:,} | {pct(ALL, y)[0]}% | {pct(ALL, y)[1]}% | {gap(y)} |' for y in YEARS]
            + [f'| {NAMES[k]} | {n(k)[0]:,} | {n(k)[1]:,} | {per_girl(k):.1f} |' for k in ORDER]
            + [f'| {y}, parents | {survey("hyperactivity", y)[0]}% | {survey("hyperactivity", y)[1]}% | {survey("special education", y)[0]}% | {survey("special education", y)[1]}% |' for y in SYEARS])
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: pins = dict(reversed(l.split()) for l in f)
    for s in ('table_204_50_by_sex.tsv', 'other_school_tables_by_sex.tsv', 'parents_survey_by_sex.tsv', 'words.tsv'):
        with open(f'{ROOT}/sources/{s}', 'rb') as f: ok('rows unchanged: ' + s, hashlib.sha256(f.read()).hexdigest() == pins['sources/' + s])
    for name, x in tables().items():
        with open(f'{ROOT}/tables/{name}', encoding='utf-8') as f: ok('table ' + name, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every row of the three tables on the page', [l for l in page if l in page_rows()] == page_rows())
    ok('rows of numbers on the page that this program did not make', [l for l in page if l.startswith('| ') and any(c.isdigit() for c in l) and l not in page_rows()], [])
    ok('nine editions', len(YEARS), 9)
    ok('the 13 kinds make the whole, boys, every year', {sum(n(k, y)[0] for k in KINDS) - n(ALL, y)[0] for y in YEARS}, {0})
    ok('the 13 kinds make the whole, girls; the 2014-15 table is one short', {y: sum(n(k, y)[1] for k in KINDS) - n(ALL, y)[1] for y in YEARS if sum(n(k, y)[1] for k in KINDS) != n(ALL, y)[1]}, {'2014-15': -1})
    ok('boys and girls, 2022-23', n(ALL), (4517884, 2411466)); ok('percent, 2022-23', pct(ALL), ('18.3', '10.3')); ok('percent, 2013-14', pct(ALL, '2013-14'), ('16.4', '8.6'))
    ok('nearly one in five and one in ten', (round(100 / 18.3, 1), round(100 / 10.3, 1)), (5.5, 9.7))
    ok('gap in points, least and most', (min(map(gap, YEARS)), max(map(gap, YEARS))), ('7.8', '8.4'))
    ok('parts of the two bars as printed', [[f'{x:.1f}' for x in p] for p in parts()], [['5.5', '3.3', '3.2', '3.0', '3.3'], ['4.3', '1.8', '1.5', '0.7', '2.0']])
    ok('printed parts make the printed whole', [round(sum(round(x, 1) for x in p), 1) for p in parts()], [18.3, 10.3])
    ok('parts agree with the percent that the table prints for the four kinds', all(f'{parts()[i][j]:.1f}' == pct(k)[i] for i in (0, 1) for j, k in enumerate(BIG)))
    ok('boys per girl', [f'{per_girl(k):.1f}' for k in ORDER], ['4.4', '2.4', '2.3', '2.3', '1.9', '1.6', '1.6', '1.4', '1.3', '1.3', '1.2', '1.1', '1.1'])
    ok('autism, attention, emotional: boys per girl', [f'{per_girl(k):.2f}' for k in ('Autism', 'Other health impairment', 'Emotional disturbance')], ['4.37', '2.32', '2.26'])
    ok('hearing loss', n('Hearing impairment'), (34036, 30024))
    ok('suspended out of school, 2017-18, pupils', other('suspended out of school at least once, pupils', '2017-18'), ('1771161', '739758'))
    ok('suspended out of school, percent', [other('suspended out of school at least once, percent', y) for y in ('2017-18', '2020-21')], [('6.81', '3.01'), ('1.94', '0.83')])
    ok('in the same grade again, percent', [other('in the same grade as the year before, percent', y) for y in ('2019', '2020')], [('2.7', '2.3'), ('2.5', '2.8')])
    ok('attention diagnosis, parents, 2024', survey('hyperactivity', '2024'), ('15.6', '8.2')); ok('special education, parents, 2024', survey('special education', '2024'), ('14.2', '7.9'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for name, x in tables().items():
        with open(f'{ROOT}/tables/{name}', 'w', encoding='utf-8') as f: f.write(x)
