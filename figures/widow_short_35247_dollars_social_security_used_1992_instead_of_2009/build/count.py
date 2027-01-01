#!/usr/bin/env python3
"""The numbers of this page, taken out of the passages in sources/passages.tsv (Python 3 alone).
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           takes them out again; compares tables, README and cards; exit 1 on one changed digit
  python3 build/count.py --check --papers DIR   also finds every passage on its page of the reports, saved in DIR under the
                                           file names of sources.tsv (needs pdftotext), and tests their checksums"""
import csv, hashlib, io, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = '8204b70e988cccbcf6f5014e643f0711f947016b35f4b4459c5633de65f6bf71'      # checksum of sources/passages.tsv as read in the reports
bad = []
def read(n):
    with open(os.path.join(ROOT, n), encoding='utf-8', newline='') as f: return f.read()
def tsv(n): return list(csv.DictReader(io.StringIO(read(n)), delimiter='\t'))
def flat(s):
    for a, b in (('\u201c', '"'), ('\u201d', '"'), ('\u2018', "'"), ('\u2019', "'")): s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)
def ok(what, good):
    print('OK ' if good else 'BAD', what)
    if not good: bad.append(what)
P = {r['key']: r for r in tsv('sources/passages.tsv')}
def num(key, pattern):
    """the one number that the pattern finds in the passage"""
    m = re.findall(pattern, P[key]['exact_words']); assert len(m) == 1, (key, pattern, m); return m[0]
def n(s): return int(re.sub(r'[^\d]', '', s))
ROWS = [  # case, what, passage, pattern
    ('The widow', 'Year the employee used', 'widow_year', r'incorrectly used (\d{4})'),
    ('The widow', 'Year that was right', 'widow_year', r'should have used (\d{4})'),
    ('The widow', 'First monthly benefit paid', 'widow_money', r'widow (\$[\d,]+) each month'),
    ('The widow', 'First monthly benefit due', 'widow_money', r'paid her (\$[\d,]+) a month'),
    ('The widow', 'Underpaid, December 2016 through January 2025', 'widow_money', r'beneficiary (\$[\d,]+) from'),
    ('The warning of 2016', 'Widows and widowers underpaid, estimate', 'warning', r'underpaid ([\d,]+) widow'),
    ('The warning of 2016', 'Underpaid, estimate', 'warning', r'approximately (\$\d+ million)'),
    ('The penalty', 'Age of the woman', 'penalty_woman', r'A (\d+)-year-old'),
    ('The penalty', 'Late penalty charged by mistake', 'penalty_woman', r'an (\d+)-percent'),
    ('The penalty', 'Monthly premium in her letter', 'penalty_woman', r'would be (\$[\d.]+) because'),
    ('The penalty', 'Penalties paid that were not due, about', 'penalty_woman', r'about (\$[\d,]+) in Part B'),
    ("The child", "Back pay missed, December 2019 through May 2020", 'child', r'beneficiary (\$[\d,]+) for'),
    ('The request nobody recorded', 'Debt set in June 2022, and taken', 'waiver', r'established a (\$[\d,]+) overpayment'),
    ('The closed file', 'Owed and not paid as of December 2025', 'ssi_case', r'recipient (\$[\d,]+) and'),
    ('The mistake that was undone', 'Benefits held back', 'reversal', r'withheld (\$[\d,]+) that'),
    ('The wrong person', 'Cases without evidence of a letter to the person who owed, of 126', 'wrong_eight', r'For (\d+) of the 126'),
]
SAMPLES = [  # sample, of, wrong or unpaid, passage(s)
    ('Widows and widowers without the special calculation, drawn from 54,843', 'widows_sample', r'(\d+) of 70', r'11 of (\d+)', 'Underpaid'),
    ('Medicare Part B late penalties, 2023 and 2024, drawn from 101,516', 'penalty_sample', r'remaining (\d+) beneficiaries', r'Of the (\d+) OASI', 'Wrong, both directions'),
    ('Back pay of child beneficiaries, drawn from 31,836', 'child_sample', r'to (\d+) beneficiaries \(31', r'Of the (\d+) beneficiaries', 'Wrong, both directions'),
    ('Social Security debts over $1,000, 2022 and 2023, drawn from 49,484', 'debt_sample', r'incorrectly processed (\d+)\.', r'Of the (\d+) overpayments', 'Handled wrongly or too late, both directions'),
    ('Open SSI sums of living people, September 2024, drawn from 1,135,190', 'ssi_living', r'pay (\d+) of the', r'of the (\d+) underpayments', 'Should have been paid'),
    ('Open SSI sums of people who had died, September 2024, drawn from 1,366,969', 'ssi_dead', r'pay (\d+) of the', r'of the (\d+) underpayments', 'Should have been paid to them or their survivors'),
]
def table(head, rows): return '\t'.join(head) + '\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows)
def where(k): return [P[k]['report'], P[k]['page']]
def tables():
    one = [[c, w, num(k, p)] + where(k) for c, w, k, p in ROWS]
    gap = n(num('widow_money', r'paid her (\$[\d,]+) a month')) - n(num('widow_money', r'widow (\$[\d,]+) each month'))
    one.insert(4, ['The widow', 'First monthly benefit too low by (due less paid)', f'${gap}'] + where('widow_money'))
    two = []
    for s, k, a, b, what in SAMPLES:
        x, y = n(num(k, a)), n(num(k, b)); two.append([s, y, x, y - x, f'{100 * x / y:.1f}%', what] + where(k))
    three = [['Medicare penalties in the sample', 'Against the people', num('penalty_sample', r'and (\$[\d,]+) that was assessed')] + where('penalty_sample'),
             ['Medicare penalties in the sample', 'In their favor', num('penalty_sample', r'(\$[\d,]+) that was not')] + where('penalty_sample'),
             ['Debts worked out wrongly in the sample', 'Against the people, about', num('debt_ways', r'by about (\$[\d,]+)')] + where('debt_ways'),
             ['Debts worked out wrongly in the sample', 'In their favor, over', num('debt_ways', r'by over (\$[\d,]+)')] + where('debt_ways')]
    return {'tables/1_the_cases.tsv': table(['case', 'what', 'number', 'report', 'page'], one),
            'tables/2_the_samples.tsv': table(['sample', 'drawn', 'wrong_or_unpaid', 'rest', 'share', 'meaning', 'report', 'page'], two),
            'tables/3_mistakes_in_both_directions.tsv': table(['which', 'direction', 'dollars', 'report', 'page'], three)}
