"""count.py [--papers FOLDER] [--write] : checks every number of the page against the tables. With --papers it counts the college files again, looks for the rows of the Education Department's tables and the words of the laws and studies in the saved papers, and compares checksums. --write (with --papers) writes the counted tables."""
import collections
import csv
import hashlib
import html
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path
P = Path(__file__).resolve().parent.parent
bad = []
U = {166027: 'Harvard', 166683: 'MIT', 243744: 'Stanford', 186131: 'Princeton', 130794: 'Yale', 190150: 'Columbia', 170976: 'Michigan', 110662: 'UCLA', 110635: 'UC Berkeley', 204796: 'Ohio State'}
PROF = (250, 300, 310, 320, 330, 340)                 # managers and professionals
KIND = {200: 'professors and researchers', 300: 'managers', 310: 'business and financial staff', 320: 'computer, engineering and science staff', 250: 'library, student and academic affairs', 330: 'community, legal, arts, media and sports', 340: 'health', 370: 'office clerks', 350: 'service', 380: 'construction and maintenance', 390: 'production and transport'}


def table(name):
    return list(csv.DictReader((P/'tables'/name).open(encoding='utf-8', newline=''), delimiter='\t'))


def eq(name, got, want):
    print(('ok    ' if got == want else 'WRONG ')+f'{name}: {got}' + ('' if got == want else f' (printed: {want})'))
    if got != want:
        bad.append(name)


def grow(a, b):
    return f'{100*(b/a-1):+.0f}%'


def num(x):
    x = (x or '').strip()
    return int(x) if x.lstrip('-').isdigit() else 0


def rows(D, z):
    with zipfile.ZipFile(D/f'{z}.zip') as f:
        names = [n for n in f.namelist() if n.lower().endswith('.csv')]
        name = next((n for n in names if '_rv' in n), names[0])
        for r in csv.DictReader(io.TextIOWrapper(f.open(name), encoding='latin1')):
            yield {k.replace('\u00ef\u00bb\u00bf', '').strip().upper(): v for k, v in r.items() if k}


def college_files(D):
    """the ten universities and the whole country, from the college files"""
    ug = {int(r['UNITID']): r for r in rows(D, 'DRVEF2023')}
    one, nat = collections.defaultdict(dict), collections.Counter()
    for y in (2012, 2023):
        # degree-granting colleges in the 50 states and the District of Columbia
        hd = {int(r['UNITID']): num(r['CONTROL']) for r in rows(D, f'HD{y}') if num(r['DEGGRANT']) == 1 and (num(r['FIPS']) <= 56)}
        for r in rows(D, f'EAP{y}'):
            if r['FACSTAT'].strip() != '0':
                continue
            u, c = int(r['UNITID']), int(r['OCCUPCAT'])
            if u in U:
                one[u, y][c] = {k: num(r[k]) for k in ('EAPTOT', 'EAPTYP', 'EAPMED', 'EAPFTTYP', 'EAPPTTYP')}
            if u in hd:
                nat[y, hd[u], c, 'ft'] += num(r['EAPFT'])
                nat[y, hd[u], c, 'pt'] += num(r['EAPPT'])
    ten = []
    for u, name in U.items():
        a, b = one[u, 2023], one[u, 2012]
        s = lambda d, k, cs=PROF: sum(d.get(c, {}).get(k, 0) for c in cs)
        assert s(a, 'EAPTYP') == s(a, 'EAPTOT')-s(a, 'EAPMED') == s(a, 'EAPFTTYP')+s(a, 'EAPPTTYP'), name
        # the same number a second way: all staff less teachers, clerks, sales, service, crafts and transport
        assert s(a, 'EAPTYP') == s(a, 'EAPTYP', (100,))-s(a, 'EAPTYP', (200, 350, 360, 370, 380, 390)), name
        ten.append(dict(university=name, managers_and_professionals_2023=s(a, 'EAPTYP'), of_them_full_time=s(a, 'EAPFTTYP'), undergraduates_2023=num(ug[u]['EFUG']), of_them_full_time_undergraduates=num(ug[u]['EFUGFT']), professors_and_researchers_2023=s(a, 'EAPTYP', (200,)), managers_and_professionals_2012=s(b, 'EAPTYP'), professors_and_researchers_2012=s(b, 'EAPTYP', (200,)), managers_business_finance_2023=s(a, 'EAPTYP', (300, 310)), computer_engineering_science_2023=s(a, 'EAPTYP', (320,)), managers_and_professionals_with_medical_school_2023=s(a, 'EAPTOT')))
    har = [dict(kind=KIND[c], people_2023=one[166027, 2023].get(c, {}).get('EAPTYP', 0), people_2012=one[166027, 2012].get(c, {}).get('EAPTYP', 0), medical_school_2023=one[166027, 2023].get(c, {}).get('EAPMED', 0)) for c in KIND]
    staff = []
    for who, cs in (('all', (1, 2, 3)), ('public', (1,)), ('private nonprofit', (2,)), ('for-profit', (3,))):
        for kind, k in [('managers and professionals together', PROF)]+[(v, (c,)) for c, v in KIND.items()]:
            g = lambda y, t: sum(nat[y, x, c, t] for x in cs for c in k)
            staff.append(dict(colleges=who, kind=kind, full_time_2012=g(2012, 'ft'), full_time_2023=g(2023, 'ft'), full_time_equivalent_2012=round(g(2012, 'ft')+g(2012, 'pt')/3), full_time_equivalent_2023=round(g(2023, 'ft')+g(2023, 'pt')/3)))
    return {'UNIVERSITIES.tsv': ten, 'HARVARD_BY_KIND.tsv': har, 'STAFF_2012_2023.tsv': staff}


