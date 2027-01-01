#!/usr/bin/env python3
"""New York's ten Citi customers, the Zelle fraud claims of three banks, and the passages of the papers.
  python3 build/count.py                  writes tables/*.tsv, then tests
  python3 build/count.py --check          writes nothing; exit 1 when one number or table has changed
  python3 build/count.py --check DIR      looks up every passage, too, in DIR/<key>.txt: the text of the papers in sources.tsv, saved by you (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
TEN, ZELLE, SAID = tsv('ten_customers'), tsv('zelle_fraud_claims'), tsv('passages')
YEARS = [(int(r['year']), int(r['percent_of_claims_paid_back_in_full'])) for r in ZELLE]
def paid(r): return int(r['paid_back_dollars']) if r['paid_back_dollars'].isdigit() else None
def numbers():
    z = ZELLE[-1]; back, no = int(z['dollars_paid_back']), int(z['dollars_not_paid_back'])
    full = [r for r in TEN if paid(r) == int(r['wire_dollars'])]; part = [r for r in TEN if paid(r) and r not in full]
    return [('customers in the lawsuit', len(TEN)), ('refused the wire or asked for a block before Citi accepted it', sum(r['refused_the_wire_or_asked_for_a_block_before_citi_accepted_it'] == '1' for r in TEN)),
        ('letters that name safeguards', sum(r['reason_in_citis_letter'] == 'safeguards' for r in TEN)), ('letters that name information or authorization', sum(r['reason_in_citis_letter'] == 'information or authorization' for r in TEN)),
        ('got all the money back, without counting interest', len(full)), ('got a part back', len(part)), ('got nothing by January 30, 2024', sum(paid(r) == 0 for r in TEN)), ('later result not stated', sum(paid(r) is None for r in TEN)),
        ('wires of the ten, dollars', sum(int(r['wire_dollars']) for r in TEN)), ('paid back to the ten, dollars', sum(paid(r) or 0 for r in TEN)),
        ('Zelle fraud claims at three banks in 2023, dollars', back + no), ('of these paid back in full, dollars', back), ('of these not paid back in full, dollars', no), ('cents paid back of each dollar in 2023', f'{100 * back / (back + no):.1f}')]
def tables():
    o = {'1_ten_customers.tsv': [list(TEN[0])] + [list(r.values()) for r in TEN], '2_zelle_fraud_claims.tsv': [list(ZELLE[0])] + [list(r.values()) for r in ZELLE],
         '3_the_numbers.tsv': [('what', 'number')] + numbers(), '4_what_the_papers_say.tsv': [list(SAID[0])] + [list(r.values()) for r in SAID]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def flat(s): return re.sub(r'\s+', ' ', s.translate(str.maketrans('\u2018\u2019\u201c\u201d', '\'\'""'))).strip().lower()
def check(folder=None):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every number', [str(v) for _, v in numbers()], ['10', '4', '6', '4', '4', '1', '3', '2', '393187', '133487', '165842411', '63546270', '102296141', '38.3'])
    ok('wire by wire', [int(r['wire_dollars']) for r in TEN], [40000, 22000, 37700, 44440, 50000, 7750, 75000 + 27000, 35000, 15000, 9800 + 9700 + 9900 + 9897])
    ok('percent by year', YEARS, [(2019, 62), (2020, 56), (2021, 42), (2022, 50), (2023, 38)])
    ok('2021, dollars', (ZELLE[2]['dollars_paid_back'], ZELLE[2]['dollars_not_paid_back']), ('86928146', '102510647'))
    if folder:
        text = {k: flat(open(f'{folder}/{k}.txt', encoding='utf-8', errors='replace').read()) for k in {r['key'] for r in SAID}}
        for r in SAID: ok('passage ' + r['key'] + ', ' + r['place'], flat(r['exact_words']).rstrip('.') in text[r['key']])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check(next((x for x in a if x != '--check'), None)))
