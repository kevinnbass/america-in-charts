#!/usr/bin/env python3
"""Medicare's ready-made braces: makes the tables from the audit's own sentences and figure in sources/ and checks every number of the page and the cards.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          counts again, compares with the tables and the printed numbers; exit 1 on any difference
  python3 build/count.py --check FILE.pdf   also looks up each passage in the audit that you saved yourself (needs pdftotext)
Needs Python 3 and nothing else."""
import csv, os, re, subprocess, sys, unicodedata
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = tsv('passages'); SAID = {r['key']: r['exact_words'] for r in ROWS}; PAGE = {r['key']: r['page'] for r in ROWS}
YEARS = {int(r['year']): (int(r['ready_made_million_dollars']), int(r['custom_fitted_and_custom_made_million_dollars'])) for r in tsv('figure_3_read_off')}
WHAT = [  # table, key of the passage, what it is, pattern of the number in the passage
 (1, 'finding', 'Medicare payments for ready-made braces with no claim from the one who ordered, 2018 to 2020', r'paid (more than \$1 billion)'),
 (1, 'finding', 'Window: on the day of the brace or in the months before', r'within (\d+ months)'),
 (1, 'finding', 'Patients with such an order', r'for (more than [\d,]+) enrollees'),
 (1, 'finding', 'Ordering professionals with at least one such patient', r'(almost [\d,]+) \('),
 (1, 'finding', 'All who ordered ready-made braces', r'(approximately [\d,]+) providers'),
 (1, 'all_ready_made', 'All Medicare payments for ready-made braces, 2018 to 2020', r'paid (nearly \$[\d.]+ billion)'),
 (1, 'all_ready_made', 'Patients\' share (coinsurance) for all ready-made braces, 2018 to 2020', r'for (\$[\d.]+ million)'),
 (1, 'all_braces', 'All Medicare payments for braces of every type, 2018 to 2020', r'(approximately \$[\d.]+ billion)'),
 (1, 'new_sellers', 'Paid to new sellers for ready-made braces, 2018 to 2020', r'(almost \$[\d.]+ million)'),
 (1, 'new_sellers', 'Of that, with no claim from the one who ordered', r'addition, (approximately \$[\d.]+ million)'),
 (3, 'example', 'Time in which the braces were ordered', r'for (just over 1 year)'),
 (3, 'example', 'Braces, replacements included', r'(approximately [\d,]+) OTS'),
 (3, 'example', 'Patients', r'for (approximately [\d,]+) enrollees'),
 (3, 'example', 'Where the patients lived', r'in (\d+ States and \d+ Territory)'),
 (3, 'example', 'Average braces a day', r'average of (\d+) braces'),
 (3, 'example', 'Average patients a day', r'average of (\d+) enrollees'),
 (3, 'example', 'Sellers paid', r'paid (\d+) suppliers'),
 (3, 'example', 'Medicare payments to them', r'(nearly \$\d+ million)'),
 (3, 'example', 'Patients\' share (coinsurance)', r'for (\$[\d.]+ million) in'),
 (3, 'example', 'Of the sellers, part of the scheme named in Operation Brace Yourself', r'suppliers, (\d+) were'),
 (3, 'example', 'Medicare payments to those', r'accounted for (\$[\d.]+ million)')]
def got(key, pat):
    m = re.search(pat, SAID[key]); return m.group(1) if m else 'MISSING'
def tables():
    T = {n: [['what', 'as_printed_in_the_audit', 'page']] + [[w, got(k, p), PAGE[k]] for t, k, w, p in WHAT if t == i] for i, n in ((1, '1_the_finding.tsv'), (3, '3_the_radiologist_example.tsv'))}
    T['2_payments_every_year.tsv'] = [['year', 'ready_made_million_dollars', 'custom_fitted_and_custom_made_million_dollars', 'all_million_dollars']] + [[y, a, b, a + b] for y, (a, b) in sorted(YEARS.items())]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check(pdf):
    bad = []
    def ok(what, have, want=True): print('OK ' if have == want else 'BAD', what, have, '' if have == want else f'wanted {want}'); have == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('numbers in the sentences', [got(k, p) for _, k, _, p in WHAT], ['more than $1 billion', '12 months', 'more than 750,000', 'almost 52,000', 'approximately 279,000', 'nearly $1.9 billion', '$484.6 million', 'approximately $2.8 billion', 'almost $431 million', 'approximately $395 million', 'just over 1 year', 'approximately 20,500', 'approximately 8,600', '44 States and 1 Territory', '51', '21', '162', 'nearly $13 million', '$3.3 million', '15', '$1.7 million'])
    ok('every year from 2014 to 2020, ready-made', [YEARS[y][0] for y in range(2014, 2021)], [200, 310, 380, 508, 809, 641, 438]); ok('the same, custom', [YEARS[y][1] for y in range(2014, 2021)], [325, 279, 275, 283, 350, 328, 204])
    a, b = (sum(YEARS[y][i] for y in (2018, 2019, 2020)) for i in (0, 1)); ok('2018 to 2020, million dollars: ready-made, all', [a, a + b], [1888, 2770]); ok('they round to the sums in the sentences, billion dollars', [f'{a / 1000:.1f}', f'{(a + b) / 1000:.1f}'], ['1.9', '2.8'])
    ok('all seven years, ready-made and all, billion dollars', [f'{sum(v[0] for v in YEARS.values()) / 1000:.1f}', f'{sum(sum(v) for v in YEARS.values()) / 1000:.1f}'], ['3.3', '5.3'])
    ok('$1 billion alone is more than half of ready-made and more than a third of all', [1000 / a > 1 / 2, 1000 / (a + b) > 1 / 3], [True, True]); ok('times as much, 2014 to 2018', f'{YEARS[2018][0] / YEARS[2014][0]:.1f}', '4.0'); ok('the year with the most', max((v[0], y) for y, v in YEARS.items()), (809, 2018))
    ok('percent: ordering professionals, new sellers', [round(100 * 52 / 279), round(100 * 395 / 431)], [19, 92])
    ok('the letter', all(w in SAID[k] for k, w in (('letter_answer', 'would expect that there would be a medical record'), ('letter_answer', 'the treating physician be the one who orders'), ('letter_approval', 'beginning in 2022'), ('letter_approval', 'five orthoses'))))
    if pdf:
        squeeze = lambda s: re.sub(r'\s+', '', unicodedata.normalize('NFKC', s).replace('\u2019', "'")); sheet = subprocess.run(['pdftotext', '-raw', pdf, '-'], capture_output=True, text=True, check=True).stdout.split('\f')
        for r in ROWS:
            if not r['key'].startswith('letter'): ok(f'page {r["page"]}: {r["key"]}', squeeze(r['exact_words']) in re.sub(r'(?<=\.)(30|35|24)(?=[A-Z])', '', squeeze(sheet[int(r['page']) + 6])))
        print('The letter (pages 24 to 29) is a scan: read those four passages by eye.')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(next((x for x in sys.argv[1:] if x.endswith('.pdf')), None)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
