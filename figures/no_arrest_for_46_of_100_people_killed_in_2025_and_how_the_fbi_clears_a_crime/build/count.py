#!/usr/bin/env python3
"""Who was arrested, and what "cleared" means: makes the tables from the rows and passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
H = {r['group']: r for r in rows('homicide_2025_table_6.tsv')}; O = {r['name']: float(r['value']) for r in rows('other_numbers.tsv')}; RULE = {r['id']: r for r in rows('rules.tsv')}
def part(g): r = H[g]; return [float(r[k]) for k in ('cleared_through_arrest_percent', 'exceptional_clearance_percent', 'not_cleared_percent')]
def none(g): return round(100 - part(g)[0], 1)
def people(p): return O['homicide_victimizations_2025'] * p / 100
KEY = {'sex_trafficking': 'sex_trafficking_cleared_through_arrest_2022', 'labor_trafficking': 'labor_trafficking_cleared_through_arrest_2022'}
def traffic(k): return round(100 - O[KEY[k]], 1)
def tables():
    a = [['group', 'no_arrest_recorded_percent', 'of_these_case_open_percent', 'of_these_cleared_without_an_arrest_percent', 'cleared_through_arrest_percent']] + [[g, none(g), part(g)[2], part(g)[1], part(g)[0]] for g in H]
    b = [['kind', 'year', 'cleared_through_arrest_percent', 'no_arrest_recorded_percent']] + [[k, 2022, O[KEY[k]], traffic(k)] for k in KEY]
    c = [['what_happens', 'document', 'page', 'words']] + [[i, r['document'], r['page'], r['words']] for i, r in RULE.items()]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_homicide_victims_2025_by_outcome.tsv', a), ('2_trafficking_incidents_2022.tsv', b), ('3_the_rules_word_for_word.tsv', c))}
def page_rows(): return [f'| {g} | {none(g)}% | {part(g)[2]}% | {part(g)[1]}% | {part(g)[0]}% |' for g in H]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith(tuple(f'| {g} |' for g in H))] == page_rows())
    ok('the three outcomes make 100 percent, within rounding', all(abs(sum(part(g)) - 100) < .15 for g in H))
    ok('no arrest, all victims', none('United States'), 46.0)
    ok('no arrest, people, to the nearest hundred', round(people(none('United States')), -2), 6700.0)
    ok('cleared without an arrest, people, to the nearest hundred', round(people(part('United States')[1]), -2), 800.0)
    ok('no arrest, by age', [none(g) for g, r in H.items() if r['kind'] == 'age'], [43.1, 45.1, 49.3, 49.4, 43.8, 41.1])
    ok('cleared without an arrest, males and females', [part('Male')[1], part('Female')[1]], [3.4, 12.3])
    ok('no arrest, trafficking', [traffic(k) for k in KEY], [68.9, 68.9])
    for i in ('any_arrest', 'summons', 'solved', 'drunk_driver'): ok('words on the page: ' + i, RULE[i]['words'] in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
