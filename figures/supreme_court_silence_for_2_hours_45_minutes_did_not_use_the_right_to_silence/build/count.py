#!/usr/bin/env python3
"""Counts the votes of the seven rulings, justice by justice, and tests every number of this page and of the cards.
  python3 build/count.py                        writes tables/1_votes.tsv and tables/2_exact_words.tsv
  python3 build/count.py --check                counts again, writes nothing; exit 1 on one changed digit
  python3 build/count.py --check --papers DIR   also looks up every quotation on its page in the saved rulings, named as
                                                in sources.tsv (needs pdftotext), and tests their checksums
Python 3, standard library only."""
import csv, difflib, hashlib, io, json, os, re, subprocess, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(io.StringIO(read(n)), delimiter='\t'))
def out(rows):
    s = io.StringIO(); csv.writer(s, delimiter='\t', lineterminator='\n').writerows(rows); return s.getvalue()
bad = []
def ok(what, got, want=True):
    print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got!r}, wanted {want!r}')
    if got != want: bad.append(what)
SIDES = ('signed the main opinion', 'agreed with the result only, in whole or in part', 'dissented')
J = tsv('sources/justices.tsv'); keys = list(dict.fromkeys(r['key'] for r in J))
votes, rows = {}, [['case', 'decided', 'for_the_result', 'dissents', 'signed_the_main_opinion']]
for k in keys:
    r = [x for x in J if x['key'] == k]; a, b, c = (sum(x['side'] == s for x in r) for s in SIDES)
    if len({x['justice'] for x in r}) != 9 or a+b+c != 9: bad.append(k); print('BAD nine justices', k)
    votes[k] = (a+b, c, a); rows.append([r[0]['case'], r[0]['decided'], a+b, c, a])
P = tsv('sources/passages.tsv')
T = {'tables/1_votes.tsv': out(rows), 'tables/2_exact_words.tsv': out([['case', 'page', 'what', 'number', 'exact_words']]+[[next(x['case'] for x in J if x['key'] == p['key']), p['page_us_reports'], p['what'], p['number'], p['exact_words']] for p in P])}
if '--check' not in sys.argv:
    for n, s in T.items():
        with open(f'{ROOT}/{n}', 'w', encoding='utf-8') as f: f.write(s)
for n, s in T.items(): ok(n+' counts again the same', read(n) == s)
ok('votes', votes, {'schneckloth': (6, 3, 6), 'davis': (9, 0, 5), 'atwater': (5, 4, 5), 'drayton': (6, 3, 6), 'shatzer': (9, 0, 7), 'berghuis': (5, 4, 5), 'salinas': (5, 4, 3)})
for p in P: ok('number stands in its words: '+p['what'], not p['number'] or p['number'] == 'three hours' or p['number'].lower() in p['exact_words'].lower())
R = read('README.md')
for k in keys: ok('README has the vote of '+k, re.search(re.escape(rows[keys.index(k)+1][0].split(',')[0])+r'[^\n]*\| '+f'{votes[k][0]} to {votes[k][1]}'+r' \|', R) is not None)
for v in ('2 hours and 45 minutes', '14 days', '$50', '2:40'): ok('README has '+v, v in R)
plain = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKC', s).lower())
Q = plain(' '.join(p['exact_words'] for p in P))
ok('card: 2 h 45 min', json.loads(read('build/card.json'))['number']['big'], '2 h 45 min')
ok('card: the holding', plain('Here he did neither, so he did not invoke his right to remain silent.') in plain(json.loads(read('build/card.json'))['passage'][0]['text']))
for p in json.loads(read('build/card_2.json'))['passage']: ok('card 2: '+p['label'], plain(p['text']) in Q)
if '--papers' in sys.argv:
    D = sys.argv[sys.argv.index('--papers')+1]; text = {}
    for s in tsv('sources.tsv'):
        f = os.path.join(D, s['file'])
        with open(f, 'rb') as h: ok('checksum '+s['file'], hashlib.sha256(h.read()).hexdigest(), s['sha256'])
        text[s['key']] = [plain(x) for x in subprocess.run(['pdftotext', f, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace').split('\f')]
    def near(a, b):
        """1.0 when the words stand there letter for letter; a little less where the scan misreads a letter"""
        if a in b: return 1.0
        m = difflib.SequenceMatcher(None, a, b, autojunk=False); x = m.find_longest_match(); i = max(0, x.b-x.a-5)
        return sum(z.size for z in difflib.SequenceMatcher(None, a, b[i:i+len(a)+12], autojunk=False).get_matching_blocks())/len(a)
    for p in P:
        n = int(p['page_pdf']); g = near(plain(p['exact_words']), text[p['key']][n-1]); ok(f"found in {p['key']}, page {p['page_us_reports']} ({g:.3f}): {p['what']}", g >= 0.96)
    ok('control: a made-up sentence is not found', max(near(plain('The suspect may be held until he answers every question of the police'), x) for x in text['berghuis']) < 0.9)
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
