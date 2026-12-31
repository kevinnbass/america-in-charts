#!/usr/bin/env python3
"""Degrees by level and sex, school years ending 1970 to 2024, from the saved official files: python3 build/degrees.py FOLDER
1970 to 1980: Digest 2012, table 310. 1981 to 2022: Digest 2023, table 318.10 (its later rows are forecasts and aren't used).
2023 and 2024: the IPEDS Completions files, all majors together, first majors, 50 states and D.C."""
import csv, html, io, os, re, sys, zipfile
LEVELS = ["Associate's", "Bachelor's", "Master's", 'Doctorates']
AW = {3: 0, 5: 1, 7: 2, 17: 3, 18: 3, 19: 3}
OUT = {'AS', 'GU', 'MP', 'PR', 'VI', 'FM', 'MH', 'PW'}

def digest(p):
    """school year ending -> [(men, women) a level]; a row marked as a forecast is left out"""
    d = {}
    for tr in re.findall(r'<tr.*?</tr>', open(p, encoding='utf-8', errors='replace').read(), re.S | re.I):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.findall(r'<t[hd].*?</t[hd]>', tr, re.S | re.I)]
        m = re.fullmatch(r'(\d{4})-(\d\d|\d{4})', c[0]) if c else None
        if not m: continue
        v = [x for x in c[1:] if x]
        if len(v) != 16: continue
        n = [int(x.replace(',', '')) if ',' in x or x.isdigit() else None for x in v]
        q = [(n[i + 1], n[i + 2]) for i in (0, 4, 8, 12)]
        assert all(n[i] == n[i + 1] + n[i + 2] for i in (0, 4, 8, 12)), c
        d[int(m[1]) + 1] = q
    return d

def rows(z):
    Z = zipfile.ZipFile(z); n = Z.namelist(); f = next((x for x in n if '_rv' in x.lower()), n[0])
    for r in csv.DictReader(io.TextIOWrapper(Z.open(f), encoding='utf-8-sig', errors='replace')): yield {k.strip(): v for k, v in r.items()}

def ipeds(F, y):
    st = {r['UNITID']: r['STABBR'] for r in rows(f'{F}/HD{y}.zip')}; t = [[0, 0] for _ in LEVELS]
    for r in rows(f'{F}/C{y}_A.zip'):
        if r['MAJORNUM'] == '1' and r['CIPCODE'].strip("'") == '99' and int(r['AWLEVEL']) in AW and st.get(r['UNITID'], 'PR') not in OUT:
            k = t[AW[int(r['AWLEVEL'])]]; k[0] += int(r['CTOTALM'] or 0); k[1] += int(r['CTOTALW'] or 0)
    return [tuple(x) for x in t]

def table(F):
    a, b = digest(F + '/nces_d12_310.html'), digest(F + '/nces_d23_318.10.html'); out = []
    for y in range(1970, 2025):
        v, s = (ipeds(F, y), f'IPEDS file C{y}_A, our sum') if y > 2022 else (b[y], 'Digest 2023, table 318.10') if y > 1980 else (a[y], 'Digest 2012, table 310')
        for l, (m, w) in zip(LEVELS, v): out.append([y, l, m, w, f'{100 * m / (m + w):.2f}', s])
    return 'school_year_ending\tlevel\tmen\twomen\tmen_percent\tsource\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out)

if __name__ == '__main__':
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tables', '1_degrees_by_level_1970_2024.tsv'), 'w', encoding='utf-8').write(table(sys.argv[1]))
