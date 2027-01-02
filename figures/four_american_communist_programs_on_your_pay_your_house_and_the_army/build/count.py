#!/usr/bin/env python3
"""Four American Communist programs: makes the table from sources/ and tests the page.
  python3 build/count.py           writes tables/, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check plp=FILE rcp=FILE ...   also looks up each quotation in a text that you saved yourself (keys: sources.tsv; for the PDF: pdftotext -layout)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; ROWS = tsv('sources/passages'); SEATS = tsv('sources/seats_of_the_legislature')
GROUP = {'plp': 'Progressive Labor Party', 'frso': 'Freedom Road Socialist Organization', 'rcp': 'Revolutionary Communist Party, draft of 2010', 'cpusa': 'Communist Party USA'}
OUT = 'tables/what_the_four_programs_say.tsv'
def table():
    a = [['group', 'date', 'about', 'side', 'exact_words', 'where', 'address']]
    a += [[GROUP[r['source_key']], SRC[r['source_key']]['date'], r['about'], r['side'], r['exact_words'], r['where'], SRC[r['source_key']]['address']] for r in ROWS]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def page_rows(side): return [f"| {GROUP[r['source_key']]} | {r['about'].split(', the other')[0]} | \"{r['exact_words']}\" | [{r['where']}]({SRC[r['source_key']]['address']}) |" for r in ROWS if r['side'] == side]
def seat_rows(): return [f"| {r['percent']} percent | {r['who_votes']} | {r['who_can_be_a_candidate']} |" for r in SEATS]
def plain(s):
    s = re.sub(r'\n\s*(\d+\s+)?Constitution for the New Socialist Republic in North America \(Draft Proposal\)(\s+\d+)?', '\n', s)
    s = re.sub(r'-\n\s*', '', s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-', '\u2014': '-'}))
    return re.sub(r'\s*-\s*', '-', ' '.join(s.split()))
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if want is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/{OUT}', encoding='utf-8') as f: ok('table', f.read() == table())
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: lines = f.read().splitlines()
    ok('rows on the page', [l for l in lines if l.startswith(tuple(f'| {g} |' for g in GROUP.values()))] == page_rows('plan') + page_rows('other side'))
    ok('seats on the page', [l for l in lines if re.match(r'\| \d+ percent', l)] == seat_rows())
    ok('programs', len({r['source_key'] for r in ROWS}), 4); ok('percent of seats, all four ways', sum(int(r['percent']) for r in SEATS), 100)
    ok('seats in ten with candidates from the council of the Party', sum(int(r['percent']) for r in SEATS if 'council' in r['who_can_be_a_candidate']) / 10, 3.0)
    ok('each program is also quoted for the other side, except the one that has no such line', sorted({r['source_key'] for r in ROWS if r['side'] == 'other side'}), ['cpusa', 'frso', 'rcp'])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = f.read()
        if '<html' in t.lower(): t = html.unescape(re.sub(r'<[^>]+>', '', t))
        t = plain(t)
        for r in ROWS:
            if r['source_key'] == k: ok(f"{k}: {r['about']} is in the saved text", plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        with open(f'{ROOT}/{OUT}', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
