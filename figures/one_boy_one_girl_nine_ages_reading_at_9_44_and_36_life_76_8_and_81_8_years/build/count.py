#!/usr/bin/env python3
"""One boy and one girl, nine ages: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LIFE = {int(r['age']): r for r in tsv('life_table_2024.tsv')}
WORDS = {r['id']: r['words_in_the_source'] for r in tsv('words.tsv')}
def dead(a, b, per):
    """of `per` alive at age a, how many die before b, at the death rates of 2024: (men, women)"""
    return tuple(per * (1 - float(LIFE[b][k]) / float(LIFE[a][k])) for k in ('men_alive_of_100000', 'women_alive_of_100000'))
def reading(y): d = {r['sex']: float(r['percent']) for r in tsv('reading_grade_4_below_basic.tsv') if r['year'] == str(y)}; return d['Male'], d['Female']
def college(y): r = next(r for r in tsv('in_college_by_october.tsv') if r['year'] == str(y)); return float(r['boys_percent']), float(r['girls_percent'])
def home(y): r = next(r for r in tsv('living_with_parents_25_to_34.tsv') if r['year_as_printed'] == y); return tuple(100 * int(r[a]) / int(r[b]) for a, b in (('men_with_parents', 'men_thousands'), ('women_with_parents', 'women_thousands')))
def judges(): a, b = re.search(r'(\d+)% of the judges allowed the female parent to relocate in contrast to (\d+)% of judges who allowed the male', WORDS['judges_answer']).groups(); return float(b), float(a)
def work(): w, m = re.search(r'(\d+) women died on the job, compared with ([\d,]+) men', WORDS['work']).groups(); return float(m.replace(',', '')), float(w)
def life():
    a = re.search(r'reaching (\d+) years, (\d+) months; for men, it rose by more than 3 months, to about (\d+) years, (\d+) months', WORDS['life_2025']).groups()
    b = re.search(r'to (81\.\d) in 2025\. For males, it increased 0\.3 year, from 76\.5 to (76\.\d)', WORDS['life_2025_second']).groups()
    w, m = float(b[0]), float(b[1]); assert abs(int(a[0]) + int(a[1]) / 12 - w) < .09 and abs(int(a[2]) + int(a[3]) / 12 - m) < .09; return m, w
AGES = [('First year', 'die before their first birthday', 'of 1,000', '2024', dead(0, 1, 1000), 0), ('Fourth grade', "score below the reading test's lowest level", 'of 100', '2024', reading(2024), 0),
        ('18', 'in college by October after high school', 'of 100', '2024', college(2024), 0), ('20 to 29', 'die before they turn 30', 'of 1,000 alive at 20', '2024', dead(20, 30, 1000), 0),
        ('25 to 34', 'live with their parents', 'of 100', '2026', home('2026t'), 0), ('As a parent', 'judges who said yes in the same made-up custody case', 'of 100 judges', '2021', judges(), 0),
        ('At work', 'killed on the job', 'people', '2024', work(), 0), ('45 to 64', 'die before they turn 65', 'of 100 alive at 45', '2024', dead(45, 65, 100), 0), ('The end', 'years of life to expect at birth', 'years', '2025', life(), 1)]
def show(v, d=0): return f'{v:,.{d}f}'
def tables():
    c = lambda n: next(r for r in tsv('reaching_65_in_2024.tsv') if r['country'] == n)
    t = {'1_nine_ages.tsv': [['age', 'what', 'out_of', 'year', 'boys_men', 'girls_women', 'boys_men_exact', 'girls_women_exact']] + [[a, w, o, y, show(v[0], d), show(v[1], d), f'{v[0]:.2f}', f'{v[1]:.2f}'] for a, w, o, y, v, d in AGES],
         '2_do_not_live_to_65_at_the_rates_of_2024.tsv': [['country', 'boys_of_100', 'girls_of_100']] + [[r['country'], f"{100 - float(r['boys_percent']):.1f}", f"{100 - float(r['girls_percent']):.1f}"] for r in tsv('reaching_65_in_2024.tsv')],
         '3_dying_by_age_life_table_2024.tsv': [['from', 'before', 'men_of_1000', 'women_of_1000', 'men_for_each_woman']] + [[a, b, f'{m:.1f}', f'{w:.1f}', f'{m / w:.2f}'] for a, b in ((0, 1), (1, 15), (15, 20), (20, 30), (30, 45), (45, 65), (65, 80)) for m, w in [dead(a, b, 1000)]],
         '4_reading_grade_4_below_basic.tsv': [['year', 'boys', 'girls', 'points_apart']] + [[y, f'{b:.1f}', f'{g:.1f}', f'{b - g:.1f}'] for y in (1998, 2002, 2015, 2019, 2022, 2024) for b, g in [reading(y)]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('the nine pairs as printed', [(show(v[0], d), show(v[1], d)) for *_, v, d in AGES], [('6', '5'), ('44', '36'), ('55', '70'), ('13', '5'), ('20', '16'), ('42', '56'), ('4,657', '413'), ('14', '9'), ('76.8', '81.8')])
    ok('the life table adds up to its own life expectancy', [abs(sum((float(LIFE[a][k]) + float(LIFE[a + 1][k])) / 2 for a in range(100)) / 1e5 + float(LIFE[100][k]) * float(LIFE[100][y]) / 1e5 - float(LIFE[0][y])) < .05 for k, y in (('men_alive_of_100000', 'men_years_left'), ('women_alive_of_100000', 'women_years_left'))], [True, True])
    ok('living with parents, as the office prints it', [f'{v:.1f}' for v in home('2026t')], ['20.2', '15.6'])
    b, g = college(2024); ok('college: weighted by the printed numbers of graduates it gives the printed total', f'{(1699 * g + 1523 * b) / 3222:.1f}', '62.8')
    c = {r['country']: 100 - float(r['boys_percent']) for r in tsv('reaching_65_in_2024.tsv')}; ok('boys who miss 65, United States and Canada', [f"{c[k]:.0f}" for k in ('United States', 'Canada')], ['19', '12'])
    ok('pay, 2025', next(r['percent'] for r in tsv('pay_of_women_per_100_of_men.tsv') if r['year_as_printed'] == '2025'), '83.9')
    o = tsv('health_offices_in_the_us_code.tsv'); ok('offices ordered for women, for men, allowed for men', [sum(r['for'] == s and ('may' in r['words']) == m for r in o) for s, m in (('women', False), ('men', False), ('men', True))], [8, 0, 1])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: R = f.read()
    for a, w, o_, y, v, d in AGES: ok(f'README has the row {a}', f'| {show(v[0], d)} | {show(v[1], d)} |' in R)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
