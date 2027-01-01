#!/usr/bin/env python3
"""The UN's health score for women and men, counted again from its own table (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, math, os, sys
from decimal import Decimal
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = read('undp_gender_development_index_2023.tsv')
WORDS = {r['key']: r['words'] for r in read('passages.tsv')}
GRADS = read('graduation_table_groups.tsv')
SCALE = {'female': (22.5, 87.5), 'male': (17.5, 82.5)}   # Technical note 3, p. 8
def v(r, k, s): return float(r[f'{k}_{s}'])
def health(r, s): a, b = SCALE[s]; return (min(v(r, 'life_expectancy', s), b) - a) / (b - a)
def whole(r, s):
    """the UN's whole index for one sex, by its published steps: health, schooling, income, geometric mean"""
    school = (min(v(r, 'expected_schooling', s), 18) / 18 + min(v(r, 'mean_schooling', s), 15) / 15) / 2
    money = (math.log(min(v(r, 'income', s), 75000)) - math.log(100)) / (math.log(75000) - math.log(100))
    return (health(r, s) * school * money) ** (1 / 3)
def full(r): return all(r[f'{k}_{s}'] not in ('', '..') for k in ('hdi', 'life_expectancy', 'expected_schooling', 'mean_schooling', 'income') for s in SCALE)
def gap(r): return v(r, 'life_expectancy', 'female') - v(r, 'life_expectancy', 'male')
def one(c): return next(r for r in ROWS if r['country'] == c)
YOUNGER = [r for r in ROWS if gap(r) > 0]
AHEAD = [r for r in YOUNGER if health(r, 'male') > health(r, 'female')]
def who(r): m, w = health(r, 'male'), health(r, 'female'); return 'men' if m > w else 'women' if w > m else 'even'
def line(r): return [r['country'], f"{v(r, 'life_expectancy', 'female'):.1f}", f"{v(r, 'life_expectancy', 'male'):.1f}", f'{gap(r):.1f}', f"{health(r, 'female'):.3f}", f"{health(r, 'male'):.3f}", who(r)]
WOMEN = [r for r in ROWS if who(r) == 'women']; EVEN = [r for r in ROWS if who(r) == 'even']
# the card CARD__v2.png: countries by how many years longer women live, with the UN's three decimals
GROUPS = [('men live longer', None, 0), ('women, less than 2 years', 0, 2), ('women, 2 to 4 years', 2, 4), ('women, 4 to 6 years', 4, 6), ('women, 6 to 8 years', 6, 8), ('women, 8 to 10 years', 8, 10), ('women, more than 10 years', 10, None)]
LIVES = read('undp_life_expectancy_reports_2025_and_2026.tsv')
def longer(r): return Decimal(r['life_expectancy_female']) - Decimal(r['life_expectancy_male'])
def group(g):
    hit = [n for n, a, b in GROUPS if (a is None or g > a) and (b is None or g < b)]; assert len(hit) == 1, f'on a border: {g}'; return hit[0]
def ranked(report): return [r for r in LIVES if r['report'] == report and r['hdi_rank'].isdigit()]
def by_group(report): return [sum(group(longer(r)) == n for r in ranked(report)) for n, _, _ in GROUPS]
SHOWN = ['Iceland', 'United States', 'Ecuador', 'Lithuania']
def tables():
    T = {'1_health_score_of_women_and_men_193_countries_2023.tsv': [['country', 'life_expectancy_women', 'life_expectancy_men', 'men_die_younger_by_years', 'health_score_women', 'health_score_men', 'higher_score']] + [line(r) for r in sorted(ROWS, key=lambda r: r['country'])],
         '2_counted.tsv': [['what', 'countries'], ['in the table', len(ROWS)], ['men die younger', len(YOUNGER)], ['men die younger and score higher on health', len(AHEAD)], ['women score higher on health', len(WOMEN)], ['both score the same', len(EVEN)]],
         '3_who_lives_longer_193_countries_2023.tsv': [['country', 'women_years', 'men_years', 'women_minus_men', 'who_lives_longer']] + [[r['country'], r['life_expectancy_female'], r['life_expectancy_male'], longer(r), group(longer(r))] for r in sorted(ranked('2025'), key=longer)],
         '4_countries_by_gap.tsv': [['who_lives_longer', 'countries_report_2025_figures_2023', 'countries_report_2026_figures_2025']] + [[n, a, b] for (n, _, _), a, b in zip(GROUPS, by_group('2025'), by_group('2026'))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for k, t in T.items()}
def page_text():
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: return f.read()
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    far = max(abs(whole(r, s) - float(r[f'hdi_{s}'])) for r in ROWS if full(r) for s in SCALE)
    print('   countries with every number:', sum(map(full, ROWS)), 'largest distance between our values and the UN\'s own:', f'{far:.6f}')
    ok('the same steps give the UN\'s own index values for both sexes', far < 1e-9)
    ok('countries, men younger, men ahead on health', [len(ROWS), len(YOUNGER), len(AHEAD)], [193, 193, 97])
    ok('women ahead, even, and the three together', [len(WOMEN), len(EVEN), len(AHEAD) + len(WOMEN) + len(EVEN)], [95, 1, len(ROWS)])
    ok('the same on the page', f'| Men die younger and score higher on health | {len(AHEAD)} |' in page_text() and f'| Women score higher on health | {len(WOMEN)} |' in page_text())
    us = one('United States'); ok('United States', line(us), ['United States', '81.8', '76.9', '5.0', '0.913', '0.913', 'men'])
    ok('gap in Iceland and Lithuania', [round(gap(one(c)), 1) for c in ('Iceland', 'Lithuania')], [3.5, 9.5])
    ok('no group in the graduation table is a sex', not any(w in r['group'].lower() for r in GRADS for w in ('male', 'boy', 'girl', 'sex', 'gender')))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for c in SHOWN: l = line(one(c)); ok('row on the page: ' + c, '| ' + ' | '.join(l[:6]) + ' |' in page)
    ok('graduation rows on the page', all(f"| {r['group']} | {r['on_time_percent_2021_22']}{'%' if r['on_time_percent_2021_22'].isdigit() else ''} |" in page for r in GRADS))
    ok('the card, countries by gap, report of 2025', by_group('2025'), [0, 5, 46, 88, 38, 13, 3])
    ok('the same, report of 2026', by_group('2026'), [0, 5, 47, 84, 44, 12, 1])
    ok('193 ranked countries in each report', [len(ranked('2025')), len(ranked('2026'))], [193, 193])
    ok('the two sources of the 2023 numbers are the same', [(r['country'], float(r['life_expectancy_female']), float(r['life_expectancy_male'])) for r in ranked('2025')] == [(r['country'], v(r, 'life_expectancy', 'female'), v(r, 'life_expectancy', 'male')) for r in ROWS])
    ok('the card\'s table on the page', all(f'| {a} | {b} |' in page for a, b in zip(by_group('2025'), by_group('2026'))))
    ok('control: a country with men ahead gets its own row', group(Decimal('-0.1')), 'men live longer')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
