#!/usr/bin/env python3
"""Writes the tables of this page from sources/passages.tsv and sources/complaints.tsv.
  python3 build/count.py                          writes tables/
  python3 build/count.py --check                  counts again and compares every table, the cards and the README; exit 1 on one changed digit
  python3 build/count.py --check --papers DIR     also looks up every quotation on its page in the official files, saved in DIR
                                                  under the names in sources.tsv (needs pdftotext), and tests their checksums
Python 3, standard library only."""
import csv, hashlib, html, io, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def flat(s):
    for a, b in (('\u201c', '"'), ('\u201d', '"'), ('\u2018', "'"), ('\u2019', "'")): s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)
def table(rows):
    o = io.StringIO(); csv.writer(o, delimiter='\t', lineterminator='\n').writerows(rows); return o.getvalue()
Q = {r['key']: r for r in tsv('sources/passages.tsv')}; C = tsv('sources/complaints.tsv')
def money():
    out = [['fiscal_year_july_to_june', 'all_nonprofit_sponsors_million_dollars', 'feeding_our_future_million_dollars', 'share_percent', 'page']]
    for y in range(2019, 2023):
        w = Q[f'paid {y}']['exact_words'].replace('$ ', '').split(); a, b = w[1], w[3]
        out.append([str(y), a, b, f'{100*float(b)/float(a):.1f}', Q[f'paid {y}']['page']])
    return out
GROUPS = ['sent, shared or referred to Feeding Our Future, or Feeding Our Future asked to look into it', 'Feeding Our Future contacted or asked for its answer',
          'complainant told to settle it with Feeding Our Future', 'something else, or the timeline names no step']
MONTHS = 'January February March April May June July August September October November December'.split()
def months():
    """the dollars of each month: the height of the auditor's line between the ruled lines for $0 and $35 million, to the nearest $10,000"""
    H = {r['what']: float(r['height_on_the_page']) for r in tsv('sources/reimbursements_line.tsv')}; low, high = H['$0 million'], H['$35 million']
    out = [['year', 'month', 'dollars', 'on_the_card']]
    for i in range(41):
        y, m = 2018+(7+i)//12, MONTHS[(7+i) % 12]; v = round((H[f'{m} {y}']-low)/(high-low)*3500)*10000
        out.append([str(y), m, str(v), f'${v/1e6:.0f} million' if y == 2021 else ''])
    return out
def groups():
    out = [['what_the_state_did', 'complaints', 'which']]
    for g in GROUPS:
        n = [r['number'] for r in C if r['group'] == g]; out.append([g, str(len(n)), ', '.join(n)])
    return out+[['all', str(len(C)), '']]
def every(): return [['number', 'received', 'about', 'group', 'page']]+[[r['number'], r['received'], r['about'], r['group'], r['page']] for r in C]
ORDER = [('June 2018 to December 2021', 'at least 30'), ('April 2020', '30 children'), ('April 2020', '1,800 children'), ('April 2020', 'no evidence'), ('September 2020', 'restaurant'), ('October 2020', 'approved anyway'),
  ('January 2021', 'trucks'), ('February 2021', 'FBI first'), ('April 2021', 'to the FBI'), ('April 2021', 'judge'), ('April 2021', 'no formal order'), ('June 2021', 'contempt'), ('August 2021', 'kickback claimed'), ('August 2021', 'the other way round'),
  ('August 2021', 'at least part'), ('August 2021', 'in effect'), ('August 2021', 'four months'), ('December 2021', 'stop contacting'), ('January 20, 2022', 'FBI search'), ('March 2025', 'verdict'),
  ('2017 to February 2024', 'autism complaints'), ('2017 to February 2024', 'autism closed'), ('February 2026', 'autism still paid')]
def record(): return [['when', 'exact_words', 'paper', 'page']]+[[w, Q[k]['exact_words'], Q[k]['paper'], Q[k]['page']] for w, k in ORDER]
T = {'1_payments_2019_2022.tsv': money, '2_thirty_complaints_by_what_the_state_did.tsv': groups, '3_all_thirty_complaints.tsv': every, '4_the_record_in_order.tsv': record, '5_payments_by_month_of_the_meals.tsv': months}
if '--check' not in sys.argv:
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, f in T.items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8', newline='') as h: h.write(table(f()))
    print('wrote', len(T), 'tables'); sys.exit(0)
bad = []
def ok(what, good):
    print('OK ' if good else 'BAD', what)
    if not good: bad.append(what)
