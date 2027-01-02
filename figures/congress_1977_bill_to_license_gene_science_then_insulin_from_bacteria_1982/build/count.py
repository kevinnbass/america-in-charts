#!/usr/bin/env python3
"""The gene bill of 1977 and insulin from bacteria: makes the four tables from sources/ and tests every number of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); DAT = tsv('sources/dates'); NUM = tsv('sources/numbers')
def words(about): return next(p['exact_words'] for p in PAS if p['about'] == about)
def num(start): return next(int(r['number']) for r in NUM if r['what'].startswith(start))
def month(s): return int(s[:4]) * 12 + int(s[5:])
def apart(a, b): return month(b) - month(a)
def tables():
    out = {}; s = lambda k: SRC[k]['what_it_is']
    out['1_who_said_what'] = [['order', 'who', 'about', 'exact_words', 'source', 'address']] + [[p['order'], p['who'], p['about'], p['exact_words'], s(p['source_key']), SRC[p['source_key']]['address']] for p in PAS]
    out['2_time_line'] = [['month', 'what', 'months_since_the_letter_of_1974', 'source']] + [[d['month'], d['what'], str(apart(DAT[0]['month'], d['month'])), s(d['source_key'])] for d in DAT]
    a, g, p = num('animals'), num('pounds of glands'), num('patients')
    out['3_animals_for_one_patient'] = [['what', 'number', 'source']] + [[r['what'], r['number'], s(r['source_key'])] for r in NUM[:3]] + [['animals for one patient and year', f'{a / p:.1f}', 'division'], ['pounds of glands for one patient and year', f'{g / p:.1f}', 'division']]
    out['4_other_numbers'] = [['what', 'number', 'source']] + [[r['what'], r['number'], s(r['source_key'])] for r in NUM[3:]]
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in out.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok('table ' + k, f.read() == v, True)
    ok('animals and patients', (num('animals'), num('patients')), (23500, 750)); ok('animals for one patient and year, rounded', round(num('animals') / num('patients')), 31)
    ok('pounds of glands', num('pounds of glands'), 8000); ok('signers of the letter of 1974: one, three named and seven others', 1 + 3 + 7, num('signers'))
    ok('the months', [d['month'] for d in DAT], ['1974-07', '1975-02', '1976-06', '1976-07', '1977-02', '1977-04', '1977-09', '1978-09', '1982-10'])
    ok('years from the letter to insulin from bacteria', apart(DAT[0]['month'], DAT[7]['month']) // 12, 4); ok('years from the stop in Cambridge to the approval', apart(DAT[3]['month'], DAT[8]['month']) // 12, 6)
    ok('the penalty', '$5,000' in words('the penalty') and num('most dollars') == 5000 and words('each day counts').startswith('Each day a violation'), True)
    ok('the bill', words('the ban without a license'), 'no person may possess or engage in the production of recombinant DNA unless'); ok('years in prison, years of life of the bill', (num('most years'), num('years until')), (1, 5))
    ok('750 patients', str(num('patients')) + ' patients' in words('glands'), True); ok('the day of the approval', words('the approval').startswith('On October 28, 1982, after only 5 months') and num('months of FDA') == 5, True)
    ok('studies', num('studies'), 250); ok('Americans who took insulin in 2019, million', round(num('Americans') / 1000, 1), 7.5); ok('members of the House', num('members'), 10)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check())
