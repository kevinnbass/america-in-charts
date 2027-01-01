#!/usr/bin/env python3
"""What food stamps could buy, hot and cold: makes the tables from sources/ and tests the numbers of the page.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a word or a digit has changed
  python3 build/count.py --check list=FILE notice=FILE rule_2016=FILE   also looks up each passage in an official page that you saved yourself
Python 3, standard library only."""
import csv, hashlib, html, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS, LISTS, DIS = tsv('sources/passages'), tsv('sources/the_two_lists'), tsv('sources/disaster_exceptions')
SRC = {r['key']: r for r in tsv('sources')}
def words(n): return next(p['exact_words'] for p in PAS if p['order'] == str(n))
def items(k): return [r['exact_words'] for r in LISTS if r['list'] == k]
PLANT, BAN, NEW = date(1973, 8, 10), date(1977, 10, 1), date(2026, 12, 23)
def years(a, b): return b.year - a.year - ((b.month, b.day) < (a.month, a.day))
def added(): return re.search(r'inserting "([^"]+)"', words(8))[1]
def votes():
    h = re.search(r'House Dec\. 11 with a vote of (\d+)-(\d+) and the Senate Dec\. 18 with a vote of (\d+)-(\d+)', words(11)); c = re.search(r'(\d+) - (\d+) \(Roll no\. 145\)', words(12))
    return [('2026-04-30', 'House', 'the chicken alone, as a change to an earlier farm bill (H.R. 7567)', c[1], c[2]), ('2026-12-11', 'House', 'the whole farm bill (H.R. 11270)', h[1], h[2]), ('2026-12-18', 'Senate', 'the whole farm bill (H.R. 11270)', h[3], h[4])]
def tables():
    law = [('1973-08-10', 'seeds and plants', 'come into the law', words(1), 'law_1973'), ('1977-09-29', 'hot foods', 'are barred, in force from October 1, 1977', words(2), 'law_1977'), ('1977-09-29', 'seeds and plants', 'stay in the law', words(3), 'law_1977'),
           ('2025-10-21', 'hot foods', 'are still barred', words(6), 'law_2025'), ('2025-10-21', 'seeds and plants', 'are still in the law', words(7), 'law_2025'), ('2026-12-23', 'hot rotisserie chicken', 'is taken out of the ban', words(8), 'law_2026')]
    st = {}
    for r in DIS: st.setdefault((r['approved'][:4], r['state']), []).append(r)
    t = {'1_the_two_lists': [('list', 'exact_words')] + [(r['list'], r['exact_words']) for r in LISTS],
         '2_the_law_1973_1977_2026': [('day', 'what', 'what_happened', 'exact_words', 'address')] + [(a, b, c, d, SRC[k]['address']) for a, b, c, d, k in law],
         '3_hot_food_after_disasters_2025_2026': [('year', 'state', 'event', 'approvals', 'first', 'last', 'address')] + [(y, s, v[0]['event'], str(len(v)), min(x['approved'] for x in v), max(x['approved'] for x in v), v[0]['address']) for (y, s), v in sorted(st.items())],
         '4_votes_2026': [('day', 'chamber', 'on_what', 'yes', 'no')] + votes()}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in t.items()}
def plain(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'}))).strip()
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok(f'table {k}', f.read() == v, True)
    for n, h in HASH.items():
        with open(f'{ROOT}/sources/{n}.tsv', 'rb') as f: ok(f'words of {n}', hashlib.sha256(f.read()).hexdigest()[:16], h)
    ok('full years of the ban before the chicken came in', years(BAN, NEW), 49); ok('full years of the plant', years(PLANT, NEW), 53)
    ok('words put in', (added(), len(added().split())), ('hot rotisserie chicken and', 4)); ok('the ban of 1977 in the law of 2025', words(6) in words(2), True); ok('the plants of 1977 in the law of 2025', words(7), words(3))
    ok('things on the two lists', (len(items('allowed')), len(items('not allowed'))), (6, 7)); ok('votes', [v[3:] for v in votes()], [('384', '35'), ('376', '43'), ('88', '9')])
    ok('approvals and states after disasters', (len(DIS), len({r['state'] for r in DIS}), len({r['state'] for r in DIS if r['approved'] < '2026'})), (19, 8, 5))
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for w in items('allowed') + items('not allowed') if k == 'list' else [x['exact_words'] for x in PAS if x['source_key'] == k]: ok(f'{k}: {w[:50]}', w in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
HASH = {'passages': '309d0e7bcc3ad59b', 'the_two_lists': '193a4f8b58e381a2', 'disaster_exceptions': '725cc5cb5cad5ff0'}
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
