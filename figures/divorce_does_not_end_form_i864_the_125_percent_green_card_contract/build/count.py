#!/usr/bin/env python3
"""Form I-864 after a divorce: makes the tables from sources/ and checks the numbers and words of the page and the cards.
  python3 build/count.py           writes tables/*.tsv, then checks
  python3 build/count.py --check   writes nothing; counts again; exit 1 when one digit or word has changed
  python3 build/count.py --check form=FILE court=FILE law=FILE ...   also looks up each passage in a text that you saved yourself
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); POV = tsv('sources/poverty_guidelines_2026')
STATES48 = '48 contiguous states and D.C.'
def words(n): return next(p['exact_words'] for p in PAS if p['order'] == str(n))
def p125(v): return (int(v) * 125 + 50) // 100          # dollars, half a dollar goes up, as in the office's own table
def income(area, n): return next(p125(r['hhs_100_percent']) for r in POV if r['area'] == area and r['household'] == str(n))
def tables():
    T = {'1_income_by_household_2026': [['area', 'people_in_the_household', 'poverty_guideline', 'times_1.25', 'printed_by_the_immigration_office']] + [[r['area'], r['household'], r['hhs_100_percent'], p125(r['hhs_100_percent']), r['uscis_125_percent']] for r in POV],
         '2_what_the_papers_say': [['about', 'exact_words', 'source', 'place', 'address']] + [[p['what_it_is_about'], p['exact_words'], SRC[p['source_key']]['source'], p['place'], SRC[p['source_key']]['address']] for p in PAS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\xa0': ' '})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, t in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok(f'table {k}', f.read() == t)
    both = [r for r in POV if r['uscis_125_percent'].isdigit()]
    ok('rows that both offices print', len(both), 21); ok('same 100 percent in both', all(r['hhs_100_percent'] == r['uscis_100_percent'] for r in both)); ok('same 125 percent', all(p125(r['hhs_100_percent']) == int(r['uscis_125_percent']) for r in both))
    for a, n, v in ((STATES48, 1, 19950), (STATES48, 2, 27050), ('Alaska', 1, 24938), ('Hawaii', 1, 22950)): ok(f'125 percent, {n} in the household, {a}', income(a, n), v)
    ok('passages', len(PAS), 21); ok('the sentence on divorce', words(11), 'Divorce does not terminate your obligations under Form I-864.')
    ok('the survey', words(18).startswith('Officials from only two states reported')); ok('the work of a spouse', 'remains married to such spouse' in words(14))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = plain(f.read())
    for v in ('$19,950', '$27,050', '$24,938', '$22,950'): ok(f'{v} is on the page', v in page)
    for n in (2, 11, 14, 16, 18): ok(f'passage {n} is on the page', plain(words(n)) in page)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}: passage {q["order"]} is in the saved text', plain(q['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for k, t in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
