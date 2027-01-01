#!/usr/bin/env python3
"""University of California aid to undocumented students: takes the dollars out of UC's own sentences in sources/, writes the tables, checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SAID = re.compile(r'In (\d{4}-\d\d), UC AB 540 undocumented students received (?:about )?\$ ?(\d+) ?(?:M|million) in Cal Grants,? and \$(\d+) ?(?:M|million) in UC-funded need-based financial aid\.')
STATE, UC = {}, {}
for q in tsv('budget_sentences.tsv'):
    m = SAID.fullmatch(q['sentence']); assert m and m[1] == q['school_year'], q
    STATE[m[1]], UC[m[1]] = int(m[2]), int(m[3])
CPI = {q['year']: float(q['annual_average_1982_84_is_100']) for q in tsv('consumer_price_index.tsv')}
REAL = {y: v * CPI['2023'] / CPI[y[:4]] for y, v in UC.items()}
WORDS = {q['id']: q['words'] for q in tsv('other_passages.tsv')}
SENT = {q['school_year']: q['sentence'] for q in tsv('budget_sentences.tsv')}
COUNT = tsv('student_counts.tsv')
def tables():
    T = {'1_aid_by_school_year.tsv': [['school_year', 'uc_own_aid_million_dollars_as_printed', 'state_cal_grants_million_dollars_as_printed', 'both_million_dollars_as_printed', 'uc_own_aid_million_2023_dollars']] + [[y, UC[y], STATE[y], UC[y] + STATE[y], f'{REAL[y]:.1f}'] for y in sorted(UC)] + [['seven years', sum(UC.values()), sum(STATE.values()), sum(UC.values()) + sum(STATE.values()), f'{sum(REAL.values()):.1f}']],
         '2_students_with_grants.tsv': [['school_year', 'undocumented_students_with_cal_grants_or_uc_grants_about', 'total_in_this_report_million_dollars', 'total_in_the_budget_million_dollars']] + [[q['school_year'], q['students'], q['total_million_dollars'], UC[q['school_year']] + STATE[q['school_year']] if q['school_year'] in UC else ''] for q in COUNT]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ys = sorted(UC); ok('seven school years', (ys[0], ys[-1], len(ys)), ('2017-18', '2023-24', 7))
    ok("UC's own aid as printed", [UC[y] for y in ys], [56, 61, 61, 57, 54, 49, 48]); ok('Cal Grants as printed', [STATE[y] for y in ys], [44, 53, 45, 41, 36, 30, 29])
    ok('price index', [CPI[y[:4]] for y in ys], [245.1, 251.1, 255.7, 258.8, 271.0, 292.7, 304.7])
    ok('in 2023 dollars', [f'{REAL[y]:.1f}' for y in ys], ['69.6', '74.0', '72.7', '67.1', '60.7', '51.0', '48.0']); ok('seven years, 2023 dollars and as printed', (f'{sum(REAL.values()):.1f}', sum(UC.values())), ('443.2', 386))
    ok('if every printed number were half a million lower or higher', [f'{sum((UC[y] + d) * CPI["2023"] / CPI[y[:4]] for y in ys):.0f}' for d in (-.5, .5)], ['439', '447'])
    ok('fell every year after 2019-20, also in 2023 dollars', all(d[a] > d[b] for d in (UC, REAL) for a, b in zip(ys[2:], ys[3:])), True); ok('both in 2023-24', UC['2023-24'] + STATE['2023-24'], 77)
    ok('students', [(q['school_year'], q['students'], q['total_million_dollars']) for q in COUNT], [('2016-17', '4100', '86.2'), ('2017-18', '4400', '94.9'), ('2018-19', '4500', '95.8'), ('2019-20', '4500', '99.9'), ('2020-21', '4200', '90')])
    ok('students and dollars stand in the sentence', all(f"{int(q['students']):,}" in q['sentence'] and f"${q['total_million_dollars']} million" in q['sentence'] and q['school_year'] in q['sentence'] for q in COUNT), True)
    g = float(re.search(r'\$([\d,.]+) M', WORDS['grants_all'])[1].replace(',', '')); ok("48 next to all of UC's undergraduate grants, percent", f'{100 * UC["2023-24"] / g:.1f}', '4.7')
    ok('words used on page and cards', ['largely by setting aside a portion of revenue from Tuition and fee increases' in WORDS['fund'], '45%' in WORDS['45'], '40 percent' in WORDS['40'], 'backfilling' in WORDS['fill'], '76%' in WORDS['age'], '$162.0 M' in WORDS['exempt'], 'since 2013' in WORDS['since'], '$1.44 billion' in WORDS['core']], [True] * 8)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
