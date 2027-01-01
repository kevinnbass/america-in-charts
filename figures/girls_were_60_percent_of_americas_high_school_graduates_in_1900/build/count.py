#!/usr/bin/env python3
"""Who finished high school in America, boys and girls: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def klass(y): return int(y[:4]) + 1          # '1899-1900' is the class of 1900
I = lambda x: int(x) if x else None
GRAD = []                                    # class of, whose schools, boys, girls
for q in tsv('nces_digest_2024_table_219_10.tsv'):
    if q['boys_public_and_private']: GRAD.append((klass(q['school_year']), 'public and private', I(q['boys_public_and_private']), I(q['girls_public_and_private'])))
    elif q['boys_public']: GRAD.append((klass(q['school_year']), 'public', I(q['boys_public']), I(q['girls_public'])))
ROWS = {klass(q['school_year']): q for q in tsv('nces_digest_2024_table_219_10.tsv')}
YEARLY = [(int(q['class_of']), int(q['graduates_thousands']), int(q['boys_thousands']), int(q['girls_thousands'])) for q in tsv('census_historical_statistics_1975_series_H_598_601_page_379.tsv')]
OLD = [(klass(q['school_year']), int(q['boys_thousands']), int(q['girls_thousands'])) for q in tsv('nces_120_years_1993_table_19.tsv') if q['boys_thousands']]
BACH = [(klass(q['school_year']), int(q['men']), int(q['women']), int(q['bachelors_degrees'])) for n in ('nces_digest_2023_table_318_10_bachelors.tsv', 'nces_digest_2024_table_322_20_bachelors.tsv') for q in tsv(n)]
SURVEY = [(int(q['year']), int(q['boys_thousands']), int(q['girls_thousands'])) for q in tsv('nces_digest_2025_table_302_10_survey.tsv')]
IDLE = tsv('nces_digest_2025_table_501_30_year_2024.tsv'); WORK = {q['group']: q['percent_in_the_labor_force'] for q in tsv('census_historical_statistics_1975_series_D_29_41_page_132.tsv')}
share = lambda a, b: 100 * a / (a + b)
lead = lambda b, g: 'boys' if b > g else 'girls' if g > b else 'even'
def three(rows): return [sum(lead(b, g) == w for b, g in rows) for w in ('girls', 'even', 'boys')]
def tables():
    T = {'1_graduates_by_sex_every_year_of_the_table.tsv': [['class_of', 'schools', 'boys', 'girls', 'percent_boys', 'percent_girls', 'who_leads']] + [[y, s, b, g, f'{share(b, g):.1f}', f'{share(g, b):.1f}', lead(b, g)] for y, s, b, g in GRAD],
         '2_graduates_by_sex_classes_of_1870_to_1970.tsv': [['class_of', 'boys_thousands', 'girls_thousands', 'who_leads']] + [[y, b, g, lead(b, g)] for y, t, b, g in YEARLY],
         '3_bachelors_degrees_by_sex.tsv': [['class_of', 'men', 'women', 'percent_women']] + [[y, m, w, f'{share(w, m):.1f}'] for y, m, w, t in BACH],
         '4_neither_in_school_nor_working_2024.tsv': [['group', 'sex', 'persons_thousands', 'neither_thousands', 'percent']] + [list(q.values()) for q in IDLE],
         '5_who_leads_in_four_counts.tsv': [['count', 'years', 'girls_lead', 'even', 'boys_lead']] + [[n, len(r), *three(r)] for n, r in (('Education Department, Digest 2024, diplomas', [q[2:] for q in GRAD]), ('Census Bureau, 1975, classes of 1870 to 1970', [q[2:] for q in YEARLY]), ('Education Department, 1993 report', [q[1:] for q in OLD]), ('household survey, diplomas and equivalency certificates', [q[1:] for q in SURVEY]))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pins = {q['file']: q['sha256_of_the_file_here'] for q in csv.DictReader(f, delimiter='\t')}
    for n, h in sorted(pins.items()):
        with open(f'{ROOT}/sources/{n}', 'rb') as f: ok('source ' + n, hashlib.sha256(f.read()).hexdigest() == h)
    ok('every source has its line', sorted(pins) == sorted(os.listdir(f'{ROOT}/sources')))
    d = {y: (b, g) for y, s, b, g in GRAD}
    ok('years with both sexes in the table', len(GRAD), 39); ok('girls lead, even, boys lead', three([q[2:] for q in GRAD]), [38, 0, 1]); ok('the three add up', sum(three([q[2:] for q in GRAD])) == len(GRAD))
    ok('the year in which boys lead', [(y, b - g) for y, s, b, g in GRAD if b > g], [(2023, 1205)])
    ok('class of 1900', d[1900], (38075, 56808)); ok('class of 1900 adds up', sum(d[1900]) == int(ROWS[1900]['graduates_public_and_private'])); ok('percent girls and boys, 1900', [f'{share(*d[1900][::-1]):.1f}', f'{share(*d[1900]):.1f}'], ['59.9', '40.1'])
    ok('lowest share of boys', min((f'{share(b, g):.1f}', y) for y, s, b, g in GRAD), ('39.7', 1920)); ok('class of 1870, percent boys', f'{share(*d[1870]):.1f}', '44.1')
    ok('class of 2023', d[2023], (1712277, 1711072)); ok('percent boys, 2019 and 2023', [f'{share(*d[y]):.1f}' for y in (2019, 2023)], ['49.7', '50.0']); ok('public graduates 2023', ROWS[2023]['graduates_public'], '3425512')
    ok('graduates per 100 people aged 17, 1900 and 2023', [ROWS[y]['graduates_per_100_people_aged_17'] for y in (1900, 2023)], ['6.4', '86.3'])
    ok('old rows hold both kinds of schools, new ones public schools', [[y for y, s, *_ in GRAD if s == k][::len([1 for q in GRAD if q[1] == k]) - 1] for k in ('public and private', 'public')], [[1870, 1980], [1998, 2023]])
    ok('Census 1870 to 1970: classes, girls lead, even, boys lead', [len(YEARLY), *three([q[2:] for q in YEARLY])], [92, 92, 0, 0]); ok('its parts add up within rounding', all(abs(t - b - g) <= 1 for y, t, b, g in YEARLY))
    ok('classes the Census table leaves out', [y for y in range(1870, 1971) if y not in {q[0] for q in YEARLY}], [1939, 1941, 1943, 1945, 1947, 1949, 1951, 1953, 1955])
    ok('both agree, 1870 to 1950', all(abs(round(d[y][i] / 1000) - q) <= 1 for y, t, *r in YEARLY if y in d and y <= 1950 for i, q in enumerate(r)))
    ok('1993 report: years, girls, even, boys', [len(OLD), *three([q[1:] for q in OLD])], [59, 58, 0, 1]); ok('1993 report, boys lead', [(y, b, g) for y, b, g in OLD if b > g], [(1991, 1257, 1254)])
    ok('survey: years, girls, even, boys', [len(SURVEY), *three([q[1:] for q in SURVEY])], [65, 49, 0, 16]); ok('survey, first year with boys ahead', min(y for y, b, g in SURVEY if b > g), 1991)
    b = {y: (m, w, t) for y, m, w, t in BACH}; ok('degrees add up', all(m + w == t for m, w, t in b.values())); ok('percent women, bachelors, 1900 and 2023', [f'{share(b[y][1], b[y][0]):.1f}' for y in (1900, 2023)], ['19.1', '58.4']); ok('bachelors 1900', b[1900][:2], (22173, 5237)); ok('bachelors 2023', b[2023][:2], (816989, 1148354))
    ok('first year with more women, and every year after', [min(y for y, v in b.items() if v[1] > v[0]), all(v[1] > v[0] for y, v in b.items() if y >= 1982)], [1982, True])
    i = {(q['group'], q['sex']): q for q in IDLE}; no, yes, al = '20 to 24, has not finished high school', '20 to 24, finished high school', '18 to 24, all'
    ok('neither in school nor working, 2024', [i[g, s]['percent_as_printed'] for g in (no, yes, al) for s in ('Male', 'Female')], ['33.7', '42.1', '12.2', '12.2', '13.5', '12.6'])
    ok('the same from the numbers of people', all(abs(100 * int(q['neither_in_school_nor_working_thousands']) / int(q['persons_thousands']) - float(q['percent_as_printed'])) < .1 for q in IDLE))
    ok('people', [i[no, s][k] for s in ('Male', 'Female') for k in ('neither_in_school_nor_working_thousands', 'persons_thousands')], ['330', '978', '264', '628'])
    ok('finished high school at 20 to 24, percent, men and women', [f"{100 * int(i[yes, s]['persons_thousands']) / int(i['20 to 24, all', s]['persons_thousands']):.0f}" for s in ('Male', 'Female')], ['91', '94'])
    ok('labor force 1900', list(WORK.values()), ['62.0', '26.8', '90.6', '31.7'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
