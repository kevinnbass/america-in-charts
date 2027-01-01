#!/usr/bin/env python3
"""Tests every number of this page and of the card.
  python3 build/count.py --check                 tests the tables, the card and the README; exit 1 on a changed number
  python3 build/count.py --check --papers DIR    also looks up every quotation in the papers, saved in DIR as the names in
                                                 sources.tsv say (needs pdftotext); also tests their checksums
Python 3, standard library only."""
import csv, hashlib, html, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def cents(s): a, b = s.split('.'); return int(a) * 100 + int(b)
def flat(s):
    for a, b in (('\u201c', '"'), ('\u201d', '"'), ('\u2018', "'"), ('\u2019', "'")): s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)
bad = []
def ok(what, got, want=True):
    print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}')
    if got != want: bad.append(what)
T = {r['what']: r for r in tsv('tables/1_what_the_papers_say.tsv')}
PIN = {'Jobs for Purdue': '75', 'What Purdue paid McKinsey, about': '$93,546,499', 'The promise to the FDA': 'two years', 'The price': '$7,000', 'The range for one event': '~$6k (cost of OxyContin) to ~$14k (excess medical costs)',
    'The possible cost, seven biggest payer accounts': '$52.8 million to $123 million', 'What the FDA paid for the project': '$5,092,242.46',
    'The settlement': '$650 million', 'The sentence of one former senior partner': 'six months'}
for k, v in PIN.items():
    ok(f'{k}: {v}', T[k]['number'], v); ok('   and the quoted words carry it', v in T[k]['exact_words'])
ok('no other row has a number', sorted(k for k in T if T[k]['number']), sorted(PIN))
parts = {r['part']: cents(r['dollars']) for r in tsv('tables/2_the_650_million.tsv')}
ok('the four parts make $650 million', sum(parts.values()), 65000000000)
ok('the forfeiture is what Purdue had paid', parts['Forfeiture: all that Purdue had paid McKinsey'], 9354649900)
pay = [(r['due'], cents(r['dollars_without_interest'])) for r in tsv('tables/3_the_installments.tsv')]
ok('the five installments make $650 million', sum(a for _, a in pay), 65000000000); ok('the last one is due', pay[-1][0], '2028-12-16')
card = json.loads(read('card.json')); words = flat(' '.join(r['exact_words'] for r in T.values()))
for p in card['passage']: ok('card: ' + p['label'], any(flat(p['text'].replace('==', '')).split('One slide ')[-1] in x for x in [words]))
ok('card: the price in the title', '$7,000' in card['title']); ok('card: not done', "Purdue didn't do it." in card['sub'])
R = flat(read('README.md'))
for v in ('$7,000', '$52.8 million to $123 million', '$5,092,242.46', '$93,546,499', '$323,020,647.75', '$231,432,853.25', '$650 million', 'did not implement'): ok('README has ' + v, v in R)
post = R.split('## The short post, sentence by sentence')[1].split('## The record in order')[0]; quotes = re.findall(r'"([^"]+)"', post)
quotes = [q for q in quotes if q != 'Plan']     # the word of the post itself
ok('the post: quotations in its table', len(quotes), 10)
for q in quotes: ok('the post, quoted from table 1: ' + q[:60], q in words.replace('"', ''))
ok('control: a made-up quotation is not in table 1', 'Purdue Pharma paid $7,000 to each patient' in words.replace('"', ''), False)
if '--papers' in sys.argv:
    D = sys.argv[sys.argv.index('--papers') + 1]; text = {}
    for s in tsv('sources.tsv'):
        f = os.path.join(D, s['saved_as'])
        with open(f, 'rb') as h: b = h.read()
        ok('checksum ' + s['saved_as'], hashlib.sha256(b).hexdigest(), s['sha256'])
        if f.endswith('.pdf'):
            t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
            text[s['key']] = [flat(x) for x in t.split('\f')]
        else: text[s['key']] = [flat(html.unescape(re.sub(r'<[^>]+>', '', b.decode('utf-8', 'replace'))))]
    for k, r in T.items():
        pages = text[r['source']]; n = int(r['page']) if r['page'] else 1
        ok(f'found in {r["source"]}, page {n}: {k}', flat(r['exact_words']) in (pages[n - 1] if r['page'] else pages[0]))
    ok('control: a made-up sentence is not found', any('Purdue Pharma paid $7,000 to each patient' in x for p in text.values() for x in p), False)
    a = ' '.join(text['agreement'])
    for v in ('$323,020,647.75', '$231,432,853.25', '$93,546,499', '$2,000,000', '12/16/2024 $175,000,000.00', '12/16/2025 $175,000,000.00', '12/16/2026 $100,000,000.00', '12/16/2027 $100,000,000.00', '12/16/2028 $100,000,000.00'): ok('found in the agreement: ' + v, v in a)
print('ALL OK' if not bad else f'{len(bad)} BAD'); sys.exit(bool(bad))
