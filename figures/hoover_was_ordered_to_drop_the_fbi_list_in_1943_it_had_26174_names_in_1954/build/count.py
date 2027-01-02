#!/usr/bin/env python3
"""The FBI's list, 1943 to 1963: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with what the page says; exit 1 on any difference"""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
N = {q['key']: q for q in tsv('numbers.tsv')}
V = {k: int(q['number']) for k, q in N.items()}
SIZES = [q for k, q in N.items() if k.startswith('idx_')]
GROUPS = ['cp_1950', 'swp_1950', 'isl_1950', 'pr_1950', 'ill_1950', 'rwl_1950', 'pp_1950']
BORN = ['born_1950', 'naturalized_1950', 'aliens_1950', 'unknown_1950']
def share(a, b): return f'{100 * V[a] / V[b]:.1f}'
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    who = lambda keys: [[N[k]['what'], V[k], share(k, 'idx_1950')] for k in keys]
    return {'1_size_of_the_security_index.tsv': text([['when', 'names', 'printed_page', 'what']] + [[q['when'], q['number'], q['page'], q['what']] for q in SIZES]),
            '2_who_was_on_it_july_1950.tsv': text([['group', 'names', 'percent']] + who(GROUPS) + [['all', V['idx_1950'], '100.0']]),
            '3_citizens_july_1950.tsv': text([['status', 'names', 'percent']] + who(BORN) + [['all', V['idx_1950'], '100.0']])}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('the sizes, in order', [V[q['key']] for q in SIZES], [10763, 11930, 13901, 15390, 19577, 26174, 12870, 11982, 11165, 10519])
    ok('the highest number', max(SIZES, key=lambda q: int(q['number']))['when'], 'end of 1954')
    ok('groups of 1950 add up', sum(V[k] for k in GROUPS), V['idx_1950']); ok('citizens and others of 1950 add up', sum(V[k] for k in BORN), V['idx_1950'])
    ok('Communist Party, percent of 1950', share('cp_1950', 'idx_1950'), '96.3'); ok('native born, percent of 1950', share('born_1950', 'idx_1950'), '77.6')
    ok('priority arrests, percent of 1954', share('priority_1954', 'idx_1954'), '42.2')
    ok('1954 against 1946 and 1950', [f"{V['idx_1954'] / V[k]:.1f}" for k in ('idx_1946', 'idx_1950')], ['2.4', '2.2'])
    said = {q['page']: '' for q in tsv('passages.tsv')}
    for q in tsv('passages.tsv'): said[q['page']] += ' ' + q['words']
    ok('numbers inside the quoted sentences', all(f'{V[k]:,}' in said[N[k]['page']] for k in ('idx_1954', 'priority_1954', 'idx_1958', 'idx_1959', 'idx_1962', 'idx_1963')))
    ok('the words on the card', all(w in said[p] for p, w in (('420', 'inherently unreliable'), ('420', 'list of citizens'), ('421', 'changed its name from Custodial Detention List to Security Index'))))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
