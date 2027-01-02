#!/usr/bin/env python3
"""Counts the two votes and sets the amounts side by side: tables/ out of sources/.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; AM = tsv('sources/amounts'); QUO = tsv('sources/quotations')
HOUSE = tsv('sources/house_roll_call_305'); SENATE = tsv('sources/senate_recorded_votes_2026')
def dollars(case, what): return float(next(r['dollars'] for r in AM if r['case'].startswith(case) and r['what'] == what))
def house(v): return sum(r['vote'] == v for r in HOUSE)
def senate(bill): return sum(r['issue'] == bill for r in SENATE)
def tables():
    a = [['case', 'what', 'dollars', 'how_exact', 'source', 'address']] + [[r['case'], r['what'], r['dollars'], r['exact'], SRC[r['source_key']]['source'], SRC[r['source_key']]['address']] for r in AM]
    v = [['what', 'number'], ['House, September 15, 2026: yes', house('Yea')], ['House: no', house('Nay')], ['House: did not vote', house('Not Voting')],
         ['Senate: recorded votes in 2026, all subjects', len(SENATE)], ['Senate: recorded votes on H.R. 9500', senate('H.R. 9500')],
         ['Senate: recorded votes on H.R. 2347, another tax bill of the House, as a control', senate('H.R. 2347')]]
    q = [['who', 'what_it_is_about', 'exact_words', 'source', 'address']] + [[r['who'], r['what_it_is_about'], r['exact_words'], SRC[r['source_key']]['source'], SRC[r['source_key']]['address']] for r in QUO]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('amounts', a), ('votes', v), ('quotations', q))}
def check():
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('House yes, no, not voting', (house('Yea'), house('Nay'), house('Not Voting')), (408, 17, 8))
    ok('Senate votes on H.R. 9500', senate('H.R. 9500'), 0); ok('control: H.R. 2347 is found', senate('H.R. 2347') > 0, True)
    ok('the woman: lost, billed', (dollars('woman', 'lost to the thief'), dollars('woman', 'taxes and penalties')), (600000, 225000))
    ok('the couple: tax for 2017, paid', round(410841 + 758.14, 2), dollars('couple', 'income tax for 2017, paid'))
    ok('the couple: more than half of the retirement money went to the daughter', dollars('couple', 'handed to the daughter in 2017 out of the retirement account, at least') / dollars('couple', 'taken out of the retirement account in 2017') > .5, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
