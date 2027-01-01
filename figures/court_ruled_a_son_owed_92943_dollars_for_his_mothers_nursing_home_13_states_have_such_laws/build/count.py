#!/usr/bin/env python3
"""State laws that tell a grown child to support a parent in need: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LAWS, GONE, WORDS = read('laws'), read('repeals'), read('court_words')
def amount(): return float(re.search(r'\$([\d,]+\.\d\d)', WORDS[0]['exact_words'])[1].replace(',', ''))
def states(): return [r['state'] for r in LAWS]
def crimes(): return [r['state'] for r in LAWS if r['kind'] == 'crime']
def tables():
    T = {'1_states_with_the_law_january_1_2027.tsv': [['state', 'law', 'kind', 'limit', 'address']] + [[r['state'], r['law'], r['kind'], r['limit_in_plain_words'], r['address']] for r in LAWS],
         '2_states_that_repealed_it.tsv': [['state', 'year', 'act', 'address']] + [[r['state'], r['year'], r['act'], r['address']] for r in GONE],
         '3_numbers.tsv': [['what', 'value'], ['amount of the judgment, dollars', f'{amount():.2f}'], ['states with the law, at least', len(LAWS)], ['of them, written as a crime', len(crimes())], ['states that repealed it, at least', len(GONE)]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {r["state"]} | [{r["law"]}]({r["address"]}) | {"a crime" if r["kind"] == "crime" else "a duty"} | {r["limit_in_plain_words"]} |' for r in LAWS] + [f'| {r["state"]} | {r["year"]} | [{r["act"]}]({r["address"]}) |' for r in GONE]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('every row of the two tables is on the page', [r for r in page_rows() if r not in page.splitlines()], [])
    ok('amount of the judgment', amount(), 92943.41)
    ok('states with the law', len(set(states())), 13)
    ok('written as a crime', crimes(), ['Kentucky', 'Massachusetts', 'Ohio', 'Rhode Island'])
    ok('repealed', [(r['state'], r['year']) for r in GONE], [('Iowa', '2015'), ('Montana', '2021'), ('North Carolina', '2025')])
    ok('no state on both lists', set(states()) & {r['state'] for r in GONE}, set())
    ok('the numbers in bold on the page', all(x in page for x in ('$92,943.41', 'At least 13 states', 'at least 12 others')))
    ok('the judgment was affirmed', WORDS[7]['exact_words'], 'Judgment affirmed.')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
