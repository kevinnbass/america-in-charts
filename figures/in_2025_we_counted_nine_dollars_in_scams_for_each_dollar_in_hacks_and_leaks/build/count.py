#!/usr/bin/env python3
"""Scams, or hacks and leaks: sorts the losses in reports to the FBI, 2015 to 2025, and makes the tables.
  python3 build/count.py                    writes tables/*.tsv from sources/*.txt
  python3 build/count.py --check            makes the tables again, compares them, holds them against the FBI's other tables, and reads the numbers in README.md and ALT.txt
  python3 build/count.py --papers FOLDER    takes the pages out of the FBI's own PDF files again (needs pdftotext) and compares them with sources/*.txt
Reads only this folder, and FOLDER when it is named."""
import os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
YEARS = range(2015, 2026)
# printed page of the PDF file, counted from 1: the table of losses by kind in each year's own report
PAGE = {2015: 18, 2016: 20, 2017: 21, 2018: 20, 2019: 20, 2020: 20, 2021: 23, 2022: 22, 2023: 21, 2024: 10, 2025: 8}
COMPARE = {2018: ('2020', 22, 3), 2019: ('2020', 22, 2), 2020: ('2020', 22, 1), 2021: ('2021', 25, 1), 2022: ('2022', 24, 1), 2023: ('2023', 23, 1), 2024: ('2024', 19, 1), 2025: ('2025', 26, 1)}
AGES = {'under_60': ('2025', 33), 'over_60': ('2025', 46), 'totals': ('2025', 6)}

# HOW THE KINDS ARE SORTED. key: (group, the names that the FBI printed over the years)
KINDS = {
 'investment fraud': ('scams', r'Investment'),
 'business email compromise': ('scams', r'Business Email|BEC/EAC|BEC'),
 'fake tech support': ('scams', r'Tech/Customer|Tech Support'),
 'romance and family': ('scams', r'Confidence Fraud/Romance|Confidence/Romance|Confidence/'),
 'fake officials': ('scams', r'Government Impersonation|Government'),
 'goods or money never sent': ('scams', r'Non-[Pp]ayment/Non-Delivery|Non-Payment/'),
 'fake jobs': ('scams', r'Employment'),
 'real estate': ('scams', r'Real Estate/Rental|Real Estate'),
 'lottery and inheritance': ('scams', r'Lottery/Sweepstakes/Inheritance|Lottery/Sweepstakes/?|Lottery/'),
 'advance fees': ('scams', r'Advanced Fee'),
 'extortion': ('scams', r'Extortion'),
 'overpayment': ('scams', r'419/Overpayment|Overpayment'),
 'fake charities': ('scams', r'Charity'),
 'auctions': ('scams', r'Auction'),
 'misrepresentation': ('scams', r'Misrepresentation'),
 're-shipping': ('scams', r'Re-[Ss]hipping'),
 'personal data breach': ('hacks and leaks', r'Personal Data Breach|Personal Data'),
 'data breach at a company': ('hacks and leaks', r'Corporate Data Breach|Data Breach'),
 'computer intrusion': ('hacks and leaks', r'Computer Intrusion'),
 'ransomware': ('hacks and leaks', r'Ransomware'),
 'malware': ('hacks and leaks', r'Malware/Scareware/|Malware/Scareware|Malware'),
 'virus': ('hacks and leaks', r'Virus'),
 'SIM swap': ('hacks and leaks', r'SIM Swap'),
 'botnet': ('hacks and leaks', r'Botnet'),
 'denial of service': ('hacks and leaks', r'Denial of Service/TD[oO][sS]|Denial of Service'),
 'hacktivist': ('hacks and leaks', r'Hacktivist'),
 'identity theft': ('unclear', r'Identity Theft'),
 'credit card and check fraud': ('unclear', r'Credit Card/Check Fraud|Credit Card Fraud|Credit Card/Check|Credit Card/'),
 'phishing': ('unclear', r'Phishing/Vishing/Smishing/Pharming|Phishing/Vishing/Smishing/Phar|Phishing/Vishing/Smishing/|Phishing/Spoofing|Phishing/|Phishing'),
 'spoofing': ('unclear', r'Spoofing'),
 'other': ('left out', r'Other'),
 'harassment and threats': ('left out', r'Harassment/Threats of Violence|Harassment/Threats Violence|Harassment/Threats of|Harassment/Threats|Harassment/Stalking|Harassment/'),
 'threats of violence': ('left out', r'Terrorism/Threats of Violence|Threats of Violence|Threats of'),
 'copyright and counterfeit': ('left out', r'IPR/Copyright and Counterfeit|IPR/Copyright/Counterfeit|IPR/Copyright +and|IPR/Copyright'),
 'civil matter': ('left out', r'Civil Matter'),
 'health care': ('left out', r'Health Care Related'),
 'gambling': ('left out', r'Gambling'),
 'crimes against children': ('left out', r'Crimes Against Children|Crimes Against'),
 'terrorism': ('left out', r'Terrorism'),
 'criminal forums': ('left out', r'Criminal Forums'),
 'no lead value': ('left out', r'No Lead Value'),
}
FBI_FRAUD_2025 = ['investment fraud', 'business email compromise', 'fake tech support', 'romance and family', 'fake officials', 'goods or money never sent', 'fake jobs', 'real estate', 'lottery and inheritance',
    'advance fees', 'extortion', 'overpayment', 'fake charities', 'identity theft', 'credit card and check fraud', 'copyright and counterfeit']   # the only set of kinds whose losses add up to the FBI's own total
