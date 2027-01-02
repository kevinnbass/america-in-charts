#!/usr/bin/env python3
"""Makes tables/*.tsv from sources/ and tests every number and quotation of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check hb1289=FILE cdc=FILE ...   also looks up each passage in a text that you saved yourself
Python 3, standard library only."""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = {r['key']: r for r in tsv('sources/passages')}; DEF = tsv('sources/definitions'); SUR = tsv('sources/survey_rows')
def words(k): return PAS[k]['exact_words']
def one_in(r): return round(100 / float(r['percent']), 1)
def lines(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    d = [['text', 'stood_from', 'stood_until', 'words_on_the_victim', 'whole_passage', 'what_an_attack_on_a_man_was', 'address']]
    d += [[r['text'], r['stood_from'], r['stood_until'], r['words_on_the_victim'], words(r['passage_key']), r['what_an_attack_on_a_man_was'], SRC[PAS[r['passage_key']]['source_key']]['address']] for r in DEF]
    s = [['who', 'measure', 'percent', 'range_low', 'range_high', 'estimated_number', 'one_in', 'table_in_the_report']]
    s += [[r['who'], r['measure'], r['percent'], r['low'], r['high'], r['number'], one_in(r), r['table']] for r in SUR]
    p = [['exact_words', 'source', 'place', 'address']] + [[r['exact_words'], SRC[r['source_key']]['source'], r['place'], SRC[r['source_key']]['address']] for r in PAS.values()]
    return {'definitions': lines(d), 'survey': lines(s), 'passages': lines(p)}
def plain(s): return ''.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    m = SUR[2]; ok('men made to penetrate', m['number'], '12604000'); ok('percent', m['percent'], '10.7'); ok('one in', one_in(m), 9.3)
    ok('women raped', SUR[0]['number'], '33466000'); ok('men raped, as the report defines it', SUR[1]['number'], '4471000')
    for r in DEF: ok(f"{r['text']}: the words stand in the passage", r['words_on_the_victim'] in words(r['passage_key']), True)
    ok('the new definition has no female in it', 'female' in words('fbi_new'), False)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for r in PAS.values():
            if r['source_key'] == k: ok(f"{k}: {r['key']} is in the saved text", plain(r['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
