#!/usr/bin/env python3
"""What happened to the Communist Control Act of 1954: makes the tables from sources/ and tests the numbers of the post, the cards and the page.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check blawis=FILE albertson=FILE ...   also looks up each quotation in a text that you saved yourself (keys: sources.tsv)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; ROWS = tsv('sources/passages'); LAW = tsv('sources/law_of_1993')
ROLL = tsv('sources/senate_roll_call_page_15121'); VOTES = tsv('sources/votes_of_august_19_1954')
GROUPS = [('Democrats voting yes', 'yes', 'D'), ('Republicans voting yes', 'yes', 'R'), ('Independent voting yes', 'yes', 'I'), ('Voting no', 'no', ''), ('Not voting', 'not voting', '')]
def senate():
    """the Senate's vote of August 19, 1954: the rows of CARD__v2.png, counted from the names"""
    return [(label, sum(r['vote'] == v and p in ('', r['party']) for r in ROLL)) for label, v, p in GROUPS]
def announced(): return sum(r['vote'] == 'not voting' and r['announced_as_yes'] == 'yes' for r in ROLL)
def senate_table(): return 'group\tsenators\n' + ''.join(f'{a}\t{n}\n' for a, n in senate())
def day(n): return date.fromisoformat(next(r['date'] for r in ROWS if r['order'] == str(n)))
def sections():
    """sections of the law of 1950 that section 803(1) repealed"""
    o = []
    for a, b in re.findall(r'(\d+)(?: through (\d+))?', LAW[4]['exact_words']): o += range(int(a), int(b or a) + 1)
    return o
def table():
    a = [['date', 'who', 'what_happened', 'struck_down', 'exact_words', 'source', 'where', 'address']]
    a += [[r['date'], r['who'], r['what_happened'], r['struck_down'], r['exact_words'], SRC[r['source_key']]['what'], r['where'], SRC[r['source_key']]['address']] for r in ROWS]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def page_rows(): return [f"| {r['date']} | {r['who']} | {r['what_happened']} | [{r['where']}]({SRC[r['source_key']]['address']}) |" for r in ROWS]
def plain(s): return ' '.join(re.sub(r'-\n\s*', '', s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-'})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/what_happened_to_the_act.tsv', encoding='utf-8') as f: ok('table', f.read() == table())
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: ok('rows on the page', [l for l in f.read().splitlines() if re.match(r'\| (19|20)\d\d', l)] == page_rows())
    with open(f'{ROOT}/tables/senate_vote_of_august_19_1954.tsv', encoding='utf-8') as f: ok('table of the Senate vote', f.read() == senate_table())
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: ok('the Senate vote on the page', [l for l in f.read().splitlines() if re.match(r'\| (Democrats|Republicans|Independent|Voting|Not) ?[^|]*\| \d+ \|$', l)], [f'| {a} | {n} |' for a, n in senate()])
    ok('senators, each name once', (len(ROLL), len({r['name_as_printed'] for r in ROLL})), (96, 96)); ok('the Senate vote', [n for _, n in senate()], [39, 39, 1, 0, 17]); ok('not voting but announced as yes', announced(), 16)
    ok('the printed totals', [re.findall(r'\d+', VOTES[i]['exact_words']) for i in (0, 2)], [['79', '0'], ['265', '2', '164']]); ok('the yeas add up to the printed 79', sum(n for _, n in senate()[:3]), 79)
    ok('events', len(ROWS), 11); ok('in order of time', [r['date'] for r in ROWS] == sorted(r['date'] for r in ROWS))
    ok('courts that struck sections down', [r['source_key'] for r in ROWS if r['struck_down'].startswith('yes')], ['blawis'])
    ok('years from the Act to the memorandum', day(11).year - day(1).year, 72); ok('weeks from the Act to New Jersey, rounded', round((day(2) - day(1)).days / 7), 7)
    ok('sections of the law of 1950 repealed in 1993', len(sections()), 13); ok('the Act on the list of 1993', 'Communist Control Act of 1954' in LAW[2]['exact_words'])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(re.sub(r'\*\d+', ' ', f.read()))
        for r in ROWS:
            if r['source_key'] == k: ok(f"{k}: quotation {r['order']} is in the saved text", plain(r['exact_words']) in t)
        if k == 'friendship':
            for r in LAW: ok(f"{k}: {r['where']}", plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        with open(f'{ROOT}/tables/what_happened_to_the_act.tsv', 'w', encoding='utf-8') as f: f.write(table())
        with open(f'{ROOT}/tables/senate_vote_of_august_19_1954.tsv', 'w', encoding='utf-8') as f: f.write(senate_table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
