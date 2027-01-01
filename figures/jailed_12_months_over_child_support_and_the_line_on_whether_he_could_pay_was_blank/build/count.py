#!/usr/bin/env python3
"""Jail over child support: makes the tables from sources/passages.tsv and tests the numbers of the post.
  python3 build/count.py                      writes the tables, then tests
  python3 build/count.py --check              writes nothing; exit 1 when something has changed
  python3 build/count.py --check turner=FILE  also looks up each passage in a text that you saved yourself (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages')
def words(about, n=0): return [p for p in PAS if p['about'] == about][n]['exact_words']
def num(pattern, about, n=0): return float(re.search(pattern, words(about, n)).group(1).replace(',', ''))
HEARING, DECIDED = date(2008, 1, 3), date(2011, 6, 20)
def numbers():
    return [
        ('Behind on child support at the hearing of January 3, 2008, dollars', f"{num(r'[$]([0-9,.]+) behind', 'hearing'):.2f}", 'turner', '437'),
        ('Months in jail ordered', {'twelve': '12'}[re.search(r'to (\w+) months', words('hearing', 3)).group(1)], 'turner', '437'),
        ('Months served', f"{num(r'([0-9]+)-month', 'served'):.0f}", 'turner', '439'),
        ('Days from the hearing to the decision of the Supreme Court', str((DECIDED - HEARING).days), 'turner', '431 and 436-437'),
        ('Percent of child support arrears owed by parents with reported income of $10,000 a year or less, or none (study of 2007)', f"{num(r'([0-9]+)%', 'seventy'):.0f}", 'turner', '445'),
        ('Percent of fathers with child support debt in one study who were jailed for it (2018)', f"{num(r'([0-9]+)%', 'jailed'):.0f}", 'ut', 'web page'),
        ('One father in so many', f"{100 / num(r'([0-9]+)%', 'jailed'):.0f}", 'ut', 'web page'),
        ('Safeguards named by the Supreme Court', str(sum(p['about'].startswith('safeguard_') for p in PAS)), 'turner', '447-448')]
def tables():
    a = 'what\tnumber\tsource\tpage\n' + ''.join('\t'.join(r) + '\n' for r in numbers())
    b = 'about\texact_words\tsource\tpage\taddress\n' + ''.join('\t'.join((p['about'], p['exact_words'], p['source'], p['page'], SRC[p['source']]['address'])) + '\n' for p in PAS)
    return {'numbers': a, 'passages_with_addresses': b}
def plain(s):
    s = re.sub('\u00ad\\s*', '', s)
    s = re.sub(r'\n[\s\d]*(TURNER v\. ROGERS|Cite as: 564 U\. S\. 431 \(2011\))[ \d]*\n\s*(Opinion of the Court|Thomas, J\., dissenting)\s*\n', '\n', s)
    return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\ufb00': 'ff', '\ufb01': 'fi', '\ufb02': 'fl', '\ufb03': 'ffi'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got if got == want else f'{got!r} wanted {want!r}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('numbers', [r[1] for r in numbers()], ['5728.76', '12', '12', '1264', '70', '14', '7', '4'])
    ok('passages', len(PAS), 35)
    ok('the line on the form', words('form'), 'Defendant (was) (was not) gainfully employed and/or (had) (did not have) the ability to make these support payments when due.')
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in PAS:
            if q['source'] == k: ok(f"{k}: passage {q['order']} stands in the saved text", plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
