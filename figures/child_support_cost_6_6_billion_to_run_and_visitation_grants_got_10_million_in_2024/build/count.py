#!/usr/bin/env python3
"""Child support, fiscal 2024: takes every number out of the passages in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def words():
    with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: return {r['key']: r['words'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def one(key, pattern):
    m = re.findall(pattern, words()[key]); assert len(m) == 1, (key, pattern, m); return float(m[0].replace(',', ''))
def numbers():
    n = {'run_total': one('cost', r'were \$([\d.]+) billion') * 1000, 'run_federal': one('cost', r'\$([\d.]+) billion was the federal') * 1000, 'run_states': one('cost', r'\$([\d.]+) billion was the state') * 1000,
         'kept_states': one('kept', r'states \(an estimated total of \$(\d+) million'), 'kept_federal': one('kept', r'government \(an estimated total of \$(\d+) million'), 'visits': one('grants', r'\$(\d+) million')}
    assert one('grants_sum', r'\$([\d,]+) for') == n['visits'] * 1e6
    n['kept_total'] = n['kept_states'] + n['kept_federal']; n['run_per_visit_dollar'] = n['run_total'] / n['visits']; n['federal_per_visit_dollar'] = n['run_federal'] / n['visits']; n['federal_percent'] = 100 * n['run_federal'] / n['run_total']
    return {k: round(v) for k, v in n.items()}
def tables():
    n = numbers(); m = lambda k: str(n[k])
    a = [('what', 'millions_of_dollars_fiscal_2024', 'how'), ('running the child support system', m('run_total'), 'printed'), ('of it federal money', m('run_federal'), 'printed'), ('of it state money', m('run_states'), 'printed'), ('access and visitation grants', m('visits'), 'printed'), ('child support kept by the federal government', m('kept_federal'), 'printed'), ('child support kept by the states', m('kept_states'), 'printed'), ('child support kept, together', m('kept_total'), 'sum')]
    b = [('ratio', 'dollars_per_dollar_of_visitation_grants'), ('running the system, all governments', m('run_per_visit_dollar')), ('running the system, federal share', m('federal_per_visit_dollar'))]
    return {'1_money_fiscal_2024.tsv': a, '2_ratios.tsv': b}
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def page_rows():
    n = numbers(); g = lambda v: f'${v / 1000:.1f} billion' if v >= 1000 else f'${v} million'
    return [f'| Running the child support system, all governments | {g(n["run_total"])} |', f'| of it federal money | {g(n["run_federal"])} |', f'| of it state money | {g(n["run_states"])} |', f'| Federal access and visitation grants | {g(n["visits"])} |', f'| Child support kept by the federal government | {g(n["kept_federal"])} |', f'| Child support kept by the states | {g(n["kept_states"])} |', f'| Child support kept, together (our sum) | {g(n["kept_total"])} |']
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for name, rows in tables().items():
        with open(f'{ROOT}/tables/{name}', encoding='utf-8') as f: ok('table ' + name, f.read() == text(rows))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if re.match(r'\| .*\$[\d.]+ (b|m)illion \|$', l)] == page_rows())
    n = numbers(); ok('federal and state shares make the whole', n['run_federal'] + n['run_states'] == n['run_total'])
    ok('the sums, the ratios and the federal share', (n['kept_total'], n['run_per_visit_dollar'], n['federal_per_visit_dollar'], n['federal_percent']) == (808, 660, 400, 61))
    w = words(); ok('the words quoted on the page stand in the passages', all(q in re.sub(r'\s+', ' ', page) and q in w[k] for k, q in (('minimal', 'minimal and incidental'), ('turner_debt', '$5,728.76'), ('prison_debt', '$15,000 to $30,000'), ('custodial', '78.2 percent'), ('cost', '$4.24'), ('congress_must', 'Congress must authorize'))))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for name, rows in tables().items():
        with open(f'{ROOT}/tables/{name}', 'w', encoding='utf-8') as f: f.write(text(rows))
