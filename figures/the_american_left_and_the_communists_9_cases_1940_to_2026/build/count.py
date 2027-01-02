#!/usr/bin/env python3
"""The American left and the Communists, 1940 to 2026: makes tables/who_did_what.tsv from sources/ (Python 3 alone).
  python3 build/count.py           writes the table
  python3 build/count.py --check   makes it again, compares it with the table, the page and the pinned sources; exit 1 on any difference
  python3 build/count.py KEY=FILE  looks up the passages of one source in a text that you saved yourself (keys: sources/passages.tsv)"""
import csv, hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = {'events.tsv': 'bb637533195208911aada8a046fde51bd8835f80f42aa23afe155b60235c6488', 'passages.tsv': 'd527681715ec392a2af8936eb31813ebd25a5f664a2cc368f84f51e3800e1284'}
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def table():
    P = read('passages.tsv'); o = ['year\twho\twhat\tpages\taddresses']
    for e in read('events.tsv'):
        k = e['sources'].split(', '); hits = [p for p in P if p['key'] in k]; assert {p['key'] for p in hits} == set(k), e
        o.append('\t'.join([e['year'], e['who'], e['what'], '; '.join(dict.fromkeys(p['page'] for p in hits)), ' '.join(dict.fromkeys(p['address'] for p in hits))]))
    return '\n'.join(o) + '\n'
def page_rows(): return [f"| {e['year']} | {e['who']} | {e['what']} |" for e in read('events.tsv')]
def bare(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')): s = s.replace(a, b)
    return re.sub(r'[\s\u00ad-]+', '', s).lower()
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for n, h in PIN.items():
        with open(f'{ROOT}/sources/{n}', 'rb') as f: ok(f'sources/{n} unchanged', hashlib.sha256(f.read()).hexdigest() == h)
    with open(f'{ROOT}/tables/who_did_what.tsv', encoding='utf-8') as f: ok('the table', f.read() == table())
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the rows on the page', [l for l in page.splitlines() if re.match(r'\| \d{4} ', l)] == page_rows())
    quotes = re.findall(r'^> "(.+)"$', page, re.M); have = [bare(p['exact_words']) for p in read('passages.tsv')]
    ok(f'{len(quotes)} set-off quotations on the page are in sources/passages.tsv', len(quotes) >= 8 and all(any(bare(q) in h for h in have) for q in quotes))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    own = [a.split('=', 1) for a in sys.argv[1:] if '=' in a]
    for k, f in own:
        with open(f, encoding='utf-8', errors='replace') as h: t = bare(h.read())
        for p in read('passages.tsv'):
            if p['key'] == k: print('found    ' if bare(p['exact_words']) in t else 'NOT FOUND', p['exact_words'][:90])
    if not own:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        with open(f'{ROOT}/tables/who_did_what.tsv', 'w', encoding='utf-8') as f: f.write(table())
