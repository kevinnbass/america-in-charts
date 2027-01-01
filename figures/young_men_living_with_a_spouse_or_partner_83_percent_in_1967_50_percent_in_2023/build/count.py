#!/usr/bin/env python3
"""Men and women aged 25 to 34 who live with a spouse or an unmarried partner: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers in words; exit 1 on any difference"""
import csv, hashlib, os, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = ['with_a_spouse', 'with_an_unmarried_partner', 'child_of_the_householder', 'living_alone', 'with_other_relatives', 'with_nonrelatives']
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def table(age):
    """year -> row; where a year stands twice, the revised row (r) is taken"""
    out = {}
    for r in tsv(f'census_table_ad3_men_women_{age}.tsv'):
        y = int(r['year_as_printed'][:4])
        if y not in out or r['year_as_printed'].endswith('r'): out[y] = r
    return out
YOUNG, OLDER = table('25_34'), table('35_64'); YEARS = sorted(YOUNG); FILES = tsv('person_files_men_25_to_34.tsv')
def part(year, kind, who='men', t=YOUNG): return D(t[year][f'{who}_{kind}'])
def spouse(y, who='men', t=YOUNG): return part(y, KINDS[0], who, t)
def partner(y, who='men', t=YOUNG): return part(y, KINDS[1], who, t)
def either(y, who='men', t=YOUNG): return spouse(y, who, t) + partner(y, who, t)
def how(y): return 'inferred from who shares the home' if y < 1996 else 'partner of the householder' if y < 2007 else 'asked about directly'
def tables():
    T = {'1_men_25_to_34_every_year.tsv': [['year', 'men_thousands', 'either_percent'] + [k + '_percent' for k in KINDS] + ['how_partners_are_counted']] + [[y, YOUNG[y]['men_thousands'], either(y)] + [part(y, k) for k in KINDS] + [how(y)] for y in YEARS],
         '2_women_25_to_34_every_year.tsv': [['year', 'women_thousands', 'either_percent'] + [k + '_percent' for k in KINDS]] + [[y, YOUNG[y]['women_thousands'], either(y, 'women')] + [part(y, k, 'women') for k in KINDS] for y in YEARS],
         '3_men_and_women_35_to_64_every_year.tsv': [['year'] + [f'{w}_{k}' for w in ('men', 'women') for k in ('spouse_percent', 'partner_percent', 'either_percent')]] + [[y] + [f(y, w, OLDER) for w in ('men', 'women') for f in (spouse, partner, either)] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
NAMES = ['With a spouse', 'With an unmarried partner', "In a parent's household, no spouse or partner", 'Alone', 'With other relatives', 'With people not related']
def page_rows():
    """the rows with numbers, in the order of the page"""
    o = [f'| {n} | {part(1967, k)}% | {part(2023, k)}% | {part(2023, k) - part(1967, k):+} |' for n, k in zip(NAMES, KINDS)]
    o += [f'| Survey of {r["survey"]} | {float(r["either_percent"]):.1f}% | {float(r["with_a_spouse_percent"]):.1f}% | {float(r["with_an_unmarried_partner_percent"]):.1f}% | {float(r["standard_error_either"]):.1f} |' for r in FILES]
    return o + [f'| {y} | {either(y)}% | {spouse(y)}% | {partner(y)}% | {either(y, "women")}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: pins = dict(reversed(l.split()) for l in f)
    for n, h in sorted(pins.items()):
        with open(f'{ROOT}/{n}', 'rb') as f: ok(n + ' is unchanged', hashlib.sha256(f.read()).hexdigest() == h)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); first = {r.split('|')[1] for r in want}; ok('rows of the tables on the page', [l for l in page if l.startswith('|') and l.split('|')[1] in first] == want)
    ok('every year from 1967 to 2023', YEARS == list(range(1967, 2024)))
    ok('men with a spouse or partner, 1967 and 2023', [str(either(y)) for y in (1967, 2023)], ['82.9', '50.3'])
    ok('without either', [str(100 - either(y)) for y in (1967, 2023)], ['17.1', '49.7'])
    ok('change: spouse, partner, both', [str(f(2023) - f(1967)) for f in (spouse, partner, either)], ['-47.6', '15.0', '-32.6'])
    ok('partners make up less than a third of what marriage lost', 3 * (partner(2023) - partner(1967)) < spouse(1967) - spouse(2023))
    ok('the six groups make 100 percent, within 0.3', all(abs(sum(part(y, k, w) for k in KINDS) - 100) <= D('0.3') for y in YEARS for w in ('men', 'women')))
    ok('years below 50 percent', [(y, str(either(y))) for y in YEARS if either(y) < 50], [(2019, '49.9'), (2020, '48.0')])
    ok('2007, 2021 revised, 2022', [str(either(y)) for y in (2007, 2021, 2022)], ['57.4', '50.1', '51.4'])
    ok("2023: in a parent's household against with a partner", [str(part(2023, KINDS[2])), str(partner(2023))], ['18.8', '15.3'])
    ok('women, 1967 and 2023', [str(either(y, 'women')) for y in (1967, 2023)], ['82.9', '59.1'])
    ok('men and women 35 to 64, 1967 and 2023', [str(either(y, w, OLDER)) for w in ('men', 'women') for y in (1967, 2023)], ['86.3', '68.8', '77.1', '68.6'])
    ok('millions of men with either', [f'{int(YOUNG[y]["men_thousands"]) * either(y) / 100000:.1f}' for y in (1967, 2023)], ['8.9', '11.4'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
