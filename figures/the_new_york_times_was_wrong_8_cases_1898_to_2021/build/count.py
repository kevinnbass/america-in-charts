#!/usr/bin/env python3
"""Eight cases: makes tables/cases.tsv and tables/numbers.tsv from sources/passages.tsv and tests the sums.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit has changed
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages')
CASES = [('1898', 'Issue number 15,000', 'It was 14,500'),
         ('1911', 'Canals built on Mars', 'No Martians'),
         ('1924', 'Prison tamed Hitler', 'Dictator in 1933'),
         ('1945', 'Atom bombs: "blast, and not radiation"', 'Radiation: 15 to 20% of deaths'),
         ('1957', '"Virtually no danger" from fallout', '31,175 downwind claims approved'),
         ('1964', '38 watched a murder', 'No evidence of 38'),
         ('1992', 'The slang of grunge', 'Made up by phone'),
         ('2021', '900,000 children hospitalized', 'More than 63,000')]
def num(case, pat):
    t = ' '.join(p['exact_words'] for p in PAS if p['case'] == case); m = re.search(pat, t); assert m, (case, pat)
    return [float(x.replace(',', '')) for x in m.groups()]
def numbers():
    a, b = num('1898', r'issue number, ([\d,]+), and got ([\d,]+\d)'); c, d = num('1898', r'from ([\d,]+) to ([\d,]+\d)')
    hood, = num('1957', r'equivalent to ([\d,]+) tons'); hiro, = num('1957', r'yields of (\d+) kt'); cl = num('1957', r'Downwinder ([\d,]+) ([\d,]+) ([\d,]+) ([\d,]+)')
    lo, hi = num('1945', r'(\d+) to (\d+) percent'); k, o = num('2021', r'more than ([\d,]+) from .*?not ([\d,]+) since')
    return [('issues skipped by the mistake of 1898', b - (a + 1)), ('issue number on December 31, 1999', c), ('issue number on January 1, 2000', d),
            ('step back, with the new day counted', c + 1 - d), ('years with the wrong number', round((date(2000, 1, 1) - date(1898, 2, 7)).days / 365.25, 1)),
            ('radiation, percent of deaths, low', lo), ('radiation, percent of deaths, high', hi), ('Hood test, July 5, 1957, kilotons', hood / 1000), ('Hiroshima bomb, kilotons', hiro),
            ('Hood test as a multiple of the Hiroshima bomb', round(hood / 1000 / hiro, 2)), ('downwind claims pending', cl[0]), ('downwind claims approved', cl[1]), ('downwind claims denied', cl[2]), ('downwind claims in all', cl[3]),
            ('children hospitalized, as first printed', o), ('children hospitalized, as corrected', k), ('days from the cabinet of January 31, 1933 to the one-party law', (date(1933, 7, 14) - date(1933, 1, 31)).days)]
def tables():
    c = 'year\twhat_it_printed\twhat_was_true\tsources\n' + ''.join(f"{y}\t{p}\t{t}\t{' ; '.join(dict.fromkeys(SRC[q['source_key']]['address'] for q in PAS if q['case'] == y))}\n" for y, p, t in CASES)
    return {'cases': c, 'numbers': 'what\tnumber\n' + ''.join(f'{w}\t{v:g}\n' if v < 1e5 else f'{w}\t{v:.0f}\n' for w, v in numbers())}
def check():
    bad = 0; n = dict(numbers()); want = {'issues skipped by the mistake of 1898': 500, 'step back, with the new day counted': 500, 'years with the wrong number': 101.9, 'Hood test as a multiple of the Hiroshima bomb': 4.93,
        'downwind claims approved': 31175, 'children hospitalized, as corrected': 63000, 'children hospitalized, as first printed': 900000, 'radiation, percent of deaths, low': 15, 'radiation, percent of deaths, high': 20,
        'days from the cabinet of January 31, 1933 to the one-party law': 164}
    for k, v in want.items(): print('OK ' if n[k] == v else 'BAD', k, n[k]); bad += n[k] != v
    s = n['downwind claims pending'] + n['downwind claims approved'] + n['downwind claims denied'] == n['downwind claims in all']; print('OK ' if s else 'BAD', 'claims add up'); bad += not s
    for k, t in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: s = f.read() == t
        print('OK ' if s else 'BAD', f'tables/{k}.tsv'); bad += not s
    print('ALL OK' if not bad else f'{bad} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for k, t in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
