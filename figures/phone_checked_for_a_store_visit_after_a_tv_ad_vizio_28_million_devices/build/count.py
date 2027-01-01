#!/usr/bin/env python3
"""The passages, the two settings and the numbers behind the cards.
  python3 build/count.py           writes tables/ from sources/passages.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a word has changed
  python3 build/count.py --check policy=FILE supp=FILE   also looks up each passage in a page that you saved yourself
Python 3, standard library only."""
import csv, hashlib, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASSAGES = 'f8ccac1cecfa4bf27c76b599fa7c0bb781cdf41309731c6bd289a6e95f73f9fd'
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = tsv('sources/passages.tsv'); SRC = {r['key']: r for r in tsv('sources.tsv')}; Q = {r['key']: r['exact_words'] for r in ROWS}
def devices(k='devices'): return int(re.search(r'(\d+)(?: million\+|\+ million)', Q[k])[1])
def tables():
    J = lambda a: '\n'.join('\t'.join(r) for r in a) + '\n'
    a = [['paper', 'heading', 'exact_words', 'address']] + [[SRC[r['source']]['what'], r['heading'], r['exact_words'], SRC[r['source']]['address']] for r in ROWS]
    b = [['setting', 'can_be_refused_at_setup', 'how_to_turn_it_off_after_setup', 'what_the_policy_says_happens_then'],
         ['Viewing Data', 'yes', Q['viewing_off'], Q['no_harm']], ['Activity Data', 'yes', Q['activity_off'], Q['activity_off_2']]]
    c = [['what', 'value', 'paper'], ['devices opted in, active within the past 365 days, in millions, more than', str(devices()), SRC['inscape_q2']['what']],
         ['devices opted in, in millions, more than, second paper', str(devices('devices_2')), SRC['platformplus']['what']],
         ['day of the policy', Q['day'].split(': ')[1], SRC['policy']['what']], ['day Walmart completed the purchase', Q['owner_day'], SRC['walmart']['what']]]
    return {'1_passages.tsv': J(a), '2_two_settings.tsv': J(b), '3_numbers.tsv': J(c)}
def plain(s): return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\u2019', "'").split())
def check(files):
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    with open(f'{ROOT}/sources/passages.tsv', 'rb') as f: ok('passages unchanged', hashlib.sha256(f.read()).hexdigest() == PASSAGES)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == t)
    ok('28 million in both papers', devices() == devices('devices_2') == 28)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for r in ROWS:
            if r['source'] == k: ok(f'{k}: {r["key"]} is in the saved page', plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
