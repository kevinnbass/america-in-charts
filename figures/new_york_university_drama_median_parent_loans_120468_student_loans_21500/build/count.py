#!/usr/bin/env python3
"""Drama graduates of New York University and their federal loans: makes the tables from the official rows in sources/ (Python 3 alone).
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --official ZIP    compares sources/drama_bachelors_every_school.tsv with the official download named in sources.tsv"""
import csv, io, os, statistics, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NYU = '193900'
def rows(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
ALL = rows('drama_bachelors_every_school.tsv'); EVERY = rows('new_york_university_drama_every_file.tsv'); WHOLE = rows('new_york_university_all_fields.tsv')[0]
ME = next(r for r in ALL if r['UNITID'] == NYU)
PARENT, STUDENT = 'DEBT_ALL_PP_EVAL', 'DEBT_ALL_STGP_EVAL'
def num(x): return int(x) if x.isdigit() else None
def span(name): a = name[len('FieldOfStudyData'):]; return 2000 + int(a[:2]), 2000 + int(a[7:9])   # 2223_2324: July 2022 to June 2024
def pairs():
    """(first July, last June, parents' median, graduates, students' median, graduates) for every two-year file"""
    return [(*span(r['FILE']), *(int(r[k]) for k in (PARENT + '_MDN', PARENT + '_N', STUDENT + '_MDN', STUDENT + '_N'))) for r in EVERY]
def pell(): return {k: (int(ME[f'DEBT_{k}_PP_EVAL_MDN']), int(ME[f'DEBT_{k}_PP_EVAL_N'])) for k in ('PELL', 'NOPELL')}
def schools():
    """one line for each school with a published parents' median; campuses under one federal number (OPEID6) count once"""
    seen = {}
    for r in ALL:
        if num(r[PARENT + '_MDN']) is None: continue
        s = seen.setdefault(r['OPEID6'], r)
        assert s[PARENT + '_MDN'] == r[PARENT + '_MDN']
        if r['INSTNM'].endswith('at Kent'): seen[r['OPEID6']] = r
    return sorted(seen.values(), key=lambda r: -int(r[PARENT + '_MDN']))
def payment(debt, rate): m = rate / 12; return debt * m / (1 - (1 + m) ** -120)
def show(x): return x if not x.isdigit() else str(int(x))
def tables():
    T = {'1_new_york_university_drama_2014_2024.tsv': [['graduates_from_july', 'to_june', 'parents_median_dollars', 'graduates_whose_parents_borrowed', 'students_median_dollars', 'graduates_who_borrowed']] + [list(p) for p in pairs()],
         '2_with_and_without_a_pell_grant_2022_2024.tsv': [['graduates', 'parents_median_dollars', 'graduates_whose_parents_borrowed']] + [[n, *pell()[k]] for n, k in (('with a Pell Grant', 'PELL'), ('without a Pell Grant', 'NOPELL'))],
         '3_drama_bachelors_every_school_with_a_published_parents_median_2022_2024.tsv': [['place', 'school', 'kind', 'parents_median_dollars', 'graduates_whose_parents_borrowed', 'students_median_dollars', 'graduates_who_borrowed']] + [[i, r['INSTNM'], r['CONTROL'], r[PARENT + '_MDN'], r[PARENT + '_N'], r[STUDENT + '_MDN'], r[STUDENT + '_N']] for i, r in enumerate(schools(), 1)],
         '4_earnings_medians_2024_dollars.tsv': [['graduates_of', 'years_after_the_degree', 'new_york_university_drama', 'graduates_counted', 'drama_nationwide', 'graduates_counted_nationwide']] + [[w, y, *(ME[f'EARN_{k}'] for k in (f'MDN_{y}YR', f'COUNT_WNE_{y}YR', f'MDN_{y}YR_NAT', f'COUNT_WNE_{y}YR_NAT'))] for w, y in (('July 2020 to June 2022', 1), ('July 2014 to June 2016', 7))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def d(x): return f'${int(x):,}'
def page_rows():
    o = [f'| July {a} to June {z} | {d(p)} | {n} | {d(s)} | {m} |' for a, z, p, n, s, m in pairs()]
    o += [f'| {t} | {d(pell()[k][0])} | {pell()[k][1]} |' for t, k in (('With a Pell Grant', 'PELL'), ('Without a Pell Grant', 'NOPELL'))]
    o += [f"| {w} | {d(ME[f'EARN_MDN_{y}YR'])} | {d(ME[f'EARN_MDN_{y}YR_NAT'])} |" for w, y in (('1 year, graduates of July 2020 to June 2022', 1), ('7 years, graduates of July 2014 to June 2016', 7))]
    return o + [f"| {i} | {r['INSTNM']} | {d(r[PARENT + '_MDN'])} | {r[PARENT + '_N'] if num(r[PARENT + '_N']) else 'not published'} | {d(r[STUDENT + '_MDN'])} |" for i, r in enumerate(schools(), 1)]
def facts():
    """words of the page with a number in them, built from the rows"""
    P, S = ME[PARENT + '_MDN'], ME[STUDENT + '_MDN']; L = schools(); gap = int(ME['EARN_MDN_7YR']) - int(ME['EARN_MDN_7YR_NAT']); pay = int(ME[PARENT + '_MDN10YRPAY'])
    return [f'a median of {d(P)} in federal loans', f"{ME[PARENT + '_N']} graduates", f'a median of {d(S)}', f"{ME[STUDENT + '_N']} graduates", f'{d(pay)} a month', f"{d(ME[STUDENT + '_MDN10YRPAY'])} a month", f"mean of {d(ME[PARENT + '_MEAN'])}",
            f'{d(gap)} a year', f'about {gap / pay:.0f} monthly payments', f"number {[r['UNITID'] for r in L].index(NYU) + 1} of {len(L)}", f"{len({r['OPEID6'] for r in ALL})} schools", f'{d(statistics.median(int(r[PARENT + "_MDN"]) for r in L))} is the middle',
            f"{d(WHOLE['PLUS_DEBT_INST_COMP_MD'])} for {int(WHOLE['PLUS_DEBT_INST_COMP_N']):,} graduates", f"{d(WHOLE['GRAD_DEBT_MDN'])} for {int(WHOLE['GRAD_DEBT_N']):,}", f"{d(WHOLE['COSTT4_A'])} a year", f"{ME['IPEDSCOUNT1']} and {ME['IPEDSCOUNT2']} drama degrees"]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if want is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    got = [l for l in page.splitlines() if l.startswith('| ') and '$' in l]; ok('every row with dollars on the page', got == page_rows())
    for x in facts(): ok('on the page: ' + x, x in page)
    last = pairs()[-1]; ok('last pair and newest file are the same', last[2:] == tuple(int(ME[k]) for k in (PARENT + '_MDN', PARENT + '_N', STUDENT + '_MDN', STUDENT + '_N')))
    ok('the numbers of the cards', [last[2], last[4], pairs()[0][2], pairs()[0][4], pell()], [120468, 21500, 106011, 22250, {'PELL': (89769, 101), 'NOPELL': (163558, 132)}])
    ok('with and without a Pell Grant make all', sum(n for _, n in pell().values()), int(ME[PARENT + '_N']))
    ok('monthly payments follow from 9.07 and 6.52 percent over ten years', [round(payment(120468, .0907)), round(payment(21500, .0652))], [int(ME[PARENT + '_MDN10YRPAY']), int(ME[STUDENT + '_MDN10YRPAY'])])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def official(path):
    z = zipfile.ZipFile(path); n = next(x for x in z.namelist() if x.endswith('Field-of-Study.csv') and not x.startswith('__'))
    new = [{k: r[k] for k in ALL[0]} for r in csv.DictReader(io.TextIOWrapper(z.open(n), 'utf-8-sig')) if r['CIPCODE'] == '5005' and r['CREDLEV'] == '3']
    print('SAME' if new == ALL else 'DIFFERENT', len(new), 'rows'); return new != ALL
if __name__ == '__main__':
    if '--official' in sys.argv: sys.exit(official(sys.argv[sys.argv.index('--official') + 1]))
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
