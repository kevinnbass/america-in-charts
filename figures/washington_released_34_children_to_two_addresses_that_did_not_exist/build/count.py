#!/usr/bin/env python3
"""The recorded address: makes the tables from the passages and the printed table in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   takes every number out of the passages again, adds up the table, compares tables, page and cards; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def rows(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
PASS = {r['id']: r for r in rows('sources/passages.tsv')}; NAME = {r['file']: r['what'].split(':')[0] for r in rows('sources.tsv')}
T3 = {r['crossing']: r for r in rows('sources/table_3_as_printed.tsv')}; PORTS = [p for p in T3 if p != 'Total']; ADDR = [f'address_{i}' for i in range(1, 8)]
WORD = {'two': 2, 'one': 1, 'three': 3, 'Twenty two': 22}
def num(key, pattern):
    """the number that stands in the passage where the pattern says"""
    m = re.search(pattern, PASS[key]['passage']); assert m, (key, pattern); s = m.group(1); return WORD[s] if s in WORD else int(s.replace(',', ''))
FACTS = [  # what, number, years, passage
    ('Children released to two addresses that did not exist', num('two_addresses', r'released (\d+) UACs'), 'fiscal 2023', 'two_addresses'),
    ('Of them, with a case in immigration court', num('two_addresses', r'only (\w+) were in'), 'fiscal 2023', 'two_addresses'),
    ('Of those, later failed to appear', num('two_addresses', r'proceedings, (\w+) of whom'), 'fiscal 2023', 'two_addresses'),
    ('Children with an address that was blank, undeliverable or without an apartment number', num('bad_addresses', r'for ([\d,]+) of'), 'fiscal 2019 to 2023', 'bad_addresses'),
    ('Children transferred to the refugee office', num('bad_addresses', r'of the ([\d,]+) UACs'), 'fiscal 2019 to 2023', 'bad_addresses'),
    ('People who named one four-bedroom house in the app', num('house', r'identified (\d+) noncitizens who'), 'January 12 to August 18, 2023', 'house'),
    ('People with an appointment through the app', num('people_in_app', r'processed ([\d,]+) noncitizens'), 'January 12 to August 18, 2023', 'people_in_app'),
    ('Percent of the entries for the seven most-used addresses with the same address on the court notice', num('same_on_notice', r'that (\d+) percent'), 'the same', 'same_on_notice'),
    ('Times that one address in Maryland that did not exist was recorded in 6 months', num('maryland', r'addresses (\d+) different'), 'March 2021 to August 2022', 'maryland'),
    ('Children in the sample of files', num('sample_final', r'size of (\d+) children'), 'released in March and April 2021', 'sample_final'),
    ('Files with a warning such as a vacant house and no home study', num('vacant', r'In (\w+) of these'), 'released in March and April 2021', 'vacant'),
    ('Last day for the call after a release', num('call_due', r'30 to (\d+) days'), 'released in March and April 2021', 'call_due'),
    ('Day of the latest call in the sample', num('call_latest', r'place (\d+) days'), 'released in March and April 2021', 'call_latest'),
    ('Percent of calls made on day 38 or later', num('call_late_share', r'^(Twenty two) percent'), 'released in March and April 2021', 'call_late_share')]
def fact(key): return next(f[1] for f in FACTS if f[3] == key)
def port_sum(p): return sum(int(T3[p][a]) for a in ADDR)
def house(): return [(p, int(T3[p]['address_2'])) for p in sorted(PORTS, key=lambda p: -int(T3[p]['address_2']))]
def where(k): r = PASS[k]; return NAME[r['report']], r['printed_page']
def tables():
    a = [['what', 'number', 'years', 'report', 'page']] + [[w, n, y, *where(k)] for w, n, y, k in FACTS]
    b = [['crossing'] + ADDR + ['seven_together']] + [[p] + [T3[p][a] for a in ADDR] + [port_sum(p)] for p in PORTS] + [['all eight'] + [sum(int(T3[p][a]) for p in PORTS) for a in ADDR] + [sum(map(port_sum, PORTS))]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_what_the_reports_count.tsv', a), ('2_seven_addresses_by_crossing.tsv', b))}
def page_rows(): return [f'| {w} | {n:,} | {y} | {where(k)[0]}, page {where(k)[1]} |' for w, n, y, k in FACTS] + [f'| {p} | {n} |' for p, n in house()] + [f'| **All eight** | **{sum(n for _, n in house())}** |']
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    page = read('README.md'); lines = page.splitlines()
    ok('every row of the two tables on the page', [r for r in page_rows() if r not in lines], []); ok('no other row with a number there', [l for l in lines if l.startswith('| ') and re.search(r'\d', l) and l not in page_rows()], [])
    ok('numbers of the cards and the page', [f[1] for f in FACTS], [34, 2, 1, 31322, 448820, 358, 264554, 83, 50, 342, 3, 37, 324, 22])
    ok('the printed table: each crossing adds up', [p for p in PORTS if port_sum(p) != int(T3[p]['total'])], [])
    ok('the printed table: each address adds up', [a for a in ADDR if sum(int(T3[p][a]) for p in PORTS) != int(T3['Total'][a])], [])
    ok('the house: the eight crossings make the number in the text of the report', sum(n for _, n in house()), fact('house'))
    ok('the house at each crossing', [n for _, n in house()], [247, 44, 38, 8, 6, 5, 5, 5])
    ok('seven addresses together', sum(map(port_sum, PORTS)), 1695)
    ok('bad addresses, percent of the children transferred', round(100 * FACTS[3][1] / FACTS[4][1]), 7)
    q = [re.sub(r'\s+', ' ', r['passage'].replace('’', "'").replace('- ', '-')) for r in PASS.values()]
    said = [x for x in re.findall(r'"([^"\n]{12,})"', page.replace('’', "'")) if not any(x.rstrip('.,') in p for p in q)]; ok('every quotation on the page is in sources/passages.tsv', said, [])
    alt = read('ALT.txt'); ok('both cards in words', all(str(n) in alt for n in (34, 358, *[n for _, n in house()])))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
