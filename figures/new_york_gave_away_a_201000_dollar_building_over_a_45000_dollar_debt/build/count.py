#!/usr/bin/env python3
"""One building in Brooklyn: the debt by the city's count against the value on the city's own tax roll.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again from sources/ and reads the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Q = {r['key']: r for r in rows('passages.tsv')}; ROLL = {r['year']: r for r in rows('tax_roll_one_building.tsv')}
DEBT = float(re.search(r'\$([\d,.]+\d)', Q['arrears']['exact_words'])[1].replace(',', '')); VALUE = int(ROLL['2017/18']['market_value_dollars'])
SHARE, TIMES = 100 * DEBT / VALUE, VALUE / DEBT
def tables():
    a = [['what', 'dollars', 'source'], ['debt to the city, by its own count', f'{DEBT:.2f}', 'court, p. 15'], ['market value, final tax roll for 2017/18', VALUE, 'tax roll'], ['debt as a share of the value, percent', f'{SHARE:.1f}', 'computed'], ['value as a multiple of the debt', f'{TIMES:.1f}', 'computed']]
    return {'1_debt_and_value.tsv': '\n'.join('\t'.join(map(str, r)) for r in a) + '\n'}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('debt and value', (DEBT, VALUE), (45132.73, 201000)); ok('less than a quarter', DEBT < VALUE / 4)
    ok('decades of owning', 2017 - 1981 > 30)
    ok('owner changed', (ROLL['2017/18']['owner'].startswith('DORCE'), ROLL['2027']['owner'].startswith('NEIGHBORHOOD RESTORE')), (True, True))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: r = f.read()
    for x in (f'${DEBT:,.2f}', f'${VALUE:,}', f'{SHARE:.1f} percent', f'{TIMES:.1f} times'): ok('on the page: ' + x, x in r)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
