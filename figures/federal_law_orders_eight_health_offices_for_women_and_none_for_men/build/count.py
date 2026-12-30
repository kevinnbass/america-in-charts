#!/usr/bin/env python3
"""Federal law orders eight health offices for women and none for men: makes the tables from the saved sources.
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            makes the tables again, compares them, looks for each number in README.md and ALT.txt
  python3 build/count.py --papers FOLDER    counts again from the raw files (the whole U.S. Code, the life tables, the bills); FOLDER as in sources.tsv"""
import csv, glob, html, os, re, sys, zipfile
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = ROOT + '/sources', ROOT + '/tables'
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
tsv = lambda n: list(csv.DictReader(open(f'{S}/{n}', encoding='utf-8'), delimiter='\t'))

def life():
    """year -> (men, women, source)"""
    d = {}
    for r in csv.DictReader(open(f'{S}/cdc_w9j2_ggv5_1900_2018.csv', encoding='utf-8')):
        if r['race'] == 'All Races' and r['sex'] in ('Male', 'Female') and r['average_life_expectancy']:
            d.setdefault(int(r['year']), {})[r['sex']] = float(r['average_life_expectancy'])
    out = {y: (v['Male'], v['Female'], 'CDC dataset w9j2-ggv5') for y, v in d.items()}
    for r in tsv('life_expectancy_2019_2025.tsv'): out[int(r['year'])] = round(float(r['men']), 1), round(float(r['women']), 1), r['source']
    return dict(sorted(out.items()))
gap = lambda v: round(v[1] - v[0], 1)

def offices():
    """each section of the U.S. Code that creates an office for women's or men's health: verb decides whether the law orders it"""
    out = []
    for r in tsv('us_code_offices.tsv'):
        out.append({**r, 'ordered': 'no' if ' may ' in f" {r['words']} " else 'yes'})
    return out

def tables():
    L, O, B = life(), offices(), tsv('bills_office_of_mens_health.tsv'); t = {}
    t['1_life_expectancy_1900_2025.tsv'] = [['year', 'men', 'women', 'gap_years', 'source']] + [[y, v[0], v[1], gap(v), v[2]] for y, v in L.items()]
    t['2_offices_in_the_us_code.tsv'] = [['for', 'ordered_by_law', 'year_of_the_law', 'date_of_the_law', 'agency', 'office', 'section', 'words', 'law']] + [
        [r['for'], r['ordered'], r['date'][:4], r['date'], r['agency'], r['office'], r['section'], r['words'], r['law']] for r in sorted(O, key=lambda r: (r['for'] != 'women', r['date'], r['section']))]
    t['3_bills_for_an_office_of_mens_health.tsv'] = [['introduced', 'bill', 'congress', 'sponsor', 'latest_step', 'address']] + [[r[k] for k in ('introduced', 'bill', 'congress', 'sponsor', 'latest_step', 'address')] for r in sorted(B, key=lambda r: r['introduced'])]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

bad = 0
def ok(what, a, b=True):
    global bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')

def check():
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    L, O, B = life(), offices(), tsv('bills_office_of_mens_health.tsv'); G = {y: gap(v) for y, v in L.items()}
    ok('every year 1900 to 2025', sorted(L) == list(range(1900, 2026)))
    ok('women lived longer in every year', all(g > 0 for g in G.values()))
    ok('gap 1900, 1920, 1979, 2010, 2021, 2024, 2025', [G[y] for y in (1900, 1920, 1979, 2010, 2021, 2024, 2025)], [2.0, 1.0, 7.8, 4.8, 5.8, 4.9, 5.0])
    ok('widest gap, years', [y for y in G if G[y] == max(G.values())], [1975, 1979])
    w = [r for r in O if r['for'] == 'women']; m = [r for r in O if r['for'] == 'men']
    ok("ordered for women", sum(r['ordered'] == 'yes' for r in w), 8); ok("ordered for men", sum(r['ordered'] == 'yes' for r in m), 0); ok('allowed for men', [r['section'] for r in m], ['25 U.S.C. 1621v(a)'])
    ok('running total 1992, 1993, 2010, 2021', [sum(int(r['date'][:4]) <= y for r in w) for y in (1992, 1993, 2010, 2021)], [1, 2, 7, 8])
    ok('bills since 2000', (len(B), len({r['bill'] + r['congress'] for r in B}), min(r['introduced'] for r in B), max(r['introduced'] for r in B)), (17, 17, '2000-06-14', '2026-07-23'))
    R, A = read(ROOT + '/README.md'), read(ROOT + '/ALT.txt')
    for r in w + m: ok('README has ' + r['section'], r['section'] in R)
    for y in (1900, 1979, 2010, 2024, 2025): ok(f'README row {y}', f'| {y} | {L[y][0]:.1f} | {L[y][1]:.1f} | {G[y]:.1f} |' in R)
    ok('ALT numbers', all(x in A for x in ('2.0', '7.8', '5.0', 'eight', '1992', '2010', '2021')))

