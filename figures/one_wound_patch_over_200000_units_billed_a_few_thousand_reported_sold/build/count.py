#!/usr/bin/env python3
"""One wound product, units billed against units reported sold: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py                      writes tables/*.tsv
  python3 build/count.py --check              counts again, compares; exit 1 on any difference
  python3 build/count.py --check oig=FILE medpac=FILE correction=FILE rule=FILE
                                              also looks up each passage in the official PDFs that you saved (needs pdftotext)"""
import csv, hashlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PASS = {r['key']: r for r in tsv('sources/passages.tsv')}; NUM = {r['key']: float(r['value']) for r in tsv('sources/printed_numbers.tsv')}
def words(k): return PASS[k]['passage']
def take(k, rx): return re.search(rx, words(k)).groups()
def product():
    a, b = take('product_d_sales', r'(second-quarter 2023) through (second-quarter 2024)'); return {
        'months': f'{a} through {b}', 'sold': take('product_d_sales', r'total sales of (just a few thousand) units')[0], 'billed': take('product_d_billed', r'billed for (over [\d,]+) units')[0],
        'rate': take('product_d_rate', r'(roughly \$[\d,]+ to \$[\d,]+ per square cm)')[0]}
def spending():
    a, z = map(float, take('spending_2021_2025', r'\$([\d.]+) billion to \$([\d.]+) billion')); b, c = map(float, take('spending_2023_2024', r'\$([\d.]+) billion .*\$([\d.]+) billion'))
    return [(2021, a, 'printed, p. 157'), (2022, round(NUM['total_part_b_2022'] - NUM['total_minus_skin_substitutes_2022'], 1), 'our subtraction, 46.9 - 45.3, p. 149'), (2023, b, 'printed, p. 156'), (2024, c, 'printed, p. 156'), (2025, z, 'printed, p. 157, preliminary')]
def tables():
    p = product(); t = {
        '1_one_product_billed_and_reported_sold.tsv': [['what', 'as_printed', 'page']] + [['units that the maker reported as sold', p['sold'], PASS['product_d_sales']['page']], ['units that providers billed', p['billed'], PASS['product_d_billed']['page']], ['quarters', p['months'], PASS['product_d_sales']['page']], ['Medicare payment rate', p['rate'], PASS['product_d_rate']['page']]],
        '2_spending_on_skin_substitutes_2021_2025.tsv': [['year', 'billion_dollars', 'from']] + [[y, f'{v:.1f}', s] for y, v, s in spending()],
        '3_patients_2024_2025.tsv': [['year', 'patients', 'average_spending_per_patient_dollars']] + [[y, f"{NUM[f'patients_{y}']:.0f}", f"{NUM[f'per_patient_{y}']:.0f}"] for y in (2024, 2025)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def flat(s): return re.sub(r'[\s\u00ad-]+', '', s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2013', ''))
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    p = product(); ok('the product', [p['sold'], p['billed'], p['rate']], ['just a few thousand', 'over 200,000', 'roughly $1,300 to $1,600 per square cm'])
    ok('every year, billion dollars', [(y, f'{v:.1f}') for y, v, s in spending()], [(2021, '1.0'), (2022, '1.6'), (2023, '4.4'), (2024, '10.1'), (2025, '18.4')])
    ok('more in every year', all(b[1] > a[1] for a, b in zip(spending(), spending()[1:])))
    ok('2024 to 2025 in percent', f'{100 * (spending()[4][1] / spending()[3][1] - 1):.0f}', '82'); ok('patients 2024 to 2025 in percent', f"{100 * (NUM['patients_2025'] / NUM['patients_2024'] - 1):.0f}", '1')
    ok('spending over patients fits the printed average, 2024 and 2025', [round(spending()[i][1] * 1e5 / NUM[f'patients_{y}']) for i, y in ((3, 2024), (4, 2025))], [15, 27])
    ok('the flat rate of 2026', '$127.14/cm2' in words('rate_2026'))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for w in ['**over 200,000**', '**just a few thousand**', 'roughly $1,300 to $1,600 per square cm', '$127.14'] + [f'| {y} | ${v:.1f} billion |' for y, v, s in spending()]: ok('on the page: ' + w, w in page)
    sums = {r['source']: r['sha256_of_the_official_file'] for r in tsv('sources.tsv')}
    for k, f in files.items():
        with open(f, 'rb') as h: ok(k + ' is the same file', hashlib.sha256(h.read()).hexdigest() == sums[k])
        raw = flat(''.join(subprocess.run(['pdftotext', f, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace').split('\f')))
        for q in PASS.values():
            if q['source'] == k: ok(f"{k}, p. {q['page']}: {q['key']}", flat(q['passage']) in raw)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
