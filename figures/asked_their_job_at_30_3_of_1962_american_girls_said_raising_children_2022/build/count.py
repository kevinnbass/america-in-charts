#!/usr/bin/env python3
"""What girls said about their job at 30: makes the tables from the counts in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
NO_ANSWER = {'9995', '9996', '9997', '9998', '9999', 'blank'}
HOME = {2000: '9501', 2006: '9501', 2015: '9701', 2022: '9701'}
CODES, LANDS, PAPERS = read('pisa_usa_answer_codes.tsv'), read('pisa2022_every_country.tsv'), read('papers_numbers.tsv')
def usa(year, sex, want=None):
    """students who answered; with want, only answers that begin with one of these codes"""
    return sum(int(r['students']) for r in CODES if int(r['year']) == year and r['sex'] == sex and r['answer_code'] not in NO_ANSWER and (want is None or r['answer_code'].startswith(want)))
def all_usa(year, sex): return sum(int(r['students']) for r in CODES if int(r['year']) == year and r['sex'] == sex)
def land(c, sex='girls'): r = next(r for r in LANDS if r['country_code'] == c and r['sex'] == sex); return int(r['code_9701']), int(r['answered'])
NAMES = {'USA': 'United States', 'GBR': 'United Kingdom', 'NOR': 'Norway', 'DNK': 'Denmark', 'FRA': 'France', 'DEU': 'Germany', 'KOR': 'South Korea', 'ISR': 'Israel', 'JPN': 'Japan'}
ANSWERS = [('Doctor', ('221',)), ('Nurse', ('2221',)), ('Lawyer', ('2611',)), ('Veterinarian', ('2250',)), ('Raising children and keeping house', ('9701',)), ("Don't know", ('9704',)), ('Too vague to sort', ('9705',))]
def hs(group): return float(next(r['percent_girls'] for r in PAPERS if r['group'] == group))
def tables():
    T = {'1_american_answers_2022.tsv': [['answer', 'girls', 'boys']] + [[n, usa(2022, 'girls', k), usa(2022, 'boys', k)] for n, k in ANSWERS] + [['All who answered', usa(2022, 'girls'), usa(2022, 'boys')]],
         '2_countries_2022.tsv': [['country', 'girls_who_answered', 'raising_children', 'boys_who_answered', 'raising_children_boys']] + [[n, land(c)[1], land(c)[0], land(c, 'boys')[1], land(c, 'boys')[0]] for c, n in NAMES.items()],
         '3_same_study_american_girls.tsv': [['year', 'answered', 'raising_children', 'percent']] + [[y, usa(y, 'girls'), usa(y, 'girls', (HOME[y],)), f"{100 * usa(y, 'girls', (HOME[y],)) / usa(y, 'girls'):.2f}"] for y in HOME],
         '4_high_school_seniors.tsv': [['school_years', 'percent_of_girls_housewife_at_30', 'paper']] + [[r['group'], r['percent_girls'], r['paper']] for r in PAPERS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f"| {n} | {usa(2022, 'girls', k):,} | {usa(2022, 'boys', k):,} |" for n, k in ANSWERS] + [f"| All who answered | {usa(2022, 'girls'):,} | {usa(2022, 'boys'):,} |"]
    o += [f'| {n} | {land(c)[1]:,} | {land(c)[0]} |' for c, n in NAMES.items()]
    o += [f"| {r['group']} | {r['percent_girls']}% |" for r in PAPERS]
    return o + [f"| {y} | {usa(y, 'girls'):,} | {usa(y, 'girls', (HOME[y],))} |" for y in HOME]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = [l for l in f.read().splitlines() if l.startswith('| ') and not l.startswith(('| Answer', '| Country', '| Year', '| School'))]
    ok('rows of the four tables on the page', page == page_rows())
    ok('American girls 2022: students, answered, raising children', [all_usa(2022, 'girls'), usa(2022, 'girls'), usa(2022, 'girls', ('9701',))], [2235, 1962, 3])
    ok('American boys 2022', [usa(2022, 'boys'), usa(2022, 'boys', ('9701',))], [1891, 0])
    ok('the two files agree on 2022', all(land('USA', s) == (usa(2022, s, ('9701',)), usa(2022, s)) for s in ('girls', 'boys')))
    ok('veterinarian, girls', usa(2022, 'girls', ('2250',)), 73)
    ok('girls who named a paid job', usa(2022, 'girls') - usa(2022, 'girls', ('97',)), 1653)
    g = [r for r in LANDS if r['sex'] == 'girls']; ok('countries and regions, those with no girl', [len(g), sum(r['code_9701'] == '0' for r in g)], [80, 13])
    ok('high school girls 1976, 2000-2009', [hs('1976'), hs('2000-2009')], [13.2, 1.7])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
