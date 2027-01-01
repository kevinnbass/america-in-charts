#!/usr/bin/env python3
"""Makes sources/*.tsv from the three official files (addresses: sources.tsv). Python 3 alone.
  python3 build/read_sources.py hst_vote01.xlsx vote01_2024.xlsx vote01a_2024.xlsx"""
import os, re, sys, zipfile
import xml.etree.ElementTree as E
S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sources'); N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def rows(f):
    z = zipfile.ZipFile(f); ss = [''.join(t.text or '' for t in s.iter(N + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(N + 'row'):
        d = {}
        for c in r:
            v = c.find(N + 'v')
            if v is not None: d[re.sub(r'\d', '', c.get('r'))] = ss[int(v.text)].strip() if c.get('t') == 's' else v.text
        yield d
def num(x): return f'{float(x):.1f}'.removesuffix('.0') if '.' in x else x
def write(n, head, rr):
    with open(f'{S}/{n}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(r) for r in [head] + rr) + '\n')
if __name__ == '__main__':
    out, sec = [], ''
    for d in rows(sys.argv[1]):
        a = d.get('A', '')
        if ', Percent ' in a: sec = a
        elif re.fullmatch(r'\d{4}', a): age, what = sec.split(', Percent '); out.append([a, age.lower(), what.lower()] + [f'{float(d[c]):.1f}' for c in 'COP'] + [d['B']])
    write('table_A-1_by_sex_and_age.tsv', ['year', 'age', 'percent_who', 'both', 'men', 'women', 'people_of_that_age_thousands'], out)
    sex = {'MALE': 'men', 'FEMALE': 'women'}; cols = {'C': 'people', 'D': 'citizens', 'E': 'registered', 'K': 'voted', 'M': 'did_not_vote', 'O': 'no_answer', 'L': 'voted_percent_of_citizens', 'R': 'voted_percent_of_people'}
    for f, n in ((sys.argv[2], 'table_1_november_2024_thousands.tsv'), (sys.argv[3], 'table_1a_margins_90_percent_november_2024.tsv')):
        write(n, ['sex', 'age'] + list(cols.values()), [[sex[d['A']], d['B']] + [num(d[c]) for c in cols] for d in rows(f) if d.get('A') in sex])
