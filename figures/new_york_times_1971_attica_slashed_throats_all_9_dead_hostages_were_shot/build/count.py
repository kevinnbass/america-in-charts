#!/usr/bin/env python3
"""Attica, September 1971: makes the four tables from the files in sources/ and tests every number of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); LST = tsv('sources/state_list_entries'); CNT = tsv('sources/counts'); PAY = tsv('sources/payments')
def words(n): return next(p['exact_words'] for p in PAS if p['order'] == str(n))
def says_shot(t): return 'shot' in t or 'gun' in t
def tables():
    out = {}
    a = [['order', 'date', 'who', 'about', 'exact_words', 'source', 'address']]
    a += [[p['order'], SRC[p['source_key']]['date'], p['who'], p['about'], p['exact_words'], SRC[p['source_key']]['what_it_is'], SRC[p['source_key']]['address']] for p in PAS]
    out['1_who_said_what'] = a
    n = [int(c['number']) for c in CNT]
    out['2_the_dead'] = [['what', 'number', 'source']] + [[c['what'], c['number'], SRC[c['source_key']]['what_it_is']] for c in CNT] + [['killed by the gunfire of September 13 together', str(n[0] + n[1]), 'sum'], ['prison employees together', str(n[0] + n[2]), 'sum'], ['prisoners together', str(n[1] + n[3]), 'sum'], ['all dead', str(sum(n)), 'sum']]
    out['3_what_the_state_list_says'] = [['date_of_death', 'job', 'what_the_list_says', 'says_that_he_was_shot']] + [[r['date_of_death'], r['job'], r['what_the_list_says'], 'yes' if says_shot(r['what_the_list_says']) else 'no'] for r in LST]
    out['4_what_the_state_agreed_to_pay'] = [['year', 'to_whom', 'dollars_of_that_year', 'source']] + [[p['year'], p['to_whom'], p['dollars_of_that_year'], SRC[p['source_key']]['what_it_is']] for p in PAY]
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok('table ' + k, f.read() == v, True)
    n = [int(c['number']) for c in CNT]
    ok('hostages and prisoners killed by the gunfire', (n[0], n[1], n[0] + n[1]), (10, 29, 39)); ok('all dead', sum(n), 43)
    ok('employees and prisoners as the Associated Press counts them', f'{n[0] + n[2]} staff and {n[1] + n[3]} inmates' in words(21), True)
    h = [r for r in LST if r['date_of_death'] == '1971-09-13']
    ok('hostages of September 13 on the state list', len(h), 9); ok('of them: the list says that they were shot', sum(says_shot(r['what_the_list_says']) for r in h), 0)
    ok('one sentence for all nine', len({r['what_the_list_says'] for r in h}), 1)
    ok('the two guards of 1916 and 1941: the list says shot', sum(says_shot(r['what_the_list_says']) for r in LST[:2]), 2)
    ok('the Times, September 14', words(2).startswith('Prisoners slashed the throats of utterly helpless, unarmed guards'), True)
    ok('the medical examiner', words(7), 'All eight cases died of gunshot wounds. There was no evidence of slashed throats.')
    ok('minutes and pellets', 'from 4 to 12 minutes' in words(18) and '3,000 lethal pellets' in words(18), True)
    ok('years from the raid to the ruling', int(SRC['court_1983']['date'][:4]) - 1971, 12)
    ok('payments', [(p['year'], int(p['dollars_of_that_year'])) for p in PAY], [('2000', 8000000), ('2000', 4000000), ('2005', 12000000)])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check())
