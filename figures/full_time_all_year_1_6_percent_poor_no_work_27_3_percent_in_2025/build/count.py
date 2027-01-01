#!/usr/bin/env python3
"""Poverty by work in 2025: makes the tables from the files in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables, the page, the official rates and MANIFEST.sha256; exit 1 on any difference"""
import csv, hashlib, math, os, re, sys, zipfile
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sheet(name):
    """{row: {column: text}} of the first sheet of an official workbook"""
    with zipfile.ZipFile(f'{ROOT}/sources/{name}') as z:
        xml = lambda n: ET.fromstring(z.read(n).replace(b' xmlns=', b' name='))
        strings = [''.join(t.text or '' for t in n.iter('t')) for n in xml('xl/sharedStrings.xml').iter('si')]
        out = {}
        for c in xml('xl/worksheets/sheet1.xml').iter('c'):
            v = c.findtext('v')
            if v is not None: m = re.match(r'([A-Z]+)(\d+)', c.get('r')); out.setdefault(int(m[2]), {})[m[1]] = strings[int(v)] if c.get('t') == 's' else v
    return out
OPM, SPM, HIS = sheet('table_1_opm_person.xlsx'), sheet('table_4_spm_person.xlsx'), sheet('hstpov17.xlsx')
def rows(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
FIG, CELLS = rows('report_figure_2.tsv'), []
for r in rows('records_grouped.tsv'): CELLS.append((r, int(r['records']), [float(r['weight'])] + [float(r[f'r{n}']) for n in range(1, 161)]))
def count(measure='official', **want):
    """(records, people, poor people, rate in percent, margin of error at 90 percent, points) of a group; a value may be a tuple of allowed values"""
    a, b, n = [0.0] * 161, [0.0] * 161, 0
    for r, k, w in CELLS:
        if all(r[c] in (v if isinstance(v, tuple) else (v,)) for c, v in want.items()):
            n += k; a = [x + y for x, y in zip(a, w)]
            if r['poor_' + measure] == '1': b = [x + y for x, y in zip(b, w)]
    p = [100 * x / y for x, y in zip(b, a)]
    return n, a[0], b[0], p[0], 1.645 * math.sqrt(4 / 160 * sum((x - p[0]) ** 2 for x in p[1:]))
WORKING_AGE = ('18-24', '25-64')
WORK = [('full_time_all_year', 'Full time, all year'), ('full_time_part_of_year', 'Full time, part of the year'), ('part_time', 'Part time'), ('none', "Didn't work")]
LESS = ('full_time_part_of_year', 'part_time')
REASON = [('1', 'Ill or disabled'), ('3', 'Taking care of home or family'), ('4', 'Going to school'), ('2', 'Retired'), ('5', 'Could not find work'), ('6', 'Something else')]
SCHOOL = [('no_diploma', 'No high school diploma'), ('high_school', 'High school diploma'), ('some_college', 'Some college'), ('college_graduate', "Bachelor's degree or higher")]
OFFICIAL = [(41, 59, 'All who worked'), (42, 60, 'Full time, all year'), (43, 61, 'Worked, but less than that'), (44, 62, "Didn't work")]
def rate(work, measure='official', **k): return count(measure, work=work, **({'age': WORKING_AGE} | k))[3]
def published(row, supplemental=False): return float((SPM[row]['H'] if supplemental else OPM[row]['J']))
def one(x): return f'{x:.1f}'
def both(**k): return count('official', **k), count('supplemental', **k)
def tables():
    T = {}
    T['1_poverty_by_work_2025_official_tables.tsv'] = [['group_aged_18_to_64', 'people_thousands', 'poor_thousands', 'poor_percent', 'margin_points', 'poor_percent_2024', 'poor_percent_supplemental', 'margin_points_supplemental', 'poor_percent_supplemental_2024']] + [
        [n, OPM[a]['G'], OPM[a]['H'], one(float(OPM[a]['J'])), one(float(OPM[a]['K'])), one(float(OPM[a]['E'])), one(float(SPM[b]['H'])), one(float(SPM[b]['I'])), one(float(SPM[b]['D']))] for a, b, n in OFFICIAL]
    def line(name, **k): o, s = both(**k); return [name, o[0], round(o[1]), round(o[2]), f'{o[3]:.2f}', f'{o[4]:.2f}', f'{s[3]:.2f}', f'{s[4]:.2f}']
    head = ['records', 'people', 'poor', 'poor_percent', 'margin_points', 'poor_percent_supplemental', 'margin_points_supplemental']
    T['2_poverty_by_work_2025_from_the_records.tsv'] = [['group_aged_18_to_64'] + head] + [line(n, age=WORKING_AGE, work=w) for w, n in WORK]
    nobody = count(age=WORKING_AGE, work='none')[1]
    T['3_why_people_did_not_work_2025.tsv'] = [['main_reason_aged_18_to_64', 'share_of_people_without_work_percent'] + head] + [
        (lambda l: [l[0], f'{100 * l[2] / nobody:.1f}'] + l[1:])(line(n, age=WORKING_AGE, work='none', reason=r)) for r, n in REASON + [(('2', '3', '4', '5', '6'), 'All but the ill or disabled')]]
    T['4_poverty_by_school_and_work_2025_aged_25_to_64.tsv'] = [['school', 'work'] + head] + [[n] + line(m, age='25-64', school=s, work=w) for s, n in SCHOOL for w, m in WORK]
    T['5_full_time_all_year_1987_2025_aged_16_and_over.tsv'] = [['year', 'version', 'full_time_all_year_thousands', 'poor_thousands', 'poor_percent', 'no_work_poor_percent']] + [
        [HIS[r]['A'][:4], {22: 'old questions', 21: 'new questions', 17: 'old processing', 16: 'new processing'}.get(r, ''), HIS[r]['E'], HIS[r]['F'], one(float(HIS[r]['G'])), one(float(HIS[r]['M']))] for r in range(48, 7, -1)]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def million(x): return f'{x / 1e6:.1f} million'
def page_rows():
    o = [f'| {n} | {million(c[1])} | {million(c[2])} | **{one(c[3])}%** | ±{one(c[4])} | {one(s[3])}% |' for n, (c, s) in ((n, both(age=WORKING_AGE, work=w)) for w, n in WORK)]
    o += [f'| {n} | {float(OPM[a]["G"]) / 1000:.1f} million | {float(OPM[a]["H"]) / 1000:.1f} million | {one(published(a))}% | ±{one(float(OPM[a]["K"]))} | {one(published(b, True))}% |' for a, b, n in OFFICIAL]
    for k, n in SCHOOL: (a, b), (c, d) = both(age='25-64', school=k, work='full_time_all_year'), both(age='25-64', school=k, work='none'); o.append(f'| {n} | {one(a[3])}% (±{one(a[4])}) | {one(c[3])}% (±{one(c[4])}) | {one(b[3])}% | {one(d[3])}% |')
    nobody = count(age=WORKING_AGE, work='none')[1]
    for r, n in REASON + [(('2', '3', '4', '5', '6'), 'All but the ill or disabled')]: c, s = both(age=WORKING_AGE, work='none', reason=r); o.append(f'| {n} | {100 * c[1] / nobody:.0f}% | {one(c[3])}% | ±{one(c[4])} | {one(s[3])}% |')
    return o
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if got != want or got is True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    def read(n):
        with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    page = read('README.md').splitlines(); ok('rows of the tables on the page', [l for l in page if l.startswith('| ') and not re.match(r'\| (Group|Main|School)', l)] == page_rows())
    for a, want in ((42, 'full-time, year-round'), (43, 'Less than full-time'), (44, 'Did not work')): ok(f'official workbook, row {a} is {want}', want in OPM[a]['A'] and want in SPM[a + 18]['A'])
    ok('official rates 2025, in percent', [one(published(r)) for r in (41, 42, 43, 44)], ['4.3', '1.6', '11.8', '27.3'])
    ok('supplemental rates 2025, in percent', [one(published(r, True)) for r in (59, 60, 61, 62)], ['7.1', '4.1', '15.5', '31.3'])
    ok('the records give the same official rates', [one(rate(w)) for w in ('full_time_all_year', LESS, 'none')], ['1.6', '11.8', '27.3'])
    ok('and the same supplemental rates', [one(rate(w, 'supplemental')) for w in ('full_time_all_year', LESS, 'none')], ['4.1', '15.5', '31.3'])
    ok('and the same rates by school, aged 25 and over', [one(count(age=('25-64', '65+'), school=s)[3]) for s, _ in SCHOOL], [one(published(r)) for r in (51, 52, 53, 54)])
    f = {r['group']: float(r['poor_percent_2025']) for r in FIG if r['group'] != 'All people'}
    ok('groups in Figure 2 of the report', len(f), 25); ok('lowest and highest of them', [min(f, key=f.get), max(f, key=f.get)], ['Worked full-time, year-round', 'Did not work'])
    ok('no other group as low or as high', [sorted(f.values())[i] for i in (0, 1, -2, -1)], [1.6, 4.0, 23.8, 27.3])
    ok('numbers of the cards', [one(rate(w)) for w, _ in WORK] + [one(rate(w, age='25-64', school=s)) for s, _ in SCHOOL for w in ('full_time_all_year', 'none')], ['1.6', '8.7', '13.7', '27.3', '6.8', '44.3', '2.6', '33.4', '1.6', '26.0', '0.5', '18.0'])
    x, y = count(age='25-64', school='no_diploma', work='full_time_all_year'), count(age='25-64', school='college_graduate', work='none'); ok('6.8 and 18.0 are further apart than both margins together', y[3] - x[3] > x[4] + y[4])
    x, y = count('supplemental', age='25-64', school='no_diploma', work='full_time_all_year'), count('supplemental', age='25-64', school='college_graduate', work='none'); ok('so are they on the supplemental measure', y[3] - x[3] > x[4] + y[4])
    for l in read('MANIFEST.sha256').splitlines():
        h, n = l.split('  ')
        with open(f'{ROOT}/{n}', 'rb') as g: got = hashlib.sha256(g.read()).hexdigest()
        if got != h: ok('unchanged file ' + n, False)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
