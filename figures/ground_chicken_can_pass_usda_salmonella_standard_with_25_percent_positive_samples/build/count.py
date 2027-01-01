#!/usr/bin/env python3
"""USDA's Salmonella standards for raw poultry, and who inspects the birds: makes the tables from the rows and passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the printed percentages; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
STD, CHICK, SPEED, SAID = tsv('salmonella_standards_table_2'), tsv('young_chickens_2024_table_3a'), tsv('line_speed_limits'), tsv('passages')
def words(key): return next(r['exact_words'] for r in SAID if r['key'] == key)
def standards():
    """[product in plain words, positives allowed, samples, percent counted here, percent printed, fewest samples]"""
    o = []
    for r in STD: a, b = map(int, r['performance_standard_as_printed'].split(' of ')); o.append([r['product_in_plain_words'], a, b, f'{100 * a / b:.1f}', r['maximum_percent_positive_as_printed'], r['minimum_samples_as_printed']])
    return o
def speeds(): return [[r['system'], int(r['most_birds_a_minute']), int(r['inspectors_on_the_line']), f"{int(r['most_birds_a_minute']) / int(r['inspectors_on_the_line']):.0f}", f"{60 * int(r['inspectors_on_the_line']) / int(r['most_birds_a_minute']):.2f}"] for r in SPEED]
def chickens(): n = int(CHICK[0]['chickens_millions']); return [[r['plants_in_plain_words'], r['number_of_plants'], r['chickens_millions'], f"{100 * int(r['chickens_millions']) / n:.0f}", r['percent_as_printed']] for r in CHICK]
def tables():
    T = {'1_salmonella_standards.tsv': [['product', 'positive_samples_allowed', 'samples', 'percent_counted', 'percent_printed', 'fewest_samples_to_judge_a_plant']] + standards(),
         '2_line_speed.tsv': [['system', 'most_birds_a_minute', 'inspectors_on_the_line', 'birds_a_minute_for_each_inspector', 'seconds_a_bird']] + speeds(),
         '3_young_chickens_2024.tsv': [['plants', 'number_of_plants', 'chickens_millions', 'percent_counted', 'percent_printed']] + chickens(),
         '4_what_the_papers_say.tsv': [['date', 'page_or_section', 'exact_words', 'address']] + [[r['date'], r['page'], r['exact_words'], r['address']] for r in SAID]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| {p} | {a} of {b} | {c}% |' for p, a, b, c, _, _ in standards()] + [f'| {s} | {m} | {i} | {e} | {t} |' for s, m, i, e, t in speeds()] + [f'| {p} | {n} | {int(c):,} million | {s}% |' for p, n, c, s, _ in chickens()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('every row stands on the page', [r for r in page_rows() if r not in page.splitlines()], [])
    ok('counted percent equals printed percent, standards', all(r[3] == r[4] for r in standards()))
    ok('counted percent equals printed percent, chickens', all(r[3] == r[4] for r in chickens()))
    ok('percent, each product', [r[3] for r in standards()], ['25.0', '15.4', '13.5', '9.8', '7.1'])
    ok('plants and chickens add up', [int(CHICK[0][k]) - int(CHICK[1][k]) - int(CHICK[3][k]) for k in ('number_of_plants', 'chickens_millions')], [0, 0])
    ok('young chickens, every number', [[int(r[k]) for k in ('number_of_plants', 'chickens_millions')] for r in CHICK], [[257, 9446], [148, 8884], [44, 3082], [109, 562]])
    ok('seconds a bird', [r[4] for r in speeds()], ['1.71', '0.43', '0.34'])
    ok('quotations of the page', [k for k in ('seal', 'step_in', 'withdrawn', 'legend', 'one_inspector') if words(k).rstrip('.') not in page], [])
    ok('illnesses, patties', '125,115 chicken-associated' in words('illness') and '(11.7 percent)' in words('thermometer') and '125,115' in page and '11.7%' in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