def sheet(p):
    """title and the first-year row of a CDC life table, read from the raw workbook"""
    z = zipfile.ZipFile(p); ss = [re.sub('<[^>]+>', '', x) for x in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode(), re.S)]
    rows = [[ss[int(v)] if 't="s"' in a else v for a, v in re.findall(r'<c ([^>]*[^/>])>(?:<f>.*?</f>)?<v>(.*?)</v>', r)] for r in re.findall(r'<row .*?</row>', z.read('xl/worksheets/sheet1.xml').decode(), re.S)[:12]]; rows = [r for r in rows if r]
    return rows[0][0], float(next(r for r in rows if r and re.match(r'0\D+1', html.unescape(r[0])))[-1])

def papers(F):
    L = life(); pairs = {}
    for p in sorted(glob.glob(F + '/lifetables/nvsr_*_table0[23].xlsx')):
        t, e = sheet(p); y = int(re.search(r'\b(20\d\d)\b', t).group(1)); pairs.setdefault(y, {})['m' if ' males' in t else 'w'] = round(e, 1)
    for y, v in sorted(pairs.items()): ok(f'life table {y}, men and women', (v['m'], v['w']), L[y][:2])
    ok('American Indian and Alaska Native men, 2024', round(sheet(F + '/lifetables/nvsr_75-05_Table08.xlsx')[1], 1), 67.8); ok('women', round(sheet(F + '/lifetables/nvsr_75-05_Table09.xlsx')[1], 1), 74.6)
    q = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', read(F + '/que_2026_12_databrief581.html')))); ok('2025 as reported', '81.4 years in 2024 to 81.8 in 2025' in q and 'from 76.5 to 76.8' in q)
    q = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', read(F + '/fox5ny_2026_12.html')))); ok('2025 in a second report, years and months', '81 years, 10 months' in q and 'about 76 years, 10 months' in q)
    z = zipfile.ZipFile(glob.glob(F + '/xml_uscAll*.zip')[0]); n = 0; found = {}
    for m in z.namelist():
        t = z.read(m).decode('utf-8', 'replace') if m.endswith('.xml') else ''; n += len(re.findall(r'<section [^>]*identifier="/us/usc/', t))
        if 'en’s Health' not in t: continue
        for s in re.finditer(r'<section [^>]*identifier="/us/usc/t([^"/]+)/s([^"/]+)"[^>]*>(.*?)</section>', t, re.S):
            if 'en’s Health' not in s.group(3): continue
            b = re.sub(r'<notes.*?</notes>|<sourceCredit.*?</sourceCredit>', ' ', s.group(3), flags=re.S); b = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', b)))
            for k in re.finditer(r'(There is established|shall establish|may establish)(?:(?!There is established|shall establish|may establish)[^.]){0,260}?(Office (?:of|on)[^.”,(]{0,30}?\b(Women|Men)’s Health)', b):
                found.setdefault((s.group(1), s.group(2).replace('–', '-'), k.group(3)), k.group(1))
    print('     sections of the U.S. Code read:', n)
    mine = {(r['section'].split(' ')[0], re.sub(r'\(.*', '', r['section'].split(' ')[2]), r['for'].capitalize()): r['words'] for r in offices()}
    ok('the whole Code gives the same offices', sorted(found), sorted(mine)); ok('and the same verbs', all(found[k] in mine[k] for k in found))
    b = 0
    for p in glob.glob(F + '/bills/*.html'):
        b += bool(re.search(r"shall establish within the Department of Health and Human Services an (?:office to be known as the )?Office of Men's Health", re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', read(p)))))
    ok('bills whose text orders the office', b, 17)

if __name__ == '__main__':
    if '--check' in sys.argv: check()
    elif '--papers' in sys.argv: papers(sys.argv[sys.argv.index('--papers') + 1])
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print(n)
        sys.exit(0)
    print('CHECK OK' if not bad else f'{bad} BAD'); sys.exit(1 if bad else 0)
