#!/usr/bin/env python3
"""Marijuana at 65+ and at 12 to 17: makes the tables from the saved files of the federal survey.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          makes the tables again and compares them, counts both lines a second way,
                                          and compares README.md (title and lines above the picture word for word, its two tables,
                                          the percents under "What speaks against a big reading") and ALT.txt (title, percents, first year ahead)
  python3 build/count.py --papers FOLDER  counts both lines again from freshly downloaded files (FOLDER/nsduh/*.csv) and reads
                                          the report on high school seniors again (FOLDER/mtf_1975_2022_ED627366.pdf, needs pdftotext)"""
import csv, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
YEARS = range(2002, 2026)
TITLE = 'Marijuana is now more common at 65+ than at 12 to 17'
read = lambda p: open(p, encoding='utf-8', errors='replace').read()

def rows(name, folder=None):
    """(answer, age group) -> the row of the official table"""
    out = {}
    for r in csv.DictReader(open(f'{folder or S + "/survey"}/{name}.csv', encoding='utf-8')):
        c = list(r); out[r[c[0]].split(' - ')[0], r[c[1]]] = r
    return out
def cell(r):
    return {'pct': 100 * float(r['Row %']), 'se': 100 * float(r['Row % SE']), 'lo': 100 * float(r['Row % CI (lower)']), 'hi': 100 * float(r['Row % CI (upper)']),
            'people': int(float(r['Weighted Count'])), 'answers': int(r.get('Unweighted Count') or 0)}
def used(name, words, folder=None):
    m = [r for (a, g), r in rows(name, folder).items() if a == '1' and words in g]; assert len(m) == 1, (name, words, len(m)); return cell(m[0])
kids = lambda y: used(f'{y}_CATAG3_MRJMON', '12-17')
old = lambda y: used(f'{y}_AGE_MRJMON', '65 years old or older')

def by_people(y, lo, hi, folder=None):
    """second way: people who used it divided by all people of these ages, from the finer age groups and the counts of people"""
    u = n = 0
    for (a, g), r in rows(f'{y}_AGE_MRJMON', folder).items():
        m = re.findall(r'\d+', g.split(' - ')[-1])
        if a in '01' and m and 'Respondent' in g:
            first, last = int(m[0]), (999 if 'or older' in g else int(m[-1]))
            if first >= lo and last <= hi: k = float(r['Weighted Count']); n += k; u += k * (a == '1')
    return 100 * u / n, u

def seniors(text):
    out = {}; ys = []
    for l in text.split('\n'):
        y = [int(x) for x in re.findall(r'\b((?:19|20)\d\d)(?:ff)?(?=\s|$)', l)]
        if len(y) >= 10: ys = y
        elif l.startswith('Marijuana/Hashish') and ys:
            v = [float(x) for x in re.findall(r'(?<![\d+-])\d+\.\d', l)][:len(ys)]
            for a, b in zip(ys, v): out.setdefault(a, b)
    return out

