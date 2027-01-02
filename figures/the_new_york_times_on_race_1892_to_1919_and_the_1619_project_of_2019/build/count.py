#!/usr/bin/env python3
"""Makes tables/cases.tsv and tables/numbers.tsv from sources/passages.tsv.
  python3 build/count.py                 writes the tables, then tests
  python3 build/count.py --check         writes nothing; exit 1 when something has changed
  python3 build/count.py --check KEY=FILE   also looks up the passages of a source in a text that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = tsv('sources/passages'); SRC = {r['key']: r for r in tsv('sources')}
def find(key, part):
    hit = [p['exact_words'] for p in PAS if p['source_key'] == key and part in p['exact_words']]
    if len(hit) != 1: sys.exit(f'BAD: {key} has {len(hit)} passages with "{part}"')
    return part
CASES = [  # day, kind of text, the Times's words, its source, what had happened, its source
 ('1892-03-10', 'news report, page 1', find('scan1892', 'the ambushing and shooting down'), 'scan1892', 'A mob took three Black grocers out of a Memphis jail and shot them dead without a trial', 'eji1892'),
 ('1894-08-02', 'editorial, page 4', find('thinkprogress', 'a slanderous and nasty-minded mulattress'), 'thinkprogress', 'Ida B. Wells had exposed lynchings, and a committee against lynching was formed in Britain', 'thinkprogress'),
 ('1898-11-11', 'news report', find('times1898', 'changed legally'), 'times1898', 'A white mob in Wilmington killed as many as sixty people and held officials at gunpoint until they resigned', 'neh'),
 ('1906-09-11', 'editorial column', find('times1906', 'it is absurd to make moan over the imagined humiliation and degradation he is suffering'), 'times1906', 'The Bronx Zoo had put Ota Benga on show in its Monkey House. He took his own life a decade later', 'wcs'),
 ('1919-07-23', 'editorial', find('cygan', 'admitted the superiority of the white race'), 'cygan', 'The Times was writing of Black people in Washington before the First World War', 'cygan'),
 ('1919-10-06', 'headline of a news report', find('stuyspec', 'Planned Massacre of Whites Today'), 'stuyspec', '200 or more Black people had been killed in a massacre in Arkansas. Twelve Black men were sentenced to death, and none was executed', 'eji1919')]
def cases():
    return '\n'.join(['\t'.join(r) for r in [('day', 'kind_of_text', 'words_of_the_times', 'source_of_the_words', 'what_had_happened', 'source_of_what_had_happened')] + CASES]) + '\n'
def num(key, part, rx): return re.search(rx, next(p['exact_words'] for p in PAS if p['source_key'] == key and part in p['exact_words'])).group(1).replace(',', '')
def months(a, b): return (b.year - a.year) * 12 + b.month - a.month - (b.day < a.day)
def numbers():
    died, obit, project = date(1931, 3, 25), date(2018, 3, 8), date(2019, 8, 14)
    return [('extra copies of the 1619 Project, more than', num('pbs', 'additional copies', r'([\d,]{7})')),
            ('schools that got copies, over', num('heritage', 'received copies', r'over (\d+)')),
            ('dead in Wilmington, as many as', {'sixty': '60'}[num('dncr', 'as many as', r'as many as (\w+)')]),
            ('dead in Arkansas, or more', num('eji1919', 'historians estimate', r'(\d+) or more')),
            ('sentenced to death in Arkansas', num('eji1919', 'sentenced to death', r'but (\d+) Black')),
            ('years from the death of Wells to her obituary in the Times, whole years', str(months(died, obit) // 12)),
            ('months from the obituary to the 1619 Project, whole months', str(months(obit, project)))]
def nums(): return 'what\tnumber\n' + ''.join(f'{a}\t{b}\n' for a, b in numbers())
WANT = ['200000', '500', '60', '200', '12', '86', '17']
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got if got != True else ''); got == want or bad.append(what)
    for n, t in (('cases', cases()), ('numbers', nums())):
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('numbers', [b for _, b in numbers()], WANT); ok('cases', len(CASES), 6)
    ok('every source of a passage is listed', all(p['source_key'] in SRC for p in PAS), True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}: {q["exact_words"][:60]}', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in (('cases', cases()), ('numbers', nums())):
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
