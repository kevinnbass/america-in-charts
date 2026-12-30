#!/usr/bin/env python3
"""Who do children live with when their parents live apart: makes the tables from the saved official files and tests them.
  python3 build/count.py --check           tests the tables, README.md and ALT.txt against each other (needs nothing else)
  python3 build/count.py --papers FOLDER   makes the tables again from the saved sources in FOLDER, writes them if missing, compares if there
FOLDER holds the files named in sources.tsv. --papers needs the Python package xlrd and the program pdftotext."""
import csv, html, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
pct = lambda a, b: f'{100 * a / b:.2f}'
read = lambda p: open(p, encoding='utf-8', errors='replace').read()

def sheet(path):
    import xlrd
    s = xlrd.open_workbook(path).sheet_by_index(0)
    return [s.row_values(r) for r in range(s.nrows)]

def nums(row): return [int(round(x)) for x in row[1:] if isinstance(x, float)]
def label(x): return (str(int(x)) if isinstance(x, float) else str(x)).strip()

def ch(path):
    """rows of a Census CH table: (year, notes, numbers); two rows for one year stay two rows"""
    out = []
    for r in sheet(path):
        m = re.match(r'(19\d\d|20\d\d)(?:\s*Census|\*)?\s*([a-z, ]*)$', label(r[0])); n = nums(r)
        if m and len(n) >= 5: out.append((int(m[1]), m[2].replace(' ', ''), n))
    return out

def pick(rows):
    """one row a year: the revised one (r); in 2007 the one with the new questions (y), which later years go on with"""
    d = {}
    for y, note, n in rows:
        if y not in d or 'r' in note: d[y] = note, n
        if y == 2007 and note == 'y': d[y] = note, n
    return d

def pdf(path): return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True, check=True).stdout