FBI_THREATS_2025 = ['data breach at a company', 'ransomware', 'malware', 'SIM swap', 'botnet']                                             # named in the chart of the same report
num = lambda s: int(re.sub(r'[,. $]', '', s))
NAMES = [(k, re.compile(r'[* ]*(?:' + v[1] + r')(?![A-Za-z])')) for k, v in KINDS.items()]

def cut(text):
    """the table of losses without the FBI's tags (cryptocurrency, social media, AI), which count the same money twice"""
    i = re.search(r'(?i)(?:by|b y) (?:victim|complaint) loss|Complainants 60\+ Losses', text); t = text[i.end():] if i else text
    j = re.search(r'Descriptor', t); return t[:j.start()] if j else t

def two_columns(text):
    """a table with two kinds side by side: a name in the line of the number, or in the line above when the name is broken in two"""
    out, last = {}, {}
    for line in cut(text).split('\n'):
        for m in re.finditer(r'\*?\$ ?(\d[\d,.]*)', line):
            before = line[:m.start()]; before = before[before.rfind('$'):] if '$' in before else before
            before = re.sub(r'^\$ ?[\d,.]+', '', before); side = 'right' if '$' in line[:m.start()] or m.start() > 75 else 'left'
            name = next((k for k, r in NAMES if r.match(before.strip())), None) if before.strip() else None
            if name is None: name = last.get(side)
            assert name and name not in out, (line, name); out[name] = num(m[1])
        parts = [(m.start(), m.group()) for m in re.finditer(r'\S+(?: {1,2}\S+)*', line) if '$' not in m.group()]
        for pos, p in parts:
            k = next((k for k, r in NAMES if r.match(p)), None)
            if k and k not in out: last['right' if pos > 40 else 'left'] = k
    return out

def one_column(text, col):
    """the FBI's table of three years: one kind in a line"""
    out = {}
    for line in text.split('\n'):
        k = next((k for k, r in NAMES if r.match(line.strip())), None); v = re.findall(r'(?<=\s)\$?(\d[\d,.]{2,}|0)(?=\s|$)|(?<=\s)(N/A|\*)(?=\s|$)', line)
        if k and len(v) == 3 and (v[col - 1][0]): out[k] = num(v[col - 1][0])
    return out

def losses():
    return {y: two_columns(read(f'{S}/fbi_{y}_losses_by_kind.txt')) for y in YEARS}

def group(row, g): return sum(v for k, v in row.items() if KINDS[k][0] == g)

ALPHABET = {'advance fees': 'Advanced Fee', 'business email compromise': 'BEC', 'botnet': 'Botnet', 'fake charities': 'Charity', 'romance and family': 'Confidence/', 'credit card and check fraud': 'Credit Card/', 'data breach at a company': '(?m)^ *Data Breach',
    'fake jobs': 'Employment', 'extortion': 'Extortion', 'fake officials': 'Government', 'harassment and threats': 'Harassment/', 'identity theft': 'Identity Theft', 'investment fraud': 'Investment', 'copyright and counterfeit': 'IPR/Copyright',
    'lottery and inheritance': 'Lottery/', 'malware': 'Malware', 'goods or money never sent': 'Non-payment/', 'other': 'Other', 'overpayment': 'Overpayment', 'personal data breach': 'Personal Data', 'phishing': 'Phishing/',
    'ransomware': 'Ransomware', 'real estate': 'Real Estate', 'SIM swap': 'SIM Swap', 'fake tech support': 'Tech/', 'threats of violence': 'Threats of'}
