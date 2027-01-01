#!/usr/bin/env python3
"""Women aged 18 to 24 who live with a spouse or with an unmarried partner: makes the tables from the official workbooks in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers in words; exit 1 on any difference"""
import csv, hashlib, os, sys
from decimal import Decimal as D
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from read_workbook import cells
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = {'living_alone': 7, 'with_a_spouse': 9, 'child_of_the_householder': 11, 'with_an_unmarried_partner': 13, 'with_other_relatives': 15, 'with_nonrelatives': 17}
def num(v): return D(0) if v == 'Z' else D(str(round(v, 1)))
def table(name, title):
    """year -> the women's row; Z (rounds to zero) is 0; where a year stands twice, the revised row (r) is taken"""
    c, out = cells(f'{ROOT}/sources/{name}'), {}; assert title in c[2, 1] and c[8, 8] == 'Living with spouse1' and c[8, 12] == 'Living with partner3' and 'onrelative' in c[8, 16] and c[9, 9] == c[9, 13] == c[9, 17] == 'Women', name
    for r in range(10, 68):
        p = str(c[r, 1]); y = int(p[:4])
        if y not in out or p.endswith('r'): out[y] = {k: num(c[r, x]) for k, x in COLS.items()} | {'women_thousands': int(c[r, 3]), 'printed': {k: c[r, x] for k, x in COLS.items()}}
    return out
YOUNG, OLDER = table('ad3-18-24.xls', '18 to 24'), table('ad3-25-34.xls', '25 to 34'); YEARS = sorted(YOUNG)
def spouse(y, t=YOUNG): return t[y]['with_a_spouse']
def partner(y, t=YOUNG): return t[y]['with_an_unmarried_partner']
def neither(y, t=YOUNG): return 100 - spouse(y, t) - partner(y, t)
def marriage_age():
    c, out = cells(f'{ROOT}/sources/ms2.xls'), {}
    for (r, x), v in c.items():
        p = str(v)
        if x == 1 and p[:4].isdigit() and isinstance(c.get((r, 3)), float) and int(p[:4]) >= 1967 and (int(p[:4]) not in out or p.endswith('r')): out[int(p[:4])] = num(c[r, 3])
    return dict(sorted(out.items()))
AGE = marriage_age()
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
FILES = tsv('sources/person_files_women_18_to_24.tsv')
def how(y): return 'inferred from who shares the home' if y < 1996 else 'partner of the householder' if y < 2007 else 'asked about directly'
def tables():
    T = {'1_women_18_to_24_every_year.tsv': [['year', 'women_thousands'] + [k + '_percent' for k in COLS] + ['neither_spouse_nor_partner_percent', 'partner_minus_spouse_points', 'how_partners_are_counted']] + [[y, YOUNG[y]['women_thousands']] + [YOUNG[y][k] for k in COLS] + [neither(y), partner(y) - spouse(y), how(y)] for y in YEARS],
         '2_women_25_to_34_every_year.tsv': [['year', 'women_thousands', 'with_a_spouse_percent', 'with_an_unmarried_partner_percent', 'neither_percent']] + [[y, OLDER[y]['women_thousands'], spouse(y, OLDER), partner(y, OLDER), neither(y, OLDER)] for y in YEARS],
         '3_womens_median_age_at_first_marriage.tsv': [['year', 'estimated_median_age']] + [[y, a] for y, a in AGE.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
NAMES = {'with_a_spouse': 'With a spouse', 'with_an_unmarried_partner': 'With an unmarried partner', 'child_of_the_householder': "In a parent's household, no spouse or partner", 'living_alone': 'Alone', 'with_other_relatives': 'With other relatives', 'with_nonrelatives': 'With people not related'}
def page_rows():
    """the rows with numbers, in the order of the page"""
    s = lambda y, k: 'rounds to 0%' if YOUNG[y]['printed'][k] == 'Z' else f'{YOUNG[y][k]}%'; f1 = lambda r, k: f'{float(r[k]):.1f}'
    o = [f'| {n} | {s(1967, k)} | {s(2007, k)} | {s(2023, k)} |' for k, n in NAMES.items()]
    o += [f'| Women {a} | {spouse(1967, t)}% | {spouse(2023, t)}% | {partner(1967, t)}% | {partner(2023, t)}% |' for a, t in (('18 to 24', YOUNG), ('25 to 34', OLDER))]
    o += [f'| Survey of {r["survey"]} | {f1(r, "with_a_spouse_percent")}% | {f1(r, "with_an_unmarried_partner_percent")}% | {f1(r, "with_a_husband_percent")}% | {f1(r, "with_a_male_partner_percent")}% | {f1(r, "male_partner_minus_husband_points")} | {f1(r, "se_male_difference")} |' for r in FILES]
    return o + [f'| {y} | {spouse(y)}% | {partner(y)}% | {neither(y)}% | {spouse(y, OLDER)}% | {partner(y, OLDER)}% |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for r in tsv('sources.tsv'):
        if r['file_here'].endswith('.xls'):
            with open(f'{ROOT}/sources/{r["file_here"]}', 'rb') as f: ok(r['file_here'] + ' is the official file', hashlib.sha256(f.read()).hexdigest() == r['sha256_of_the_official_file'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    want = page_rows(); first = {r.split('|')[1] for r in want}; ok('rows of the tables on the page', [l for l in page if l.startswith('|') and l.split('|')[1] in first] == want)
    ok('every year from 1967 to 2023', YEARS == list(range(1967, 2024)))
    ok('spouse 1967, 2007, 2011, 2023', [str(spouse(y)) for y in (1967, 2007, 2011, 2023)], ['46.3', '15.0', '11.4', '7.8'])
    ok('partner 1967 as printed, then 2007, 2011, 2023', [YOUNG[1967]['printed']['with_an_unmarried_partner']] + [str(partner(y)) for y in (2007, 2011, 2023)], ['Z', '12.4', '11.9', '11.7'])
    ok('years with more partners than spouses', [y for y in YEARS if partner(y) > spouse(y)], list(range(2011, 2024)))
    ok('most partners, fewest spouses', [max((partner(y), y) for y in YEARS)[1], min((spouse(y), y) for y in YEARS)[1]], [2022, 2021])
    ok('neither, 1967 and 2023; the least of all years', [str(neither(1967)), str(neither(2023)), min((neither(y), y) for y in YEARS)[1]], ['53.7', '80.5', 1967])
    ok('25 to 34: spouse 1967 and 2023, partner 1967 and 2023', [str(f(y, OLDER)) for f in (spouse, partner) for y in (1967, 2023)], ['82.7', '42.7', '0.2', '16.4'])
    ok('25 to 34: spouses lead in every year', all(spouse(y, OLDER) > partner(y, OLDER) for y in YEARS))
    ok('the six groups make 100 percent, within 0.3', all(abs(sum(t[y][k] for k in COLS) - 100) <= D('0.3') for y in YEARS for t in (YOUNG, OLDER)))
    ok('age at first marriage 1967, 2023, 2026', [str(AGE[y]) for y in (1967, 2023, 2026)], ['20.6', '28.4', '28.6'])
    ok('files of 2023 to 2026: male partners ahead of husbands by more than 3 standard errors', [float(r['male_partner_minus_husband_points']) > 3 * float(r['se_male_difference']) for r in FILES], [True] * 4)
    ok('women with a spouse and with a partner, 2023, millions', [f'{YOUNG[2023]["women_thousands"] * f(2023) / 100000:.1f}' for f in (spouse, partner)], ['1.2', '1.8'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