for n, f in T.items(): ok('table '+n, read('tables/'+n) == table(f()))
ok('numbers 1 to 30, each once', [r['number'] for r in C] == [str(i) for i in range(1, 31)])
ok('every group is known', all(r['group'] in GROUPS for r in C))
words = flat(' '.join(r['exact_words'] for r in Q.values())); one = json.loads(read('card.json')); two = json.loads(read('card_2.json'))
ok('card: the passage word for word', flat(one['passage'][0]['text'].replace('==', '')) in words); ok('card: four months', 'four months' in words and one['number']['big'] == '4 months')
M = [r[2] for r in money()[2:]]
ok('card 2: the bars', [f"{r['value']}" for r in two['bars']['rows']] == M and [r['label'] for r in two['bars']['rows']] == [f'${m} million' for m in M]); ok('card 2: the title', f'${M[-1]} million' in two['title'])
R = flat(read('README.md'))
for r in money()[1:]: ok(f'README: the row of {r[0]}', f'| July {int(r[0])-1} to June {r[0]} | ${r[2]} million | ${r[1]} million | {r[3]}% |' in R)
for r in groups()[1:-1]: ok('README: '+r[0], f'| {r[0][0].upper()+r[0][1:]} | {r[1]} | {r[2]} |' in R)
# the card with the months of 2021
V = {(int(y), MONTHS.index(m)+1): int(v) for y, m, v, _ in months()[1:]}; Y = [r for r in months() if r[0] == '2021']; ALT, LIM = flat(read('ALT__v2.txt')), flat(read('LIMITS.md'))
def span(a, b): return sum(v for k, v in V.items() if a <= k <= b)
def near(a, b, room): return abs(a-b) <= room
H = [float(r['height_on_the_page']) for r in tsv('sources/reimbursements_line.tsv')][:8]; ok('the eight ruled lines stand evenly', all(near(b-a, (H[7]-H[0])/7, .1) for a, b in zip(H, H[1:])))
ok('the line: April 2021 is nearly $32 million, as printed', 31.5e6 <= V[2021, 4] < 32e6); ok('the line: April 2021 is the peak', max(V, key=V.get) == (2021, 4))
ok('the line: the last five months of 2018 and of 2019, as printed', near(span((2018, 8), (2018, 12)), 307e3, 2e4) and near(span((2019, 8), (2019, 12)), 1.8e6, 5e4))
paid = {int(r[0]): float(r[2])*1e6 for r in money()[1:]}; ok('the line: all 41 months against four fiscal years', near(sum(V.values()), sum(paid.values()), 1.5e6) and f'${sum(V.values())/1e6:.1f} million' in LIM and f'${sum(paid.values())/1e6:.1f} million' in LIM)
half = span((2021, 7), (2021, 12)); before = span((2020, 7), (2021, 6)); ok('July to December 2021 add up to about $70 million', near(half, 70e6, .5e6) and sum(int(r[3].split()[0][1:]) for r in Y[6:]) == 70)
ok('for earlier meals: about $28 million, both ways', round((paid[2022]-half)/1e6) == round((before-paid[2021])/1e6) == 28 and all(w in LIM for w in ('$28 million', f'${half/1e6:.1f} million', f'about ${before/1e6:.0f} million')))
ok('ALT__v2: the twelve bars', len(Y) == 12 and all(f'{r[1]} {r[3]}' in ALT for r in Y)); ok('README: the twelve bars', all(f'{r[1]} {r[3]}' in R for r in Y))
quoted = [q for q in re.findall(r'"([^"]*)"', R.split('## Sources')[0])]
for q in quoted: ok('README quotes: '+q[:60], q.rstrip('.,') in words)
ok('README: there are quotations to test', len(quoted) > 8)
if '--papers' in sys.argv:
    D = sys.argv[sys.argv.index('--papers')+1]; text = {}
    for s in tsv('sources.tsv'):
        f = os.path.join(D, s['saved_as'])
        with open(f, 'rb') as h: b = h.read()
        ok('checksum '+s['saved_as'], hashlib.sha256(b).hexdigest() == s['sha256'])
        if s['saved_as'] == 'fof.pdf': ok('the line once more out of the PDF', subprocess.run([sys.executable, '-IB', f'{ROOT}/build/read_line.py', f], capture_output=True).returncode == 0)
        if f.endswith('.pdf'):
            text[s['paper']] = [[flat(x) for x in subprocess.run(['pdftotext', *o, f, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace').split('\f')] for o in (['-layout'], [])]
        else: text[s['paper']] = [flat(html.unescape(re.sub(r'<[^>]+>', ' ', b.decode('utf-8', 'replace'))))]
    def there(p, n, w): return any(flat(w) in t[n-1] for t in text[p])
    for k, r in Q.items():
        if r['pdf_page']: ok(f"found on page {r['page']}: {k}", there(r['paper'], int(r['pdf_page']), r['exact_words']))
        else: ok('found in the law', all(x.strip() in text[r['paper']][0] for x in r['exact_words'].split('[...]')))
    for r in C:
        if r['what_the_state_did_in_the_auditors_words']: ok(f"found on page {r['page']}: complaint {r['number']}", there('auditor_2024', int(r['page'])+8, r['what_the_state_did_in_the_auditors_words']))
    ok('control: a made-up sentence is not found', not any(there('auditor_2024', i, 'MDE investigated this irregularity at once') for i in range(1, 120)))
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