AGE_ROWS = list(ALPHABET)                        # the FBI's own order, one row of five numbers for each
COLS = ['under 20', '20 to 29', '30 to 39', '40 to 49', '50 to 59']
def ages():
    """losses by kind for each age group, 2025. Three amounts wrap in the FBI's table; we join the final digits"""
    t = read(f'{S}/fbi_2025_losses_by_age_under_60.txt')
    for a, b in (('$15,137,36 ', '$15,137,364 '), ('$17,022,80 $163,145,27 ', '$17,022,804 $163,145,270 ')): assert a in t, a; t = t.replace(a, b)
    v = [num(x) for x in re.findall(r'\$([\d,]+)', t[t.index('Losses'):])]; assert len(v) == 5 * len(AGE_ROWS), len(v)
    for w in AGE_ROWS: assert re.search(ALPHABET[w], t), w
    out = {c: {k: v[5 * n + i] for n, k in enumerate(AGE_ROWS)} for i, c in enumerate(COLS)}
    out['60 and older'] = two_columns(read(f'{S}/fbi_2025_losses_by_age_60_and_older.txt')); return out

m_ = lambda n: f'{n / 1e6:.1f}'
def tables():
    L = losses(); t = {}
    t['1_scams_and_hacks_2015_2025.tsv'] = [['year', 'scams_dollars', 'hacks_and_leaks_dollars', 'scam_dollars_for_each_hack_dollar', 'how_it_was_done_unclear_dollars', 'left_out_dollars', 'all_kinds_added_dollars']] + [
        [y, c, h, f'{c / h:.2f}', group(L[y], 'unclear'), group(L[y], 'left out'), sum(L[y].values())] for y in YEARS for c, h in [(group(L[y], 'scams'), group(L[y], 'hacks and leaks'))]]
    rows = []
    for y in YEARS:
        r = L[y]; c, h, u, e = group(r, 'scams'), group(r, 'hacks and leaks'), group(r, 'unclear'), r['business email compromise']; p = r['personal data breach']
        rows.append([y, *(f'{a / b:.2f}' for a, b in ((c, h), (c, h - p), (c, h + u), (c - e, h), (c - e, h + e), (c - e, h + e + u))), c - e, h + e])
    t['2_other_ways_to_sort.tsv'] = [['year', 'as_on_the_card', 'personal_data_breach_left_out', 'unclear_kinds_counted_as_hacks', 'business_email_left_out', 'business_email_counted_as_hacks', 'business_email_and_unclear_kinds_counted_as_hacks', 'scams_without_business_email_dollars', 'hacks_with_business_email_dollars']] + rows
    t['3_every_kind_2015_2025.tsv'] = [['kind', 'sorted_as', *YEARS]] + [[k, KINDS[k][0], *(L[y].get(k, '') for y in YEARS)] for k in KINDS]
    A = ages(); t['4_by_age_2025.tsv'] = [['age', 'scams_dollars', 'hacks_and_leaks_dollars', 'scam_dollars_for_each_hack_dollar', 'all_kinds_dollars']] + [
        [a, group(r, 'scams'), group(r, 'hacks and leaks'), f"{group(r, 'scams') / group(r, 'hacks and leaks'):.2f}", sum(r.values())] for a, r in A.items()]
    r = L[2025]; f, h = sum(r[k] for k in FBI_FRAUD_2025), sum(r[k] for k in FBI_THREATS_2025)
    t['5_as_the_fbi_sorts_it_2025.tsv'] = [['group', 'kinds', 'dollars']] + [['cyber-enabled fraud', ', '.join(FBI_FRAUD_2025), f], ['cyber threats', ', '.join(FBI_THREATS_2025), h], ['fraud dollars for each threat dollar', '', f'{f / h:.1f}']]
    return {k: '\n'.join('\t'.join(map(str, q)) for q in v) + '\n' for k, v in t.items()}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    L = losses()
    for y in YEARS:
        every = sorted(num(x) for x in re.findall(r'\$ ?(\d[\d,.]*)', cut(read(f'{S}/fbi_{y}_losses_by_kind.txt')))); ok(f'{y}: every number of the page is sorted once', sorted(L[y].values()) == every)
    for y, (rep, _, col) in COMPARE.items():
        o = one_column(read(f'{S}/fbi_{rep}_three_years.txt'), col); d = {k: (L[y].get(k), v) for k, v in o.items() if abs(L[y].get(k, -9) - v) > 1}
        ok(f"{y}: the FBI's other table agrees within $1 ({len(o)} kinds)", len(o) >= 24 and not d, True if not d else d)
    r = L[2025]; con, hack = group(r, 'scams'), group(r, 'hacks and leaks')
    ok('2025: fraud, as the FBI adds it up', sum(r[k] for k in FBI_FRAUD_2025), 17697074980)
    ok('2025, scams and hacks and leaks, billion dollars', [round(con / 1e9, 1), round(hack / 1e9, 1)], [17.2, 1.8]); ok('2025, dollars for each dollar', round(con / hack, 1), 9.4)
    q = {y: group(L[y], 'scams') / group(L[y], 'hacks and leaks') for y in YEARS}; ok('lowest and highest year', [(y, round(q[y], 1)) for y in (min(q, key=q.get), max(q, key=q.get))], [(2016, 6.4), (2019, 17.9)])
    e = lambda y: (group(L[y], 'scams') - L[y]['business email compromise'], group(L[y], 'hacks and leaks') + L[y]['business email compromise'])
    ok('business email counted as hacks: years in which hacks and leaks lead', [y for y in YEARS if e(y)[1] > e(y)[0]], [2017, 2018, 2019, 2020]); ok('the same, 2025, billion', [round(v / 1e9, 1) for v in e(2025)], [14.2, 4.9])
    A = ages(); printed = {'under 20': 67.1, '20 to 29': 563.1, '30 to 39': 1700, '40 to 49': 2957, '50 to 59': 3700, '60 and older': 7748}
    for a, p in printed.items(): ok(f'age {a}: all kinds, million dollars, against the total that the FBI prints ({p})', abs(sum(A[a].values()) / 1e6 - p) < max(1, p * .05), True)
    ok('scam dollars for each hack dollar, 20 to 29 and 60 and older', [round(group(A[a], 'scams') / group(A[a], 'hacks and leaks'), 1) for a in ('20 to 29', '60 and older')], [4.6, 17.2])
    R, AL = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'); head = R.split('\n## ')[0]; b = lambda v: f'${v / 1e9:.1f} billion'
    M = lambda v: f'${v / 1e6:,.0f}'; words = {6: 'six', 9: 'nine'}; low = int(min(q.values()))
    first = '\n'.join(l for l in head.split('\n') if not l.startswith('|'))
    title = f"In 2025 we counted ${con // hack} in scams for each $1 in hacks and leaks"; ok('README, title', R.split('\n')[0], '# ' + title)
    say = [f'{words[con // hack]} dollars lost to scams for each dollar', f'{b(con)} for scams and {b(hack)} for hacks and leaks', f'${con:,} against ${hack:,}, or {con / hack:.1f} to 1', f'at least {words[low]} to one each year from 2015 through 2025']
    ok('README, first lines: the sentences', [w for w in say if w not in first], [])
    ok('README, first lines: every dollar number', sorted(re.findall(r'\$\d[\d,.]*(?<=\d)(?: billion)?', first)), sorted([f'${con // hack}', '$1', b(con), b(hack), b(con), b(hack), f'${con:,}', f'${hack:,}']))
    ok('README, lowest and highest year', f'The lowest year is {min(q, key=q.get)}, the highest {max(q, key=q.get)}.' in first)
    row = lambda *c: '| ' + ' | '.join(map(str, c)) + ' |'; lines = R.split('\n')
    for y in YEARS: ok(f'README, row {y}', row(y, M(group(L[y], 'scams')), M(group(L[y], 'hacks and leaks')), f'{q[y]:.1f}', M(group(L[y], 'unclear'))) in lines)
    for a, v in A.items(): ok(f'README, row {a}', row(a, M(group(v, 'scams')), M(group(v, 'hacks and leaks')), f"{group(v, 'scams') / group(v, 'hacks and leaks'):.1f}") in lines)
    ok('ALT', [w for w in (title, 'ends at ' + b(con), f"${group(L[2015], 'hacks and leaks') / 1e9:.1f} billion in 2015 and {b(hack)} in 2025", f'at least ${low} to $1') if w not in AL], [])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