def make(P):
    f = lambda n: os.path.join(P, n); t = {}
    c = pick(ch(f('ch1.xls'))); rows = []
    for y in sorted(c):
        note, (total, two, one, mom, dad, rel, non) = c[y]
        rows.append([y, note, total, two, one, mom, dad, pct(mom, mom + dad), pct(dad, mom + dad)])
    t['1_children_by_parent_1960_2026.tsv'] = [['year', 'census_note', 'children_thousands', 'with_two_parents', 'with_one_parent', 'with_mother_only', 'with_father_only', 'mother_percent_of_one_parent', 'father_percent_of_one_parent']] + rows
    x = pdf(f('p60-285.pdf')); tot = [[int(n.replace(',', '')) for n in re.findall(r'\d+,\d{3}', l)] for l in x.split('\n') if re.match(r'\s+Total\s+\.', l)]
    a, m, d = [r for r in tot if len(r) == 15]; ys = [2022, 2019, 2017, 2015, 2013, 2011, 2009, 2007, 2005, 2003, 2001, 1999, 1997, 1995, 1993]
    t['2_custodial_parents_1993_2022.tsv'] = [['year', 'custodial_parents_thousands', 'mothers', 'fathers', 'mothers_percent', 'fathers_percent']] + [[y, a[i], m[i], d[i], pct(m[i], a[i]), pct(d[i], a[i])] for i, y in sorted(enumerate(ys), key=lambda z: z[1])]
    rows = []                                                                    # without children who have a widowed parent
    mo, fa = ({y: (k, n) for y, k, n in ch(f(n_)) if not (y == 2007 and k == 'y') and not (y in (1970, 1980, 2011) and 'r' not in k)} for n_ in ('ch5.xls', 'ch6.xls'))
    for y in sorted(mo):
        a_, b_ = mo[y][1], fa[y][1]; rows.append([y, a_[1], a_[4], b_[1], b_[4]])       # all, widowed
    for y in range(2015, 2024):
        r = next(r for r in sheet(f(f'c3_{y}.xls')) if label(r[0]).upper() == 'ALL CHILDREN'); n = nums(r); rows.append([y, sum(n[3:8]), n[4], sum(n[8:13]), n[9]])
    t['3_without_widowed_parents_1960_2023.tsv'] = [['year', 'with_mother_only', 'of_these_mother_widowed', 'with_father_only', 'of_these_father_widowed', 'widowed_percent_of_one_parent', 'mother_percent_without_widowed', 'father_percent_without_widowed']] + [
        [y, a_, aw, b_, bw, pct(aw + bw, a_ + b_), pct(a_ - aw, a_ + b_ - aw - bw), pct(b_ - bw, a_ + b_ - aw - bw)] for y, a_, aw, b_, bw in rows]
    rows = []
    for r in sheet(f('c3_2023.xls')):
        k = label(r[0]).lstrip('.')
        if k in ('Under 6 years', '6-11 years', '12-17 years'): n = nums(r); a_, b_ = sum(n[3:8]), sum(n[8:13]); rows.append([k, a_, b_, pct(a_, a_ + b_), pct(b_, a_ + b_)])
    t['4_by_age_of_child_2023.tsv'] = [['age_of_child', 'with_mother_only', 'with_father_only', 'mother_percent', 'father_percent']] + rows[:3]
    n = ' '.join(pdf(f('nebraska.pdf')).split()); g = lambda rx: re.search(rx, n).groups()
    ask = [int(g(rf'{k} (\d+) \d+\.\d')[0]) for k in ('Sole custody with mother', 'Sole custody with father', 'Joint custody', 'Other', 'No custody requested')]
    s = sum(ask[:4]); assert g(r'mother be granted sole custody of the child or children \((\d+)%\) \(n=(\d+)\)') == ('66', '252')
    con = g(r'Custody was a contested issue in ([\d.]+)% of cases \(n=(\d+)\)'); setl = g(r'settled in ([\d.]+)% of cases before reaching trial')
    d = ' '.join(pdf(f('dr46-38.pdf')).split()); j = re.search(r'from before 1985 until 2010.2014, from (\d+)% to (\d+)%', d).groups(); w = re.search(r'in 2010, they found that fully (\d+)% of all cases had a shared- custody arrangement .*? compared to only (\d+)% of divorces filed in 1989', d).groups()
    q = ' '.join(pdf(f('afcc_mnookin.pdf')).split()); k = re.search(r'literally (\d+) to (\d+) out of (\d+)', q).groups()
    i = ' '.join(re.sub('<[^>]+>', ' ', html.unescape(read(f('miller_news.html')))).split()); assert 'about half a day more time with their children than they gave fathers' in i and '372 judges' in i and 'An extra half day with a child each week' in i
    t['5_who_decides.tsv'] = [['what', 'value', 'source']] + [
        ['Nebraska, random sample of custody cases closed 2002 to 2012: cases', 392, 'nebraska.pdf page 7'], ['Nebraska: custody contested at trial, percent', con[0], 'nebraska.pdf page 36'], ['Nebraska: custody settled before trial, percent', setl[0], 'nebraska.pdf page 36'],
        ['Nebraska: complaints that asked for a custody arrangement', s, 'nebraska.pdf page 24, table 1'], ['Nebraska: asked for sole custody with the mother, percent of these', pct(ask[0], s), 'nebraska.pdf page 24, table 1'], ['Nebraska: asked for sole custody with the father, percent of these', pct(ask[1], s), 'nebraska.pdf page 24, table 1'],
        ['California 1984 and 1985: divorces decided by a judge, of 1,000', f'{k[0]} to {k[1]}', 'afcc_mnookin.pdf'], ['Judges who read the custody case in the experiment', 372, 'miller_news.html'], ['Extra time a week they gave the mother, days, about', 0.5, 'miller_news.html'],
        ['United States: shared physical custody after divorces before 1985, percent', j[0], 'dr46-38.pdf page 1137'], ['United States: after divorces of 2010 to 2014, percent', j[1], 'dr46-38.pdf page 1137'], ['Wisconsin: shared custody, divorces filed in 1989, percent', w[1], 'dr46-38.pdf page 1138'], ['Wisconsin: divorces filed in 2010, percent', w[0], 'dr46-38.pdf page 1138']]
    r = [[html.unescape(re.sub('<[^>]+>', ' ', z)).strip() for z in re.findall(r'<t[dh].*?</t[dh]>', tr, re.S)] for tr in re.findall(r'<tr.*?</tr>', read(f('nces_324_40.html')), re.S)]
    r70 = [z for z in next(z for z in r if z and z[0].startswith('1969-70')) if z]; law70 = [int(z.replace(',', '')) for z in r70[10:13]]
    law24 = [0, 0, 0]
    for z in csv.DictReader(open(f('ipeds_degrees_by_school__from_model_page.tsv'), encoding='utf-8'), delimiter='\t'):
        if z['school_year_ending'] == '2024' and z['field'] == 'law' and z['state_code'] and 1 <= int(z['state_code']) <= 56: law24 = [u + int(z[v] or 0) for u, v in zip(law24, ('total', 'men', 'women'))]
    t['6_law_degrees_1970_2024.tsv'] = [['school_year_ending', 'degrees', 'men', 'women', 'women_percent']] + [[y, *v, pct(v[2], v[0])] for y, v in ((1970, law70), (2024, law24))]
    return {k_: '\n'.join('\t'.join(map(str, z)) for z in v) + '\n' for k_, v in t.items()}

