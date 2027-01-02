#!/usr/bin/env python3
"""Makes the three tables from sources/ and tests them, the README and the name of this folder.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit or a quoted word has changed
  python3 build/count.py --check hearing=FILE salon=FILE ...   also looks up each quotation in a page that you saved yourself (HTML or text)
Python 3, standard library only."""
import csv, html, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources.tsv')}; QUO = tsv('sources/quotations.tsv'); CASES = tsv('sources/cases.tsv')
def lines(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    a = [list(CASES[0])[:-1] + ['papers']] + [list(r.values())[:-1] + ['; '.join(SRC[k]['address'] for k in r['papers'].split(';'))] for r in CASES]
    b = tsv('sources/bennett_1990.tsv'); n = {r['what']: int(r['opinions']) for r in b}; total, gov, out = n.values()
    c = [['what', 'opinions', 'percent_of_889', 'page']] + [[r['what'], r['opinions'], f"{100 * int(r['opinions']) / total:.1f}", r['page']] for r in b]
    c.append(['in neither number (889 less 604 less 139)', total - gov - out, f'{100 * (total - gov - out) / total:.1f}', 'computed'])
    d = [['from', 'to', 'days', 'what']] + [[r['from'], r['to'], (date.fromisoformat(r['to']) - date.fromisoformat(r['from'])).days, r['what']] for r in tsv('sources/days.tsv')]
    return {'tables/1_four_cases.tsv': lines(a), 'tables/2_who_spoke_in_the_times_1983_1986.tsv': lines(c), 'tables/3_days_between.tsv': lines(d)}
def plain(s):
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s); s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'}))
    return re.sub(r'[\W_]+', '', s).lower()
def check(files):
    bad = []
    def ok(what, got, want=True):
        print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got!r}, wanted {want!r}'); got == want or bad.append(what)
    T = tables()
    for n, t in T.items(): ok(n, read(n) == t)
    b = [l.split('\t') for l in T['tables/2_who_spoke_in_the_times_1983_1986.tsv'].splitlines()[1:]]
    ok('the count of 1990', [r[1] for r in b], ['889', '604', '139', '146']); ok('the shares', [r[2] for r in b], ['100.0', '67.9', '15.6', '16.4'])
    days = [l.split('\t')[2] for l in T['tables/3_days_between.tsv'].splitlines()[1:]]; ok('days between', days, ['192', '935', '114', '1249'])
    words = {q['key']: q['exact_words'] for q in QUO}
    for r in tsv('sources/bennett_1990.tsv')[:3]: ok(f"{r['opinions']} stands in a quoted sentence", any(r['opinions'] in words[k] for k in ('b_889', 'b_604', 'b_139')))
    me = read('README.md'); ok('years in the name of the table', [r['year'] for r in CASES], '2002 2004 2011 2017'.split())
    for y in (r['year'] for r in CASES): ok(f'{y} stands in the README', f'**{y}' in me)
    for v in [r[1] for r in b] + [r[2] + '%' for r in b] + days: ok(f'{v} stands in the README', re.search(rf'(?<![\d.]){re.escape(v)}(?![\d])', me) is not None)
    known = plain(' | '.join(words.values())) + plain(read('sources/titles.tsv'))
    for s in (s for s in re.findall(r'"([^"\n]*)"', me) if len(s) > 11): ok(f'quoted in the README: {s[:50]}', plain(s) in known)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(re.sub(r'(\w)-\n\s*', r'\1', f.read()))
        for q in QUO:
            if q['source_key'] == k: ok(f'{k}: {q["key"]} stands in the saved page', plain(q['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/{n}', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
