#!/usr/bin/env python3
"""Who is in default on federal student loans: makes the tables from the extracts in sources/ and checks this page.
  python3 build/count.py                   writes tables/*.tsv from sources/
  python3 build/count.py --check           makes the tables again, compares them, and tests lines of README.md and the percentages of ALT.txt
  python3 build/count.py --papers FOLDER   takes the extracts out of the original files once more and compares them with sources/
                                           (needs pdftotext and the Python package xlrd; file names and addresses: sources.tsv)
  python3 build/count.py --papers FOLDER --write   the same, and writes sources/"""
import csv, html, io, os, re, subprocess, sys, zipfile
from decimal import Decimal, ROUND_HALF_UP
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8').read()
rows = lambda n: list(csv.DictReader(io.StringIO(read(f'{S}/{n}')), delimiter='\t'))
out = lambda r: '\n'.join('\t'.join(map(str, x)) for x in r) + '\n'
END = {'Q1': '12-31', 'Q2': '03-31', 'Q3': '06-30', 'Q4': '09-30'}
GROUPS = ["bachelor's degree or higher", "associate's degree", 'undergraduate certificate', 'no degree, still enrolled at a 4-year school', 'no degree, still enrolled at a less-than-4-year school', 'no degree, not enrolled']

# ------------------------------------------------------------------ out of the original files
def words(folder, name, layout=False):
    r = subprocess.run(['pdftotext'] + (['-layout'] if layout else []) + [f'{folder}/{name}', '-'], capture_output=True, text=True, check=True).stdout
    return r if layout else ' '.join(r.split())

PASSAGES = [('in_default_2019_by_loan', 'fr_2023_idr_nprm.pdf', 1910, '63 percent of the borrowers in default had an original loan balance of $12,000 or less'),
 ('day_of_that_count', 'fr_2023_idr_nprm.pdf', 1910, 'analysis of data for the defaulted borrower population, conducted in FSA’s Enterprise Data Warehouse, with data as of December 31, 2019'),
 ('in_default_2021_by_level', 'fr_2023_idr_nprm.pdf', 1903, 'Department data on borrowers in default as of December 31, 2021 show that 90 percent of borrowers who are in default on their Federal student loans had only borrowed for their undergraduate education. Just 1 percent of borrowers who are in default had loans only for graduate studies. Similarly, just 5 percent of borrowers who only have graduate debt are in default on their loans, compared with 19 percent of those who have debt from undergraduate programs'),
 ('in_default_2015', 'fr_2024_hardship.pdf', 87140, 'more than half of borrowers in default as of 2015 owed less than $10,000'),
 ('rates_2011_class', 'cea_20160718.pdf', '41-42', 'Roughly a quarter of borrowers with initial debt of less than $5,000'),
 ('small_loans_2011_class', 'cea_20160718.pdf', 42, 'loans of less than $10,000 accounted for nearly two-thirds of all defaults'),
 ('finished_or_not_2011_class', 'cea_20160718.pdf', 41, 'non-completers had default rates of 25 percent after three years, compared with just 9 percent among completers'),
 ('finished_or_not_at_every_size_2011_class', 'cea_20160718.pdf', '42-43', 'defaults are far less'),
 ('finished_or_not_at_every_size_continued', 'cea_20160718.pdf', 43, 'common among completers regardless of debt size'),
 ('finished_small_and_large_debt_2011_class', 'cea_20160718.pdf', 43, 'have similar likelihoods of defaulting as those who graduated with larger amounts of debt'),
 ('who_finished_2011_class', 'cea_20160718.pdf', 43, 'fewer than 1 in 6 undergraduate borrowers with only $5,000 of initial debt completed college, compared to nearly 2 in 3 borrowers with over $20,000 in debt'),
 ('why_small_loans_2011_class', 'cea_20160718.pdf', 5, 'Defaults are concentrated among borrowers with small-volume loans, in large part because these borrowers are less likely to have completed their degrees'),
 ('two_reasons_2011_class', 'cea_20160718.pdf', 42, 'The higher likelihood of default combined with greater numbers of borrowers with small loans means that loans of less than $10,000 accounted for nearly two-thirds of all defaults'),
 ('debt_when_repayment_began', 'cea_20160718.pdf', 42, 'Loan size is based on balance of loan when entering repayment'),
 ('federal_loans_only', 'cea_20160718.pdf', 55, 'it is limited to federal student loans')]