T = tables()
if '--check' not in sys.argv:
    os.makedirs(os.path.join(ROOT, 'tables'), exist_ok=True)
    for k, v in T.items():
        with open(os.path.join(ROOT, k), 'w', encoding='utf-8', newline='') as f: f.write(v)
    print('written:', *T); sys.exit()
ok('the passages are the ones read in the reports', hashlib.sha256(read('sources/passages.tsv').encode()).hexdigest() == PIN)
for k, v in T.items(): ok(k, read(k) == v)
R = flat(read('README.md'))
for k, v in T.items():
    for r in v.splitlines()[1:]:
        c = r.split('\t'); want = [c[2]] if 'samples' not in k else [f'| {c[1]} | {c[2]} | {c[4]} |']
        for x in want: ok(f'README has {x}: {c[0]}, {c[1]}', re.search(r'(?<![\d,.$])' + re.escape(x) + r'(?![\d]|,\d)', R) is not None)
text = flat(' '.join(r['exact_words'] for r in P.values()))
for c in ('build/card.json', 'build/card_2.json'):
    d = json.loads(read(c))
    for p in d['passage']:
        for part in flat(p['text'].replace('==', '')).split('[...]'):
            if part.strip(): ok(f'{c}: "{part.strip()[:60]}"', part.strip() in text)
ok('card: the big number', json.loads(read('build/card.json'))['number']['big'] == num('widow_money', r'beneficiary (\$[\d,]+) from'))
if '--papers' in sys.argv:
    D = sys.argv[sys.argv.index('--papers') + 1]; pages = {}
    for s in tsv('sources.tsv'):
        f = os.path.join(D, s['file'])
        with open(f, 'rb') as h: ok('checksum ' + s['file'], hashlib.sha256(h.read()).hexdigest() == s['sha256'])
        t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace').split('\f')
        pages[s['file'][:-4]] = [(re.findall(r'\(0?\d+\)\s+([A-D]-\d+|\d+)\s*$', x.strip()), flat(x)) for x in t]
    for k, r in P.items():
        on = ' '.join(x for q, x in pages[r['report']] if q == [r['page']])
        ok(f'{r["report"]}, page {r["page"]}: {k}', all(w.strip() in on for w in flat(r['exact_words']).split('[...]')))
    ok('control: a made-up sentence is not found', not any('SSA paid the widow twice' in x for v in pages.values() for _, x in v))
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