def tables():
    t = {}; f = lambda x: f'{x:.1f}'
    a = [['year', 'ages_12_to_17_percent', 'standard_error', 'answers_of_users', 'users', 'ages_65_and_older_percent', 'standard_error', 'answers_of_users', 'users', 'older_minus_younger_points', 'gap_in_standard_errors']]
    for y in YEARS:
        k, o = kids(y), old(y); a.append([y, f(k['pct']), f"{k['se']:.2f}", k['answers'], k['people'], f(o['pct']), f"{o['se']:.2f}", o['answers'], o['people'], f(o['pct'] - k['pct']), f((o['pct'] - k['pct']) / math.hypot(k['se'], o['se']))])
    t['1_past_month_use_2002_2025.tsv'] = a
    b = [['ages', 'percent_2002', 'percent_2025', 'change_points']]
    for n, w, src in (('12 to 17', '12-17', 'CATAG3'), ('18 to 25', '18-25', 'CATAG3'), ('26 to 34', '26-34', 'CATAG3'), ('35 to 49', '35-49', 'CATAG3'), ('50 to 64', 'between 50 and 64', 'AGE'), ('65 and older', '65 years old or older', 'AGE')):
        p, q = (used(f'{y}_{src}_MRJMON', w)['pct'] for y in (2002, 2025)); b.append([n, f(p), f(q), f'{q - p:+.1f}'])
    t['2_every_age_2002_and_2025.tsv'] = b
    c = [['ages', 'percent_2025', 'standard_error', 'users']]
    for n, w in (('12 and 13', '12 or 13'), ('14 and 15', '14 or 15'), ('16 and 17', '16 or 17'), ('65 and older', '65 years old or older')):
        r = used('2025_AGE_MRJMON', w); c.append([n, f(r['pct']), f"{r['se']:.2f}", r['people']])
    t['3_inside_the_younger_group_2025.tsv'] = c
    d = [['years', 'ages_12_to_17_percent', 'standard_error', 'ages_65_and_older_percent', 'standard_error']]
    for y in ('2004-2005', '2010-2011', '2018-2019', '2021-2022', '2022-2023', '2023-2024'):
        k, o = used(f'restricted_{y}', '12-17'), used(f'restricted_{y}', '65 or Older'); d.append([y, f(k['pct']), f"{k['se']:.2f}", f(o['pct']), f"{o['se']:.2f}"])
    t['4_same_count_in_the_full_file_two_years_each.tsv'] = d
    s = seniors(read(f'{S}/high_school_seniors_1975_2022.txt')); m = read(f'{S}/high_school_seniors_2025_2026.txt')
    e = [['year', 'percent_of_12th_graders', 'from']] + [[y, s[y], 'report 1975 to 2022, table 5-3'] for y in sorted(s)]
    e += [[2025, re.search(r'12th graders was ([\d.]+) percent in the 2025', m)[1], 'Marijuana Moment'], [2026, re.search(r'past month, ([\d.]+) percent of 12th', m)[1], 'Marijuana Moment']]
    t['5_high_school_seniors_1975_2026.tsv'] = e
    g = rows('2025_CATAG6_MRJMDAYS'); h = [['ages', 'percent_who_used_on_20_to_30_days', 'users']]
    for n, w in (('12 to 17', '12-17'), ('65 and older', '65 or Older')):
        r = cell(next(r for (a_, q), r in g.items() if a_ == '4' and w in q)); h.append([n, f(r['pct']), r['people']])
    t['6_almost_every_day_2025.tsv'] = h
    r = used('2010_AGE_MRJMON', 'between 50 and 64'); t['7_ages_50_to_64_in_2010.tsv'] = [['year', 'ages', 'percent', 'standard_error', 'answers_of_users'], [2010, '50 to 64', f(r['pct']), f"{r['se']:.2f}", r['answers']]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if good else f'{a} wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    far = [(y, g) for y in YEARS for g, lo, hi, p in (('12 to 17', 12, 17, kids(y)), ('65 and older', 65, 999, old(y))) if abs(by_people(y, lo, hi)[0] - p['pct']) > .11 or abs(by_people(y, lo, hi)[1] - p['people']) > 4000]
    ok('second way, people counted from the finer ages: 48 shares within 0.11 points', far, [])
    ok('years in which 65 and older are ahead', [y for y in YEARS if old(y)['pct'] > kids(y)['pct']], [2023, 2024, 2025])
    ok('65 and older under 1 percent in every year to 2012', max(old(y)['pct'] for y in range(2002, 2013)) < 1)
    s = seniors(read(f'{S}/high_school_seniors_1975_2022.txt')); ok('high school seniors: 48 years, high 1978, low 1992', (len(s), max(s, key=s.get), s[1978], min(s, key=s.get), s[1992]), (48, 1978, 37.1, 1992, 11.9))
    st = read(f'{S}/study_of_legal_states_2008_2016_abstract.txt'); ok('study: its numbers', all(x in st for x in ('from 5.65% to 7.10%', '2.18% to 2.72%', '505 796', 'sensitive to omitted variables', 'OR, 1.28')))
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'); top = R.split('![')[0]; k, o = kids(2025), old(2025); k0, o0 = kids(2002), old(2002)
    pc, mil = (lambda r: f"{r['pct']:.1f}%"), (lambda r: f"{r['people'] / 1e6:.1f} million"); lead = min(y for y in YEARS if old(y)['pct'] > kids(y)['pct'])
    ok('README, title and lines above the picture, word for word', top.strip(), f"# {TITLE}\n\nIn 2025 {pc(o)} of Americans 65 and older had used marijuana in the past month, and {pc(k)} of kids 12 to 17. In 2002 it was {pc(o0)} and {pc(k0)}.\n\n"
       f"The older group moved ahead in {lead}. In 2025, an estimated {mil(o)} people aged 65 and older and {mil(k)} aged 12 to 17 had used marijuana in the past month.")
    c = {x: [used(f'2025_CATAG6_MRJMON', x)[q] for q in ('pct', 'people')] for x in ('12-17', '65 or Older')}; ok('the two tables of six age groups: 2025 as in table 1, 2010 as in table 7',
       (c['12-17'], c['65 or Older'], used('2010_CATAG6_MRJMON', '50-64')['pct']), ([k['pct'], k['people']], [o['pct'], o['people']], used('2010_AGE_MRJMON', 'between 50 and 64')['pct']))
    for y in (2002, 2012, 2019, 2021, 2022, 2023, 2024, 2025): a, b = kids(y), old(y); ok(f'README row {y}', f"| {y} | {a['pct']:.1f}% | {b['pct']:.1f}% | {b['pct'] - a['pct']:+.1f} | {math.hypot(a['se'], b['se']):.1f} |" in R)
    for l in tables()['2_every_age_2002_and_2025.tsv'].split('\n')[1:-1]: n, p, q, c = l.split('\t'); ok(f'README row {n}', f'| {n} | {p}% | {q}% |' in R)
    tab = {n[0]: [l.split('\t') for l in v.split('\n')[1:-1]] for n, v in tables().items()}; S12 = {r[0]: r[1] for r in tab['5']}; F = {r[0]: r for r in tab['4']}
    study = re.search(r'12 to 17 years, past-year CUD increased from ([\d.]+)% to ([\d.]+)%', st).groups() + re.search(r'past-month marijuana use after RML enactment increased from ([\d.]+)% to ([\d.]+)%', st).groups()
    want = [r[1] for r in tab['3'][:3]] + [S12[y] for y in ('2026', '2025', '1978', '1992')] + [F[y][i] for y in ('2022-2023', '2023-2024') for i in (1, 3)] + [r[2] for r in tab['2'][1:3]] + list(study)
    ok('README, what speaks against a big reading: every percent', sorted(re.findall(r'([\d.]+)%', R.split('## What speaks against')[1].split('\n## ')[0])), sorted(want))
    ok('ALT: its title and the first year ahead', f'"{TITLE}"' in A and f'{lead}, the first year the older group leads' in A)
    ok('ALT: its percents', sorted(set(re.findall(r'[\d.]+%', A))), sorted({f"{v['pct']:.1f}%" for v in (k, o, k0, o0)}))
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(d):
    bad = 0
    for y in YEARS:
        for g, lo, hi, p in (('12 to 17', 12, 17, kids(y)), ('65 and older', 65, 999, old(y))):
            v = by_people(y, lo, hi, d + '/nsduh')[0]; same = abs(v - p['pct']) <= .11; bad += not same
            if y in (2002, 2023, 2025) or not same: print(y, g, f'{v:.2f}', 'SAME' if same else f"DIFFERENT, table {p['pct']:.1f}")
    x = seniors(re.sub(r' {3,}', '  ', subprocess.run(['pdftotext', '-layout', f'{d}/mtf_1975_2022_ED627366.pdf', '-'], capture_output=True, text=True).stdout.split('TABLE 5-3', 1)[1])); q = x.get(1978), x.get(1992); bad += q != (37.1, 11.9); print('high school seniors 1978 and 1992', *q)
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