D = Path(sys.argv[sys.argv.index('--papers')+1]) if '--papers' in sys.argv else None
if D:
    for name, rs in college_files(D).items():
        rs = [{k: str(v) for k, v in r.items()} for r in rs]
        if '--write' in sys.argv:
            with (P/'tables'/name).open('w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, rs[0].keys(), delimiter='\t', lineterminator='\n')
                w.writeheader()
                w.writerows(rs)
        eq(f'{name} counted again from the college files', table(name) == rs, True)

T = {r['university']: {k: int(v) for k, v in r.items() if k != 'university'} for r in table('UNIVERSITIES.tsv')}
h, m = T['Harvard'], T['MIT']
eq('Harvard', (h['managers_and_professionals_2023'], h['undergraduates_2023'], h['professors_and_researchers_2023']), (9952, 9095, 3721))
eq('Harvard, full time only', (h['of_them_full_time'], h['of_them_full_time_undergraduates']), (8992, 7316))
eq('Harvard since 2012', (grow(h['managers_and_professionals_2012'], 9952), grow(h['professors_and_researchers_2012'], 3721)), ('+49%', '+14%'))
eq('MIT', (m['managers_and_professionals_2023'], m['undergraduates_2023']), (5218, 4576))
eq('ahead of the undergraduates', [k for k, v in T.items() if v['managers_and_professionals_2023'] > v['undergraduates_2023']], ['Harvard', 'MIT'])
S = {r['kind']: r for r in table('STAFF_1976_2011.tsv')}
a = lambda k, c: int(S[k][c])
eq('added 1976 to 2011, full-time professors', a('professors', 'full_time_2011')-a('professors', 'full_time_1976'), 327548)
eq('added 1976 to 2011, full-time managers and other professionals', sum(a(k, 'full_time_2011')-a(k, 'full_time_1976') for k in ('managers', 'other professionals')), 684147)
eq('students for one other professional', tuple(round(s/a('other professionals', f'full_time_equivalent_{y}')) for y, s in ((1976, 8312502), (2011, 15892792))), (51, 21))
eq('students for one clerk, craftsman or cleaner', tuple(round(s/a('clerks, crafts, cleaning', f'full_time_equivalent_{y}')) for y, s in ((1976, 8312502), (2011, 15892792))), (12, 20))
o = [sum(a(k, f'full_time_equivalent_{y}') for k in ('managers', 'other professionals', 'clerks, crafts, cleaning')) for y in (1976, 2011)]
eq('all staff but teachers, full-time equivalents, against professors', (grow(*o), grow(a('professors', 'full_time_equivalent_1976'), a('professors', 'full_time_equivalent_2011'))), ('+88%', '+103%'))
Q = {(r['colleges'], r['kind']): {k: int(v) for k, v in r.items() if k not in ('colleges', 'kind')} for r in table('STAFF_2012_2023.tsv')}
add = [Q['all', k]['full_time_2023']-Q['all', k]['full_time_2012'] for k in ('managers and professionals together', 'professors and researchers')]
eq('added 2012 to 2023, full time: managers and professionals, professors, how many for one', (*add, round(add[0]/add[1], 1)), (234185, 79987, 2.9))
E = {(r['colleges'], r['year']): {k: int(v) for k, v in r.items() if k not in ('colleges', 'year')} for r in table('MONEY_PER_STUDENT.tsv')}
off = lambda c, y: sum(E[c, y][k] for k in ('academic_support', 'student_services', 'administration'))
eq('private four-year colleges 2021-22: offices, teaching', (off('private nonprofit 4-year', '2021-22'), E['private nonprofit 4-year', '2021-22']['teaching']), (22052, 20898))
eq('first year in the table with the offices ahead', next(y for (c, y) in E if c == 'private nonprofit 4-year' and off(c, y) > E[c, y]['teaching']), '2020-21')
W = collections.Counter((r['group'], r['mark']) for r in table('WHOLE.tsv'))
eq('all cases: for, against, unclear', tuple(sum(v for (g, k), v in W.items() if k == x) for x in ('for', 'against', 'unclear')), (26, 26, 6))
N = {r['kind']: r for r in table('HARVARD_BY_KIND.tsv')}
rest = [sum(int(v[f'people_{y}']) for k, v in N.items() if k != 'professors and researchers') for y in (2012, 2023)]
eq('Harvard, everybody outside teaching and research', (*rest, grow(*rest)), (10514, 13915, '+32%'))
G = {r['students']: int(r['people_fall_2023']) for r in table('HARVARD_STUDENTS.tsv')}
eq('Harvard, all students, students for one manager or professional', (G['undergraduates']+G['graduate students'], G['all students'], round(G['all students']/h['managers_and_professionals_2023'])), (30386, 30386, 3))
if D:
    ug, staff = {r['UNITID']: r for r in rows(D, 'DRVEF2023')}, collections.Counter()
    x = ug['166027']
    eq('Harvard, students in the college file', [num(x[k]) for k in ('EFUG', 'EFGRAD', 'ENRTOT')], list(G.values()))
    for r in rows(D, 'EAP2023'):
        if r['FACSTAT'].strip() == '0' and int(r['OCCUPCAT']) in PROF:
            staff[r['UNITID']] += num(r['EAPTYP'])
    big = [r for r in rows(D, 'HD2023') if num(r['DEGGRANT']) == 1 and num(r['FIPS']) <= 56 and r['UNITID'] in staff and num(ug.get(r['UNITID'], {}).get('EFUG')) >= 1000]
    got = [(r['INSTNM'].strip(), str(staff[r['UNITID']]), ug[r['UNITID']]['EFUG'].strip()) for r in big if staff[r['UNITID']] > num(ug[r['UNITID']]['EFUG'])]
    eq('colleges ahead of their undergraduates, and all with 1,000 or more', got+[('all colleges with 1,000 or more undergraduates', str(len(big)), '')], [tuple(r.values()) for r in table('AHEAD_OF_UNDERGRADUATES.tsv')])
page = re.sub(r'[*]', '', (P/'README.md').read_text(encoding='utf-8'))
for s in ('9,952', '9,095', '3,721', '327,548', '684,147', '234,185', '79,987', '$22,052', '$20,898', '7,063', '1,340', '30,386', '21,291', '13,915', '2,220'):
    eq('on the page: '+s, s in page, True)
if D:
    flat = lambda s: re.sub(r'[^\w%$.,]+', ' ', s).lower()
    cache = {}

    def text(f):
        if f not in cache:
            t = subprocess.run(['pdftotext', str(D/f), '-'], capture_output=True, text=True, check=True).stdout if f.endswith('.pdf') else html.unescape(re.sub(r'<[^>]+>', ' ', (D/f).read_text(encoding='utf-8', errors='replace')))
            cache[f] = flat(t)
        return cache[f]
    for r in table('QUOTES.tsv'):
        eq(f"{r['file']}: {r['words'][:70]}", flat(r['words']).strip() in text(r['file']), True)
    for s in table('../sources.tsv'):
        if hashlib.sha256((D/s['file']).read_bytes()).hexdigest() != s['sha256']:
            eq('checksum of '+s['file'], 'other', 'same')
print('ALL AS PRINTED' if not bad else f'{len(bad)} WRONG')
sys.exit(bool(bad))
