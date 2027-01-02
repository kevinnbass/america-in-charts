#!/usr/bin/env python3
"""Writes the two tables from sources/passages.tsv and tests the numbers of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit has changed
  python3 build/count.py --check mi=FILE ca=FILE ...   also looks up each passage in a text that you saved yourself (keys: sources.tsv)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages')
def words(n): return next(p['exact_words'] for p in PAS if p['no'] == str(n))
def number(n): return next(p['number'] for p in PAS if p['no'] == str(n))
SIX = [('Michigan', '1931, shown January 1, 2027', 'A man who seduces an unmarried woman', 'Felony: up to 5 years in prison or a fine of up to $2,500', 'mi', 1), ('California', '1996', 'A boy of 15, seduced by a woman of 34', 'Liable for child support; the order to pay was left for later', 'ca', 6),
       ('Kansas', '2008', 'A father who was told a lie about an abortion', 'The adoption stands, 4 to 3', 'ks', 11), ('Florida', '2026', 'A father who is not married to the mother', 'Having had sex counts as having been warned', 'fl', 20),
       ('Spain', '2008', 'A man who hits his wife, a wife who hits her husband', 'Prison from 6 months for him, from 3 months for her, each up to 1 year; or community service', 'es', 22), ('Russia', '2017 and 2026', 'Offenders who get life in prison', 'Only men who were 18 or older at the crime and under 65 at the verdict; no violation, 10 to 7', 'eu', 30)]
def tables():
    a = [['where', 'year', 'who', 'what the law or the court did', 'exact_words', 'source', 'address']] + [[*r[:4], words(r[5]), SRC[r[4]]['source'], SRC[r[4]]['address']] for r in SIX]
    b = [['no', 'number', 'what_it_shows', 'exact_words', 'place', 'source']] + [[p['no'], p['number'], p['what_it_shows'], p['exact_words'], p['place'], SRC[p['source_key']]['source']] for p in PAS if p['number']]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('1_six_laws_and_rulings', a), ('2_every_number_and_its_words', b))}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2011': '-', '\u00a0': ' '})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t)
    ok('passages', len(PAS), 36); digits = lambda n: re.findall(r'\d[\d,]*', words(n))
    ok('Michigan: 5 years, 2,500 dollars', digits(1), ['5', '2,500']); ok('California: 34 and 15', digits(4), ['34', '15']); ok('Kansas: six months', '6 months old' in words(16))
    ok('Spain: six months against three', 'seis meses a un año frente al de tres meses a un año' in words(22)); ok('Strasbourg: ten to seven', 'ten votes to seven' in words(30)); ok('numbers as written', [number(n) for n in (4, 16, 30, 33)], ['34 and 15', '6 months', '10 to 7', '1,802'])
    for k, path in files:
        with open(path, encoding='utf-8') as f: t = plain(f.read())
        for p in PAS:
            if p['source_key'] == k: ok(f'{k}: passage {p["no"]} stands in the saved text', plain(p['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
