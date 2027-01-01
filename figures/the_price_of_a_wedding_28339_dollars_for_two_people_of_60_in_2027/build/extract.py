#!/usr/bin/env python3
"""Takes the second-cheapest silver plan of every county out of the official price file, for ONE person (Python 3 alone, under a minute).
  python3 build/extract.py individual_market_medical.zip > sources/second_cheapest_silver_plan_2027.tsv
The file: https://data.healthcare.gov/datafile/py2027/individual_market_medical.zip
"Cheapest" goes by the part of the premium for essential health benefits, as the tax rules say. Alaska and Hawaii stay out: they have their own poverty lines."""
import collections, html, io, re, sys, zipfile
from decimal import Decimal as D
CELL = re.compile(rb'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', re.S); VALUE = re.compile(rb'<v>([^<]*)</v>')
AGES = (30, 40, 50, 60); COLS = ['State Code', 'FIPS County Code', 'County Name', 'Metal Level', 'Plan ID (Standard Component)', 'EHB Percent of Total Premium', 'Premium Couple 60'] + [f'Premium Adult Individual Age {a}' for a in AGES]
def rows(path):
    with zipfile.ZipFile(path) as z:
        x = zipfile.ZipFile(io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith('.xlsx'))))) if 'xl/workbook.xml' not in z.namelist() else zipfile.ZipFile(path)
    words = [html.unescape(''.join(re.findall(r'<t[^>]*>([^<]*)</t>', s))) for s in re.findall(r'<si>(.*?)</si>', x.read('xl/sharedStrings.xml').decode('utf-8'), re.S)]
    silver = str(words.index('Silver')).encode(); sheet = x.read('xl/worksheets/sheet1.xml'); at = sheet.find(b'<sheetData>')
    def row(b): return {c.decode(): (words[int(m[1])] if b't="s"' in a else m[1].decode()) for c, a, v in CELL.findall(b) for m in [VALUE.search(v or b'')] if m}
    place = None
    for n, m in enumerate(re.finditer(rb'<row .*?</row>', sheet[at:], re.S)):
        if n == 1: head = {v.strip(): c for c, v in row(m[0]).items()}; place = {k: head[k] for k in COLS}
        if n > 1 and b'<v>' + silver + b'</v>' in m[0]: d = row(m[0]); yield {k: d.get(c, '') for k, c in place.items()}
def money(s): return D(s.replace('$', '').replace(',', '').strip())
def pick(rs):
    by = collections.defaultdict(dict)
    for r in rs:
        if r['Metal Level'] != 'Silver' or r['State Code'] in ('AK', 'HI'): continue
        part = D((r['EHB Percent of Total Premium'].strip() or '100%').rstrip('%')); part = part if part > D('1.5') else part * 100
        p = [money(r[f'Premium Adult Individual Age {a}']) for a in AGES]; assert money(r['Premium Couple 60']) == 2 * p[-1]
        by[r['State Code'], r['FIPS County Code'], r['County Name']][r['Plan ID (Standard Component)']] = (p, part)
    yield ['state', 'fips', 'county', 'second_plan', 'essential_percent'] + [f'monthly_age_{a}' for a in AGES]
    for k in sorted(by):
        plan, (p, part) = sorted(by[k].items(), key=lambda q: (q[1][0][-1] * q[1][1], q[0]))[:2][-1]
        yield [*k, plan, f'{part:.2f}'] + [f'{v:.2f}' for v in p]
if __name__ == '__main__':
    for r in pick(rows(sys.argv[1])): print('\t'.join(r))