def figure_27(folder):
    """the five shares in parentheses in Figure 27 (printed page 42, page 43 of the file), each matched to the debt size that stands under it"""
    t = subprocess.run(['pdftotext', '-bbox', '-f', '43', '-l', '43', f'{folder}/cea_20160718.pdf', '-'], capture_output=True, text=True, check=True).stdout
    w = [(html.unescape(m[4]), (float(m[1]) + float(m[3])) / 2, float(m[2])) for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="[\d.]+">(.*?)</word>', t)]
    a, b = (next(y for s, x, y in w if s == k) for k in ('27.', '28.')); w = [q for q in w if a < q[2] < b]
    share = [(x, s.strip('(%)')) for s, x, y in w if re.fullmatch(r'\(\d+%\)', s)]; size = sorted((x, s) for s, x, y in w if re.fullmatch(r'[<>]?\d+K(-\d+K)?', s))
    r = [min(share, key=lambda q: abs(q[0] - x)) for x, s in size]; assert len(size) == len(share) == len(set(r)) == 5, (size, share)
    return out([['debt_size_as_printed', 'percent_of_all_defaults']] + [[s, q[1]] for (x, s), q in zip(size, r)])

def from_papers(folder):
    import xlrd
    got = {}
    def sheet(book, name, cols):
        s = xlrd.open_workbook(f'{folder}/{book}').sheet_by_name(name); y = None; r_ = []
        for r in range(6, s.nrows):
            v = s.row_values(r)
            if isinstance(v[0], float): y = int(v[0])
            if str(v[1]).strip('*') in END and y: q = v[1].strip('*'); r_.append([f'{y - (q == "Q1")}-{END[q]}'] + [f'{v[c]:g}' for c in cols])
        return r_
    got['in_default_by_quarter.tsv'] = out([['day', 'dollars_billions', 'recipients_millions']] + sheet('fsa_PortfoliobyLoanStatus.xls', 'Federally Managed', (12, 13)))
    size = ['under_5k', '5k_to_10k', '10k_to_20k', '20k_to_40k', '40k_to_60k', '60k_to_80k', '80k_to_100k', '100k_to_200k', '200k_and_more']
    got['all_borrowers_by_debt_size.tsv'] = out([['day'] + [f'{s}_{u}' for s in size for u in ('billions', 'millions')]] + sheet('fsa_Portfolio-by-Debt-Size.xls', 'Portfolio by Debt Size', range(2, 20)))
    p = [['name', 'original_file', 'printed_page', 'words']]
    for n, f, page, w in PASSAGES:
        assert w in words(folder, f), ('these words are not in the file', n); p.append([n, f, page, w])
    got['passages.tsv'] = out(p); got['cea_defaults_by_debt_size.tsv'] = figure_27(folder)
    t = words(folder, 'nces_2018410.pdf', True); num = lambda s: re.findall(r'(?<![\d.,])\d+\.\d+', s)
    part = lambda a, b: t[t.index(a):][:t[t.index(a):].index(b)]
    lab = ['Attained bachelor', 'Attained associate', 'Attained undergraduate cert', 'Never attained, enrolled at 4', 'Never attained, enrolled at less', 'Never attained, not enrolled']
    t1 = part('Table 1.\nPREVALENCE', 'Table 2.\nLOAN AMOUNT OWED: Among'); t4 = part('Table 4.\nSTUDENT LOAN DEFAULTS', 'Table 5.\nPAYING OFF'); c4 = t[[m.start() for m in re.finditer(r'Table C-4\.', t)][0]:]; c4 = c4[:c4.index('Table C-5')]
    first = lambda block, l: num(next(x for x in block.split('\n') if x.strip().startswith(l)))
    r = [['group_six_years_after_starting', 'borrowed_1996_class_20_years', 'borrowed_2004_class_12_years', 'default_1996_class_20_years', 'default_1996_class_12_years', 'default_2004_class_12_years', 'error_1996_class_20_years', 'error_1996_class_12_years', 'error_2004_class_12_years']]
    for g, l in zip(['all'] + GROUPS, ['Total'] + lab): a, b, c = first(t1, l), first(t4, l), first(c4, l); r.append([g, a[0], a[2], *b[:3], *c[:3]])
    got['nces_borrowed_and_defaulted.tsv'] = out(r)
    q = lambda block: [num(x)[:3] for x in block[block.index('undergraduate education'):].split('\n') if x.strip().startswith(('Lowest 25', 'Lower middle', 'Upper middle', 'Highest 25'))][:4]
    lim = [('$222 to $5,525', '$26 to $6,125'), ('$5,526 to $13,250', '$6,126 to $13,848'), ('$13,251 to $21,793', '$13,849 to $22,953'), ('$21,794 or more', '$22,954 or more')]
    for a, b in lim:
        for z in re.findall(r'\$[\d,]+\d', a + ' ' + b): assert z in t4, z
    got['nces_default_by_sum_borrowed.tsv'] = out([['quarter', 'sum_1996_class_20_years', 'sum_2004_class_12_years', 'default_1996_class_20_years', 'default_1996_class_12_years', 'default_2004_class_12_years', 'error_1996_class_20_years', 'error_1996_class_12_years', 'error_2004_class_12_years']] + [[k, *l, *x, *e] for k, l, x, e in zip(('lowest', 'lower middle', 'upper middle', 'highest'), lim, q(t4[t4.index('Cumulative federal amount'):]), q(c4[c4.index('Cumulative federal amount'):]))])
    c6 = t[[m.start() for m in re.finditer(r'Table C-6\.', t)][2]:]; c6 = c6[c6.index('Cumulative federal amount'):]; c6 = [num(x) for x in c6[:c6.index('Received Pell')].split('\n') if num(x)]; assert len(c6) == 4 and all(len(x) == 5 for x in c6), c6
    got['nces_borrowers_by_quarter.tsv'] = out([['quarter', 'percent_of_borrowers_1996_class_20_years', 'percent_of_borrowers_2004_class_12_years']] + [[k, x[1], x[4]] for k, x in zip(('lowest', 'lower middle', 'upper middle', 'highest'), c6)])
    got['state_people_july_2026.tsv'] = out([['state', 'people']] + [[x['NAME'], x['POPESTIMATE2026']] for x in csv.DictReader(open(f'{folder}/census_NST-EST2026.csv', encoding='latin-1')) if x['NAME'] in ('Massachusetts', 'New Hampshire')])
    a = words(folder, 'nces_2011151.pdf', True); a = num(next(x for x in a[a.index('Table 1.'):].split('\n') if x.strip().startswith('Total  ')))           # certificate, associate, bachelor, enrolled 4-year, enrolled other, not enrolled
    b = words(folder, 'nces_2003151.pdf', True); b = b[b.index('Table 2.0-A'):]; b = num(next(x for x in b.split('\n') if x.strip().startswith('Total  ')))            # bachelor, associate, certificate, enrolled 4-year, enrolled other, not enrolled
    got['nces_where_they_stood_after_six_years.tsv'] = out([['group_six_years_after_starting', 'percent_1996_class', 'percent_2004_class']] + list(zip(GROUPS, b, [a[2], a[1], a[0], *a[3:]])))
    z = zipfile.ZipFile(f'{folder}/scorecard_institution_11022026.zip'); m = next(n for n in z.namelist() if n.endswith('.csv') and 'MACOSX' not in n); seen, r = set(), [['school_number', 'finished_people', 'finished_default', 'not_finished_people', 'not_finished_default']]
    for x in csv.DictReader(io.TextIOWrapper(z.open(m), 'utf-8-sig', errors='replace')):
        v = [x[f'BBRR3_FED_{g}_{k}'] for g in ('UGCOMP', 'UGNOCOMP') for k in ('N', 'DFLT')]
        if x['OPEID6'] not in seen and any(re.fullmatch(r'\d+', q) for q in (v[0], v[2])): seen.add(x['OPEID6']); r.append([x['OPEID6'], *v])
    got['scorecard_default_after_3_years_by_school.tsv'] = out(r); return got

# ------------------------------------------------------------------ the tables
def span(x):
    """a rate as printed: exact, or a range where the Department hides small numbers"""
    if re.fullmatch(r'[\d.]+', x): return float(x), float(x)
    if re.fullmatch(r'<=?[\d.]+', x): return 0., float(x.strip('<='))
    if re.fullmatch(r'>=?[\d.]+', x): return float(x.strip('>=')), 1.
    if re.fullmatch(r'[\d.]+-[\d.]+', x): return tuple(map(float, x.split('-')))

def facts():
    f = {}; w = {r['name']: r['words'] for r in rows('passages.tsv')}
    a, = map(int, re.findall(r'(\d+) percent', w['in_default_2019_by_loan'])); f['size'] = a, 100 - a
    f['states'] = {r['state']: int(r['people']) for r in rows('state_people_july_2026.tsv')}
    f['finished'] = tuple(map(int, re.findall(r'(\d+) percent', w['finished_or_not_2011_class'])))
    f['by_sum'] = {r['quarter']: r for r in rows('nces_default_by_sum_borrowed.tsv')}
    f['level'] = tuple(map(int, re.findall(r'(\d+) percent', w['in_default_2021_by_level'])))
    f['quarters'] = {r['day']: (float(r['dollars_billions']), float(r['recipients_millions'])) for r in rows('in_default_by_quarter.tsv')}
    f['debt'] = {r['day']: r for r in rows('all_borrowers_by_debt_size.tsv')}
    s = {r['group_six_years_after_starting']: r for r in rows('nces_where_they_stood_after_six_years.tsv')}; n = {r['group_six_years_after_starting']: r for r in rows('nces_borrowed_and_defaulted.tsv')}
    f['degree'] = {}
    for c, y in (('1996', '20'), ('2004', '12')):
        part = {g: float(s[g][f'percent_{c}_class']) * float(n[g][f'borrowed_{c}_class_{y}_years']) / 100 for g in GROUPS}; rate = {g: float(n[g][f'default_{c}_class_{y}_years']) for g in GROUPS}
        bad = {g: part[g] * rate[g] / 100 for g in GROUPS}; P, B = sum(part.values()), sum(bad.values())
        f['degree'][c] = {'rows': {g: (100 * part[g] / P, rate[g], float(n[g][f'error_{c}_class_{y}_years']), 100 * bad[g] / B) for g in GROUPS}, 'borrowed': P, 'borrowed_printed': float(n['all'][f'borrowed_{c}_class_{y}_years']), 'default': 100 * B / P, 'default_printed': float(n['all'][f'default_{c}_class_{y}_years'])}
    f['score'] = {}
    for g in ('finished', 'not_finished'):
        v = [(int(r[g + '_people']), span(r[g + '_default'])) for r in rows('scorecard_default_after_3_years_by_school.tsv') if r[g + '_people'].isdigit()]; k = sum(p for p, q in v if q)
        f['score'][g] = k, 100 * sum(p * q[0] for p, q in v if q) / k, 100 * sum(p * q[1] for p, q in v if q) / k, sum(p for p, q in v if not q)
    return f

def up(x):
    """a whole percent; a half goes up, as the report writes it (44.5 is 45 percent)"""
    return int(Decimal(str(x)).quantize(Decimal(1), ROUND_HALF_UP))

def half(col, share):
    """of all who defaulted: the part in the two lower quarters by sum borrowed, each quarter with its printed share of the borrowers"""
    w = {r['quarter']: float(r[share]) for r in rows('nces_borrowers_by_quarter.tsv')}; x = [(r['quarter'], w[r['quarter']] * float(r[col])) for r in rows('nces_default_by_sum_borrowed.tsv')]
    return 100 * sum(v for k, v in x if k.startswith('low')) / sum(v for k, v in x)

def halves(): return up(half('default_2004_class_12_years', 'percent_of_borrowers_2004_class_12_years')), up(half('default_1996_class_20_years', 'percent_of_borrowers_1996_class_20_years'))

SIZES = {'<5K': 'under $5,000', '5K-10K': '$5,000 to $10,000', '10K-20K': '$10,000 to $20,000', '20K-40K': '$20,000 to $40,000', '>40K': 'over $40,000'}
def by_debt():
    """the bars of CARD__v2.png: (debt when repayment began, percent of all defaults)"""
    r = rows('cea_defaults_by_debt_size.tsv'); assert [x['debt_size_as_printed'] for x in r] == list(SIZES); return [(SIZES[x['debt_size_as_printed']], int(x['percent_of_all_defaults'])) for x in r]

def tables(f):
    t = {}; a, c = f['size']; h = halves()
    t['1_in_default_2019_by_sum_borrowed.tsv'] = out([['originally_borrowed', 'percent_of_people_in_default', 'how'], ['$12,000 or less', a, 'printed'], ['more than $12,000', c, 'the rest of 100']])
    t['2_five_counts.tsv'] = out([['who', 'percent_of_defaulters', 'with_a_loan', 'how'], ['began to repay in fiscal 2011, defaulted within 3 years', sum(v for k, v in by_debt()[:2]), 'a debt under $10,000 when repayment began', 'figure 27, 35 and 31; the text says nearly two-thirds'],
        ['in default in 2015', 'more than 50', 'under $10,000 owed', 'printed'], ['in default on December 31, 2019', a, '$12,000 or less originally borrowed', 'printed'],
        ['defaulters with undergraduate borrowing, started college in 2003-04, within 12 years', h[0], '$13,848 or less for undergraduate study', 'our arithmetic: the two lower quarters, with the borrower shares of NCES table C-6'],
        ['defaulters with undergraduate borrowing, started college in 1995-96, within 20 years', h[1], '$13,250 or less for undergraduate study', 'our arithmetic: the two lower quarters, with the borrower shares of NCES table C-6']])
    r = [['started_college', 'six_years_later', 'percent_of_borrowers', 'percent_who_defaulted', 'standard_error', 'percent_of_all_who_defaulted']]
    for k, n in (('1996', '1995-96, default within 20 years'), ('2004', '2003-04, default within 12 years')): r += [[n, g, f'{v[0]:.1f}', f'{v[1]:.1f}', f'{v[2]:.2f}', f'{v[3]:.1f}'] for g, v in f['degree'][k]['rows'].items()]
    t['3_default_by_degree.tsv'] = out(r)
    t['4_people_in_default_by_quarter.tsv'] = out([['day', 'dollars_billions', 'recipients_millions', 'dollars_per_recipient']] + [[d, *v, f'{1000 * v[0] / v[1]:.0f}'] for d, v in f['quarters'].items()])
    d = f['debt'][max(f['debt'])]; k = [x[:-9] for x in d if x.endswith('_billions')]
    t['5_all_borrowers_by_debt_size_newest.tsv'] = out([['day', 'owed_now', 'dollars_billions', 'borrowers_millions']] + [[d['day'], x, d[x + '_billions'], d[x + '_millions']] for x in k])
    t['6_default_by_sum_borrowed.tsv'] = read(f'{S}/nces_default_by_sum_borrowed.tsv')
    t['8_borrowers_by_quarter_of_sum_borrowed.tsv'] = read(f'{S}/nces_borrowers_by_quarter.tsv')
    t['7_scorecard_default_after_3_years.tsv'] = out([['undergraduates_who_began_to_repay_july_2015_to_june_2017', 'people_counted', 'lowest_possible_percent', 'highest_possible_percent', 'people_without_a_printed_rate']] + [[n, v[0], f'{v[1]:.1f}', f'{v[2]:.1f}', v[3]] for n, v in (('finished', f['score']['finished']), ('did not finish', f['score']['not_finished']))])
    t['9_defaults_by_debt_when_repayment_began.tsv'] = out([['debt_when_repayment_began', 'percent_of_all_defaults_within_3_years']] + [list(x) for x in by_debt()])
    return t

ORDER = [GROUPS[5], GROUPS[2], GROUPS[4], GROUPS[3], GROUPS[1], GROUPS[0]]
NAMES = {GROUPS[5]: 'Out of school, no degree or certificate', GROUPS[2]: 'Certificate', GROUPS[4]: 'Still enrolled at a less-than-4-year school, no degree or certificate', GROUPS[3]: 'Still enrolled at a 4-year school, no degree or certificate', GROUPS[1]: "Associate's degree", GROUPS[0]: "Bachelor's degree or higher"}

def readme_lines(f):
    """(all the lines above the first heading, in their order; lines further down that must stand there word for word)"""
    a, c = f['size']; q = f['quarters']; n, o, z = q['2026-09-30'], q['2025-09-30'], q['2019-12-31']; d = f['degree']['2004']['rows']; e = f['degree']['1996']['rows']; none = lambda x: sum(x[g][3] for g in GROUPS[3:])
    debt = f['debt']['2026-09-30']; low = [float(debt[x + '_billions']) for x in ('under_5k', '5k_to_10k', '10k_to_20k')]; lowp = [float(debt[x + '_millions']) for x in ('under_5k', '5k_to_10k', '10k_to_20k')]; big = float(debt['200k_and_more_billions'])
    p = lambda g: up(d[g][1]); mean = lambda x: 1000 * x[0] / x[1]; h = halves(); s = f['score']; lo, hi = f['by_sum']['lowest'], f['by_sum']['highest']
    top = ['# Most people in default on student loans had borrowed $12,000 or less',
     f'At the end of 2019, {a}% of the people in default on federal student loans had borrowed $12,000 or less. The remaining {c}% had borrowed more than $12,000.',
     f'Within 12 years, {p(GROUPS[5])}% of borrowers who were out of school without a credential at year six had defaulted, as had {p(GROUPS[2])}% with a certificate and {p(GROUPS[0])}% with at least a bachelor\'s degree. These are borrowers who first entered college in 2003-04.',
     f'At the end of 2021, {f["level"][1]}% of the people in default had borrowed only for graduate school, and {f["level"][0]}% only for undergraduate study.',
     f'On September 30, 2026, Federal Student Aid (FSA), an office of the Education Department, counted {n[1]:g} million recipients with federally managed loans in default, totaling ${n[0]:g} billion. The table gives no breakdown by loan size.',
     f'![Two panels. In default at the end of 2019, by what they had borrowed: $12,000 or less {a}%, more than $12,000 {c}%. Defaulted within 12 years, borrowers who started college in 2003-04, by where they stood six years later: ' + ', '.join(f'{NAMES[g][0].lower() + NAMES[g][1:]} {p(g)}%' for g in ORDER) + '](CARD.png)',
     '| Originally borrowed | Share of the people in default, end of 2019 |', '|---|---:|', f'| $12,000 or less | {a}% |', f'| More than $12,000 | {c}% |', f'{c}% is the rest of 100%.',
     '"Left with no degree or certificate" in our short text means: out of school, without a degree or certificate, six years after starting. Students could go back later.']
    l = [f'| {t} | {x[1]:g} million | ${x[0]:g} billion | ${mean(x):,.0f} |' for t, x in (('Dec. 31, 2019', z), ('Sept. 30, 2025', o), ('Sept. 30, 2026', n))]
    l += [f'In the year to September 30, 2026, the count rose by {n[1] - o[1]:.1f} million and the balance in default by ${n[0] - o[0]:.0f} billion. The average balance in default per recipient was about ${round(mean(z), -3):,.0f} at the end of 2019, ${round(mean(o), -2):,.0f} in September 2025 and ${round(mean(n), -2):,.0f} in September 2026.',
     f'In July 2026 Massachusetts had {f["states"]["Massachusetts"]:,} residents and New Hampshire had {f["states"]["New Hampshire"]:,}, or {sum(f["states"].values()):,} together.',
     f'| In default on December 31, 2019 | {a}% | $12,000 or less originally borrowed |', f'| Defaulters with undergraduate borrowing, started college in 2003-04, within 12 years | About {h[0]}% | $13,848 or less borrowed for undergraduate study |', f'| Defaulters with undergraduate borrowing, started college in 1995-96, within 20 years | About {h[1]}% | $13,250 or less borrowed for undergraduate study |',
     f'{100 - d[GROUPS[0]][3]:.0f}% of the 2003-04 starters who defaulted had no bachelor\'s degree six years after they started, and {none(d):.0f}% had no degree or certificate at all. For the 1995-96 starters it was {100 - e[GROUPS[0]][3]:.0f}% and {none(e):.0f}%.',
     f'Between {s["not_finished"][1]:.0f}% and {s["not_finished"][2]:.0f}% of those who didn\'t finish were in default three years later, and {s["finished"][1]:.0f}% to {s["finished"][2]:.0f}% of those who did.',
     f'On September 30, 2026, {debt["200k_and_more_millions"]} million people owed $200,000 or more each, ${big:g} billion together. The {sum(lowp):.1f} million who owed less than $20,000 each owed ${sum(low):.1f} billion together, {100 * sum(low) / big:.0f}% as much.',
     f'- The count by sum borrowed is of 2019. The table of 2026 doesn\'t split the {n[1]:g} million by loan size, and the average balance in default is higher: ${mean(n):,.0f} in September 2026 against ${mean(z):,.0f} at the end of 2019.',
     f'- Does borrowing less itself cause default? These figures can\'t tell us. Among 2003-04 starters, {up(lo["default_2004_class_12_years"])}% of the quarter who borrowed least for undergraduate study defaulted within 12 years, against {up(hi["default_2004_class_12_years"])}% of the quarter who borrowed most. For 1995-96 starters, the two rates were {up(lo["default_1996_class_12_years"])}% and {up(hi["default_1996_class_12_years"])}% after 12 years and {up(lo["default_1996_class_20_years"])}% each after 20 years ({lo["default_1996_class_20_years"]}% and {hi["default_1996_class_20_years"]}%).',
     f'- Certificate holders among the 2003-04 starters defaulted about as often as those who were out of school without a degree or certificate: {d[GROUPS[2]][1]}% and {d[GROUPS[5]][1]}%. The wide gap is to people with a bachelor\'s degree, {d[GROUPS[0]][1]}%.']
    b = by_debt(); cap = lambda s: s[0].upper() + s[1:]
    l += [f'![{read(ROOT + "/ALT__v2.txt").strip()}](CARD__v2.png)', *(f'| {cap(k)} | {v}% |' for k, v in b),
     f'The first two, {b[0][1]}% and {b[1][1]}%, make {b[0][1] + b[1][1]}%. The report says "nearly two-thirds of all defaults". The five shares are rounded and add up to {sum(v for k, v in b)}%.']
    assert up(lo['default_1996_class_20_years']) == up(hi['default_1996_class_20_years'])
    for g in ORDER: l.append(f'| {NAMES[g]} | {d[g][1]:.1f}% | {d[g][2]:.2f} | {e[g][1]:.1f}% | {d[g][3]:.0f}% |')
    return top, l

def check():
    bad = 0
    def ok(what, good, note=''):
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what, note if not good else '')
    f = facts(); t = tables(f)
    ok('no table too many or too few', sorted(os.listdir(T)) == sorted(t), str(sorted(os.listdir(T))))
    for n, x in t.items(): ok('made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    for k, d in f['degree'].items(): ok(f'class of {k}: our six groups add up to the printed share who borrowed and who defaulted (within 0.15)', abs(d['borrowed'] - d['borrowed_printed']) < .15 and abs(d['default'] - d['default_printed']) < .15, str(d))
    lines = read(f'{ROOT}/README.md').split('\n'); top, further = readme_lines(f); first = next((i for i, l in enumerate(lines) if l.startswith('## ')), len(lines)); there = [l for l in lines[:first] if l]
    for k in range(max(len(top), len(there))):
        a, b = (x[k] if k < len(x) else '(no line)' for x in (top, there)); ok(f'README above the first heading, line {k + 1}: ' + a[:80], a == b, '\n     stands there: ' + b)
    for l in further: ok('README further down has: ' + l[:80], l in lines[first:], '\n     should be: ' + l)
    want = sorted([f['size'][0], f['size'][1], f['level'][1]] + [up(v[1]) for v in f['degree']['2004']['rows'].values()]); got = sorted(map(int, re.findall(r'(\d+)%', read(f'{ROOT}/ALT.txt'))))
    ok('ALT.txt has the percentages of the card, each once, and no other', got == want, f'{got} against {want}')
    alt = read(f'{ROOT}/ALT__v2.txt'); b = by_debt(); ok('ALT__v2.txt has the five bars of the second card and the 63%, and no other percentage', all(f'{k} {v}%' in alt for k, v in b) and [int(x) for x in re.findall(r'(\d+)%', alt)] == [v for k, v in b] + [f['size'][0]], alt)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    v = sys.argv[1:]
    if '--check' in v: sys.exit(1 if check() else 0)
    if '--papers' in v:
        got = from_papers(v[v.index('--papers') + 1]); bad = 0
        for n, x in got.items():
            if '--write' in v: open(f'{S}/{n}', 'w', encoding='utf-8').write(x)
            same = os.path.exists(f'{S}/{n}') and read(f'{S}/{n}') == x; bad += not same; print('OK  ' if same else 'BAD ', 'taken from the original again, same text:', n)
        print('PAPERS OK' if not bad else f'{bad} BAD')
        sys.exit(1 if bad or sorted(got) != sorted(os.listdir(S)) else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables(facts()).items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print(n)
