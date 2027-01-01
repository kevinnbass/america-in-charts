#!/usr/bin/env python3
"""The IRS guide on income, Publication 525: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --pdf DIR also finds the sentences in the official PDFs, saved in DIR as 1995.pdf to 2025.pdf (needs pdftotext)"""
import csv, hashlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ED, PA = read('editions.tsv'), {r['key']: r for r in read('passages.tsv')}
NOW = PA['stolen']['words']
def kind(r): return 'own entry' if r['heading'] == 'Stolen property' and r['sentence'].startswith('If you steal property, you must report its ') else 'example under Illegal income' if 'stolen or embezzled funds, must be included' in r['sentence'] else 'none'
def same(s): return re.sub(',', '', s.replace('fair market value', 'FMV'))
OWN = [int(r['edition_for']) for r in ED if kind(r) == 'own entry']; EX = [int(r['edition_for']) for r in ED if kind(r).startswith('example')]
def tables():
    T = {'1_stolen_property_in_every_edition_1995_2025.tsv': [['edition_for', 'page', 'where', 'same_words_as_2025', 'sentence']] + [[r['edition_for'], r['page'], kind(r), 'yes' if r['sentence'] == NOW else 'yes, but for a comma or the abbreviation FMV' if same(r['sentence']) == same(NOW) else 'no', r['sentence']] for r in ED],
         '2_what_the_guide_for_2025_says.tsv': [['heading', 'page', 'words']] + [[r['heading'], r['page'], r['words']] for r in PA.values() if r['source'].startswith('Publication')]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def check(pdf=None):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('editions, every year', [int(r['edition_for']) for r in ED], list(range(1995, 2026)))
    ok('editions with an entry of its own', (len(OWN), OWN), (22, list(range(2004, 2026))))
    ok('editions with the older example', (len(EX), EX), (9, list(range(1995, 2004))))
    ok('the 22 entries differ only in commas and the abbreviation', len({same(r['sentence']) for r in ED if kind(r) == 'own entry'}), 1)
    ok('exactly the words of 2025', [int(r['edition_for']) for r in ED if r['sentence'] == NOW], [2022, 2023, 2024, 2025])
    ok('pages in the table of the page', re.findall(r'^\| (\d{4}) \| ([\d-]+) \|', page, re.M), [(r['edition_for'], r['page']) for r in ED])
    ok('passages on the page, word for word', [k for k, r in PA.items() if r['words'].rstrip('.') not in page], [])
    if pdf:
        flat = lambda s: re.sub(r'[\s\u00ad-]|(?:Publication525\(2020\))?Page35', '', re.sub(r'\s', '', s.replace('\u2019', "'").replace('\u2013', '')))
        for r in ED:
            p = os.path.join(pdf, r['edition_for'] + '.pdf')
            with open(p, 'rb') as f: h = hashlib.sha256(f.read()).hexdigest()
            a, z = (r['page'].split('-') * 2)[:2]; t = subprocess.check_output(['pdftotext', '-q', '-f', a, '-l', z, p, '-']).decode()
            ok(r['edition_for'] + ': official file, sentence in it', (h == r['sha256_of_the_pdf'], flat(r['sentence']) in flat(t)), (True, True))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--pdf' in sys.argv: sys.exit(check(sys.argv[sys.argv.index('--pdf') + 1]))
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
