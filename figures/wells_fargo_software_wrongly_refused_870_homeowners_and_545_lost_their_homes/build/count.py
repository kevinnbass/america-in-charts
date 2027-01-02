#!/usr/bin/env python3
"""Wells Fargo's wrong refusals: makes the tables from sources/passages.tsv and checks every number of the page and the cards.
  python3 build/count.py                     writes tables/*.tsv
  python3 build/count.py --check             counts again, compares; exit 1 on one changed digit
  python3 build/count.py --check pdfs=FOLDER also looks up each passage in the orders you saved there as o2019.pdf, o2020.pdf ... (needs pdftotext)"""
import csv, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SAID = {r['key']: r for r in rows('sources/passages.tsv')}
def num(key, pattern): return int(re.search(pattern, SAID[key]['passage'])[1].replace(',', ''))
REFUSED, LOST = num('all_2019', r'total, (\d+) customers'), num('all_2019', r'(\d+) of which lost')
LISTED, LATER, SETTLED = num('fund_510', r'for (\d+) class'), num('found_741', r'identified (\d+) additional'), num('resolved_505', r'claims of (\d+) class')
SECOND = num('second_fund', r'\$([\d,]+) for')
COLS = {'1': 30, '2': 39}
def tables():
    n = [['what', 'number', 'paper', 'page'],
         ['customers incorrectly denied a loan modification', REFUSED, 'June 3, 2019', '3'], ['of them lost their homes in foreclosure', LOST, 'June 3, 2019', '3'],
         ['the others', REFUSED - LOST, 'subtraction', ''], ['homeowners denied, approximately', num('all_2020', r'approximately (\d+)'), 'October 12, 2020', '2'],
         ['of them lost their homes, over', num('all_2020', r'Over (\d+) of'), 'October 12, 2020', '2'], ['class members in the first settlement', LISTED, 'October 12, 2020', '10'],
         ['class members whose claims it resolved', SETTLED, 'January 9, 2022', '6'], ['more borrowers in the same class, identified by the bank afterwards', LATER, 'January 9, 2022', '6'],
         ['both lists together', LISTED + LATER, 'addition', ''], ['both settlements together', SETTLED + LATER, 'addition', '']]
    m = [['what', 'dollars', 'paper', 'page'], ['paid by the bank before the settlement, to the first class', 15000000, 'October 12, 2020', '3'], ['first settlement, gross', 18500000, 'October 12, 2020', '3'],
         ["damage to the first class by the plaintiffs' own expert", 65000000, 'October 12, 2020', '9'], ['least for each member of the first class', 24000, 'October 12, 2020', '10'], ['second settlement, for the 741, gross', SECOND, 'January 9, 2022', '7']]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {'1_people.tsv': n, '2_money.tsv': m}.items()}
def check(pdfs=None):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('870 refused, 545 lost homes, 325 others', (REFUSED, LOST, REFUSED - LOST), (870, 545, 325)); ok('510 listed, 505 settled, 741 later', (LISTED, SETTLED, LATER), (510, 505, 741))
    ok('sums', (LISTED + LATER, SETTLED + LATER), (1251, 1246)); ok('approximately 870 and over 500 in 2020', (num('all_2020', r'approximately (\d+)'), num('all_2020', r'Over (\d+) of')), (870, 500))
    for k, w in {'paid_first': 'fifteen million dollars', 'fund_510': '$18.5 million', 'expert': '$65 million', 'least': '$24,000', 'second_fund': '$21,864,673', 'letter_2018': '$15,000', 'found_2015': 'October 2015', 'silent_to_2018': 'until 2018', 'ohio_3000': '3,000'}.items(): ok(k, w in SAID[k]['passage'])
    if pdfs:
        flat = lambda s: re.sub(r'[\W_]+', '', s).lower()
        for k, r in SAID.items():
            a, b = (r['page'].split('-') * 2)[:2]
            t = subprocess.run(['pdftotext', '-layout', '-f', a, '-l', b, f"{pdfs}/{r['paper']}.pdf", '-'], capture_output=True, text=True, check=True).stdout
            keep = [re.sub(r'^\s*\d{1,2}(?=\s|$)', '', re.sub(r'(For the Northern District of California|United States District Court|Northern District of California|Case \S+\s+Document.*)', '', l)) for l in t.split('\n')]
            keep = [l for l in keep if not re.fullmatch(r'\s*\d*\s*', l)]
            ok(f"in the paper, {r['paper']} p. {r['page']}: {k}", flat(r['passage']) in flat(' '.join(keep)))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(next((a[5:] for a in sys.argv if a.startswith('pdfs=')), None)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
