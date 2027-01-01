#!/usr/bin/env python3
"""Medicare's drug plans and an over-the-counter gel: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --check --pdf FILE also looks for the table and the passages in the official audit (needs pdftotext)"""
import csv, hashlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
I = lambda s: int(s.replace(',', ''))
DRUGS = [(r['brand_name_drug_generic_equivalent'], r['brand_name_rx_to_otc_switch_date'], I(r['part_d_pdes']), I(r['ineligible_payments_dollars']), I(r['associated_ndcs'])) for r in read('sources/audit_table_page_6.tsv')]
ROWS, TOTAL = DRUGS[:-1], DRUGS[-1]; GEL = ROWS[0]
WORDS = {r['id']: r['words'] for r in read('sources/passages.tsv')}
YEARS = {int(y): float(v) for v, y in re.findall(r'\$([\d.]+) million for (20\d\d)', WORDS['by_year'])}
share = lambda r: 100 * r[3] / TOTAL[3]
def tables():
    T = {'1_payments_by_drug_2021_2023.tsv': [['drug', 'brand_switched', 'filled_prescriptions', 'paid_dollars', 'share_of_dollars_percent', 'paid_per_filled_prescription_dollars', 'drug_codes']] + [[r[0], r[1], r[2], r[3], f'{share(r):.2f}', f'{r[3] / r[2]:.2f}', r[4]] for r in DRUGS],
         '2_five_drugs_by_year.tsv': [['year', 'paid_million_dollars_of_that_year']] + [[y, v] for y, v in YEARS.items()]}
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def page_rows():
    a = [f'| {r[0]} | {r[1]} | {r[2]:,} | ${r[3]:,} | {share(r):.2f}% | {r[4]} |' for r in DRUGS]
    return a + [f'| {y} | ${v:.2f} million |' for y, v in YEARS.items()]
def check(pdf=None):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the two tables on the page', [l for l in page.splitlines() if re.match(r'\| .*\d', l)] == page_rows())
    ok('five drugs add up to the total', [sum(r[i] for r in ROWS) for i in (2, 3, 4)], [TOTAL[i] for i in (2, 3, 4)])
    ok('three years add up to the total, million', round(sum(YEARS.values()), 2), round(TOTAL[3] / 1e6, 2))
    ok('the gel', GEL[1:], ('2/14/2020', 15870464, 562073487, 12))
    ok('the gel, percent of the dollars', round(share(GEL)), 96)
    ok('the gel, dollars a filled prescription', round(GEL[3] / GEL[2], 2), 35.42)
    ok('by year, million', YEARS, {2021: 184.0, 2022: 194.54, 2023: 209.14})
    ok('the gel and the eye drop are nearly all of it, percent', round(100 * (ROWS[0][3] + ROWS[1][3]) / TOTAL[3], 2), 99.98)
    ok('numbers in the words of the page', all(w in page for w in ('$562,073,487', '15,870,464', '96%', '$35.42', '$209.14 million')))
    if pdf:
        with open(pdf, 'rb') as f: ok('the official file', hashlib.sha256(f.read()).hexdigest() == read('sources.tsv')[0]['sha256_of_the_official_file'])
        flat = lambda s: re.sub(r'\s+', '', s.replace('\u2019', "'").replace('\ufb01', 'fi'))
        raw = subprocess.run(['pdftotext', '-raw', pdf, '-'], capture_output=True, check=True).stdout.decode()
        raw = re.sub(r'\f?Medicare Part D Payments for Over-the-Counter Drugs \(OAS-24-02-004\)\s*\d+', ' ', raw); text = flat(raw)
        for r in read('sources/passages.tsv'):
            if r['file'].startswith('OAS') and 'scanned' not in r['printed_page']:
                w = flat(r['words']); ok('words on paper: ' + r['id'], w in text or all(h in text for h in (w[:45], w[-45:])) and r['id'] == 'eight_generics')
        for r in DRUGS: ok('row on paper: ' + r[0], f'{r[2]:,}' in text and f'{r[3]:,}' in text)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(sys.argv[sys.argv.index('--pdf') + 1] if '--pdf' in sys.argv else None))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