FILES = {f'fbi_{y}_losses_by_kind.txt': (str(y), p) for y, p in PAGE.items()}; FILES.update({f'fbi_{r}_three_years.txt': (r, p) for r, p, _ in COMPARE.values()})
FILES.update({'fbi_2025_losses_by_age_under_60.txt': AGES['under_60'], 'fbi_2025_losses_by_age_60_and_older.txt': AGES['over_60'], 'fbi_2025_totals_by_age.txt': AGES['totals'], 'fbi_2025_countries.txt': ('2025', 24), 'fbi_2025_about_the_data.txt': ('2025', 62), 'fbi_2022_about_the_data.txt': ('2022', 32),
    'fbi_2025_definitions_1.txt': ('2025', 59), 'fbi_2025_definitions_2.txt': ('2025', 60), 'fbi_2025_ransomware.txt': ('2025', 14), 'fbi_2025_fraud_total.txt': ('2025', 9), 'fbi_2025_cyber_threats.txt': ('2025', 13)})
def page_text(folder, year, p): return subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), f'{folder}/ic3_{year}.pdf', '-'], capture_output=True, text=True, check=True).stdout

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    if '--papers' in sys.argv:
        d = sys.argv[sys.argv.index('--papers') + 1]; r = 0
        for n, (y, p) in FILES.items():
            t = page_text(d, y, p)
            if '--save' in sys.argv: open(f'{S}/{n}', 'w', encoding='utf-8').write(t)
            g = read(f'{S}/{n}').split() == t.split(); r |= not g; print('OK  ' if g else 'BAD ', n, f'page {p} of the {y} report')
        sys.exit(r)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
