#!/usr/bin/env python3
"""Makes the three tables of this page from sources/ and tests the numbers of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, json, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def js(n):
    with open(f'{ROOT}/sources/{n}.json', encoding='utf-8') as f: return json.load(f)
Q = {q['order']: q for q in tsv('sources/quotations')}
def words(n): return Q[str(n)]['exact_words']
def num(n, pat): return float(re.search(pat, words(n)).group(1).replace(',', ''))
LEASE, DEED = js('city_register_lease_document')[0]['document_date'][:10], js('city_register_deed_document')[0]['document_date'][:10]
SRC = {r['file_or_key']: r for r in tsv('sources')}; RULING = SRC['ruling']['date']
CPI = {r['year']: float(r['annual_average']) for r in tsv('sources/cpi_minneapolis_fed')}
LAND, OPTION = num(10, r'\$([\d,]+)'), num(12, r'price of \$(\d+)')
YEARS, SOLD, BACK = int(num(12, r'after (\d+) years')), num(19, r'\$(\d+) million'), num(18, r'\$([\d.]+) million')
SOLD19 = SOLD * CPI['2019'] / CPI['2009']
LOTS = js('city_register_deed_lots')
def gap(a, b): return (date.fromisoformat(b) - date.fromisoformat(a)).days
def tables():
    t = {}
    t['1_timeline'] = [['date', 'what_happened', 'source_key'],
        ['1980', 'The State agency signs a memorandum of understanding on rebuilding Times Square; a general plan follows in 1984', 'ruling'],
        ['1999-10-19', 'A vice chairman of the Times writes to city and State officials and asks for the site', 'voice'],
        ['2000-06', 'Memorandum of understanding: the State would condemn the site and lease it to the Times', 'ruling'],
        ['2001-11-30', 'The State agency issues its findings for the taking (on or about that day)', 'ruling'],
        ['2001-12-06', "The State's tax office describes the terms of the deal", 'tax'],
        [LEASE, 'Date of the lease (memorandum of lease) from the State agency\'s subsidiary to The New York Times Building LLC', 'city register'],
        [RULING, 'The Appellate Division rules against the six owners; the State starts the taking in court the same day', 'ruling, taking'],
        [SRC['taking']['date'], 'The trial court denies a stay: the taking "shall proceed forthwith"', 'taking'],
        [SRC['scotus']['date'], "The U.S. Supreme Court refuses to hear the owners' case", 'scotus'],
        [DEED, f'Date of the deed for land from {len(LOTS)} lots, from the State agency to its subsidiary', 'city register'],
        ['2007', 'The tower is finished', 'rpbw'],
        ['2009-03', f'The Times Company sells 21 floors for about ${SOLD:.0f} million and rents them back', 'sec, reb'],
        ['2019-12', f'The Times Company buys them back for ${BACK:.1f} million', 'sec']]
    t['2_money'] = [['what', 'dollars_as_written', 'year', 'in_dollars_of_2019', 'who', 'source_key'],
        ['Price agreed for the land', f'{LAND:.0f}', '2001', '', 'the Times and its builder, Forest City Ratner, together', 'tax'],
        [f'Price to buy the land after {YEARS} years', f'{OPTION:.0f}', 'terms of 2001', '', 'the Times and its builder, together', 'tax'],
        ['Sale of 21 floors', f'{SOLD * 1e6:.0f}', '2009', f'{round(SOLD19) * 10**6}', 'paid to the Times Company, about', 'sec, cpi'],
        ['Purchase of the same floors', f'{BACK * 1e6:.0f}', '2019', f'{BACK * 1e6:.0f}', 'paid by the Times Company', 'sec']]
    t['3_ten_lots'] = [['borough', 'block', 'lot', 'whole_or_part', 'address_in_the_register']]
    for r in sorted(LOTS, key=lambda r: int(r['lot'])): t['3_ten_lots'].append(['Manhattan', r['block'], r['lot'], {'E': 'entire lot', 'P': 'part of the lot'}[r['partial_lot']], f"{r['street_number']} {r['street_name']}"])
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for k, v in tables().items():
        with open(f'{ROOT}/tables/{k}.tsv', encoding='utf-8') as f: ok('table ' + k, f.read() == v, True)
    ok('land price', LAND, 85560000.0); ok('price after the years', (YEARS, OPTION), (29, 10.0)); ok('lots in the deed', len(LOTS), 10)
    ok('lease before the ruling, days', gap(LEASE, RULING), 190); ok('lease before the deed, days', gap(LEASE, DEED), 635)
    ok('sale of 2009 in dollars of 2019, millions', round(SOLD19), 268); ok('purchase of 2019, millions', BACK, 245.3)
    ok('lessee', [p['name'] for p in js('city_register_lease_parties') if p['party_type'] == '2'], ['THE NEW YORK TIMES BUILDING LLC'])
    ok('one landlord', [p['name'] for p in js('city_register_lease_parties') if p['party_type'] == '1'], [p['name'] for p in js('city_register_deed_parties') if p['party_type'] == '2'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for k, v in tables().items():
            with open(f'{ROOT}/tables/{k}.tsv', 'w', encoding='utf-8') as f: f.write(v)
    sys.exit(check())