def table(n): return list(csv.DictReader(open(f'{T}/{n}', encoding='utf-8'), delimiter='\t'))

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    c = {int(r['year']): r for r in table('1_children_by_parent_1960_2026.tsv')}; p = {int(r['year']): r for r in table('2_custodial_parents_1993_2022.tsv')}; w = {int(r['year']): r for r in table('3_without_widowed_parents_1960_2023.tsv')}
    n = lambda r, k: int(r[k]); mom = lambda y: 100 * n(c[y], 'with_mother_only') / n(c[y], 'with_one_parent'); dad = lambda y: 100 * n(c[y], 'with_father_only') / n(c[y], 'with_one_parent')
    ok('years 1960 and 1968 to 2026', sorted(c), [1960, *range(1968, 2027)])
    ok('mother and father add up to one parent', all(abs(n(r, 'with_mother_only') + n(r, 'with_father_only') - n(r, 'with_one_parent')) <= 1 for r in c.values()))
    ok('mother 1970 and 2026', [round(mom(1970)), round(mom(2026))], [91, 81]); ok('father 1960, 1970, 1977, 2026', [round(dad(y)) for y in (1960, 1970, 1977, 2026)], [12, 9, 8, 19])
    ok('father below 20 percent in every year', all(dad(y) < 20 for y in c)); ok('mother between 81 and 93 percent in every year', all(81 < mom(y) < 93 for y in c))
    ok('second count: the marital status tables have the same mothers and fathers, 1960 to 2023', [y for y in w if abs(n(w[y], 'with_mother_only') - n(c[y], 'with_mother_only')) > 3 or abs(n(w[y], 'with_father_only') - n(c[y], 'with_father_only')) > 3], [2021])
    ok('without widowed parents: mother 1970, 2014, 2023', [round(float(w[y]['mother_percent_without_widowed'])) for y in (1970, 2014, 2023)], [92, 86, 83])
    ok('widowed percent 1970, 2023', [round(float(w[y]['widowed_percent_of_one_parent'])) for y in (1970, 2023)], [20, 5])
    ok('custodial parents: mothers 1993, 2022', [round(100 * n(p[y], 'mothers') / n(p[y], 'custodial_parents_thousands')) for y in (1993, 2022)], [84, 78]); ok('they add up (the report is 3 off in 2013)', all(abs(n(r, 'mothers') + n(r, 'fathers') - n(r, 'custodial_parents_thousands')) <= 3 for r in p.values()))
    ok('law degrees, women', [round(100 * n(r, 'women') / n(r, 'degrees')) for r in table('6_law_degrees_1970_2024.tsv')], [5, 56])
    v = {r['what']: r['value'] for r in table('5_who_decides.tsv')}; ok('Nebraska: settled and contested add up to 100', round(sum(float(z) for k, z in v.items() if 'settled before' in k or 'contested at' in k), 1), 100.0)
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt')
    for y in (1960, 1970, 1993, 2000, 2010, 2026):
        row = next((l for l in R.split('\n') if l.startswith(f'| {y} |')), ''); ok(f'README row {y}', [z for z in (f"{n(c[y], 'with_mother_only'):,}", f"{n(c[y], 'with_father_only'):,}", f'{mom(y):.0f}%', f'{dad(y):.0f}%') if z not in row], [])
    for y in (1960, 1970, 2026): ok(f'ALT {y}', f'{mom(y):.0f}%' in A and f'{dad(y):.0f}%' in A)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    r = 0
    if '--papers' in sys.argv:
        os.makedirs(T, exist_ok=True)
        for n_, x_ in make(sys.argv[sys.argv.index('--papers') + 1]).items():
            q_ = f'{T}/{n_}'
            if not os.path.exists(q_): open(q_, 'w', encoding='utf-8').write(x_); print('written', n_)
            else: same = read(q_) == x_; r |= not same; print('OK   same text from the sources:' if same else 'BAD  differs:', n_)
    if '--check' in sys.argv: r |= bool(check())
    if len(sys.argv) == 1: sys.exit(__doc__)
    sys.exit(r)
