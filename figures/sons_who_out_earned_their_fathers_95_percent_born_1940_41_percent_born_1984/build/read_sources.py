#!/usr/bin/env python3
"""Writes the tables in sources/ again from the official workbooks. Only Python's standard library.
  python3 build/read_sources.py FOLDER     FOLDER holds table1_, table3_, table4_ and table5_...xlsx from Opportunity Insights"""
import glob, os, re, sys, zipfile
import xml.etree.ElementTree as E
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def rows(f):
    z = zipfile.ZipFile(f); S = [''.join(t.text or '' for t in s.iter(N + 't')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []; out = []
    for r in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(N + 'row'):
        d = {}
        for c in r.iter(N + 'c'):
            k = 0
            for ch in re.match('[A-Z]+', c.get('r')).group(): k = k * 26 + ord(ch) - 64
            v = c.find(N + 'v'); i = c.find(N + 'is')
            if i is not None: d[k - 1] = ''.join(t.text or '' for t in i.iter(N + 't'))
            elif v is not None: d[k - 1] = S[int(v.text)] if c.get('t') == 's' else v.text if c.get('t') == 'str' else float(v.text)
        out.append([d.get(i) for i in range(max(d) + 1)] if d else [])
    return out
def put(n, h, R):
    with open(f'{ROOT}/sources/{n}', 'w', encoding='utf-8') as f: f.write('\n'.join('\t'.join(map(str, r)) for r in [h] + R) + '\n')
p = lambda v: '' if v is None else f'{100 * v:.2f}'
if __name__ == '__main__':
    F = sys.argv[1]; g = lambda k: rows(glob.glob(f'{F}/{k}_*.xlsx')[0])
    t = g('table3'); h = t[0]; C = [('sons_own_income_vs_father', 'cohort_means_fs_ind'), ('daughters_own_income_vs_father', 'cohort_means_fd_ind'), ('sons_family_income_vs_parents', 'cohort_means_fs_fam'), ('daughters_family_income_vs_parents', 'cohort_means_fd_fam'), ('fathers_with_zero_income', 'par_fs_ind_frac0')]
    put('table3_by_year_of_birth.tsv', ['born'] + [a for a, b in C], [[int(r[0])] + [p(r[h.index(b)]) for a, b in C] for r in t[1:]])
    put('table3_sons_by_fathers_income.tsv', ['born'] + [f'p{i}' for i in range(1, 101)], [[int(r[0])] + [p(r[h.index(f'abs_mob_pos_par_fs_ind_p{i}')]) for i in range(1, 101)] for r in t[1:]])
    t = g('table1'); i = t[0].index('cohort_mean'); put('table1_children_vs_parents.tsv', ['born', 'children_family_income_vs_parents'], [[int(r[0]), p(r[i])] for r in t[1:]])
    t = g('table4'); h = t[0]; C = [('divided_by_root_of_family_size', 'famsize_sqrt_absmob'), ('divided_by_family_size', 'famsize_n_absmob'), ('pce_price_index', 'defl_pcepi_absmob'), ('inflation_2_points_lower_every_year', 'defl_cpi2_absmob'), ('after_taxes_and_transfers', 'taxtransf_absmob'), ('at_age_40', 'age40_absmob')]
    put('table4_other_ways_children_vs_parents.tsv', ['born'] + [a for a, b in C], [[int(r[0])] + [p(r[h.index(b)] if h.index(b) < len(r) else None) for a, b in C] for r in t[1:]])
    t = g('table5'); D = {'abs_mob_1940obs': 'born 1940, as it was', 'abs_mob_1980obs': 'born 1980, as it was', 'abs_mob_1980hh': 'born 1980, faster growth, shared as today', 'abs_mob_1980ll': 'born 1980, growth shared as for those born in 1940'}
    put('table5_what_if.tsv', ['case', 'name_in_the_table', 'percent'], [[D[r[1]], r[1], p(r[-1])] for r in t[1:] if r[1] in D])
