#!/usr/bin/env python3
"""The VA's 90 days, the law's 180 and the days between: makes tables/ from sources/passages.tsv.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check report=FILE law=FILE notice2024=FILE   also looks up each passage in a text that you saved yourself (pdftotext FILE)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = {int(r['order']): r for r in tsv('sources/passages')}
def words(n): return PAS[n]['exact_words']
def num(n, rx): return int(re.search(rx, words(n)).group(1).replace(',', ''))
def day(n, rx=r'([A-Z][a-z]+ \d{1,2}, \d{4})'): return datetime.strptime(re.search(rx, words(n)).group(1), '%B %d, %Y').date()
CLAIMS = num(9, r'about ([\d,]+) claims'); MILLION = num(9, r'\$(\d+) million'); OLD = num(9, r'the (\d+)-day time limit'); NEW = num(1, r'not later than (\d+) days')
LAW, SWITCH, STILL = day(9), day(8), day(12); NOTICE = date.fromisoformat(PAS[5]['date'])
TOOK, OPEN, TO_NOTICE = (SWITCH - LAW).days, (STILL - LAW).days, (NOTICE - LAW).days
def tables():
    a = [['what', 'number', 'unit', 'source', 'page']]
    s = lambda n: [SRC[PAS[n]['source_key']]['source'], PAS[n]['page']]
    a += [['Claims denied for missing the 90-day limit after the law changed', f'about {CLAIMS}', 'claims', *s(9)], ['Charges billed on those claims', f'over {MILLION} million', 'dollars', *s(9)],
          ['Limit in the VA rule of 2001', OLD, 'days', *s(3)], ['Limit in the law of December 29, 2022, for hospitals and others', NEW, 'days', *s(1)]]
    b = [['from', 'to', 'days', 'what_happened_on_the_second_date'], [LAW, NOTICE, TO_NOTICE, 'A VA notice still gives the limit as 90 days'], [LAW, SWITCH, TOOK, 'Claims staff begin to use either 90 or 180 days'], [LAW, STILL, OPEN, 'The VA rule still says 90 days']]
    c = [['date', 'who', 'exact_words', 'source', 'page', 'address']] + [[r['date'], r['who'], r['exact_words'], SRC[r['source_key']]['source'], r['page'], SRC[r['source_key']]['address']] for r in PAS.values()]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_claims_and_limits', a), ('2_days_since_the_law', b), ('3_who_wrote_what', c))}
def plain(s):
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-', '\u2011': '-', '\xa0': ' '}))
    return re.sub(r'\s+', '', s).replace('-', '')
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, '' if got is True else got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('claims', CLAIMS, 78000); ok('millions billed', MILLION, 373); ok('the old limit', OLD, 90); ok('the law', NEW, 180); ok('the law\'s day', str(LAW), '2022-12-29')
    ok('the old limit in the notice of 2024', num(5, r'within (\d+) days'), OLD); ok('the two 180s agree', num(9, r'to (\d+) days'), NEW); ok('the page of the memorandum has the same count', num(16, r'about ([\d,]+) third'), CLAIMS)
    ok('days to the notice', TO_NOTICE, 602); ok('days to the switch', TOOK, 1007); ok('days the rule stood unchanged', OPEN, 1225)
    with open(f'{ROOT}/sources/public_law_117_328_section_142.txt', encoding='utf-8') as f: law = plain(f.read())
    for n in (1, 2): ok(f'passage {n} is in the law', plain(words(n)) in law, True)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for n, r in PAS.items():
            if r['source_key'] == k: ok(f'{k}: passage {n} is in the saved text', plain(r['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
