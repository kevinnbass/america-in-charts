#!/usr/bin/env python3
"""Men's odds of a callback for 1 of a woman's: reads the figures' measured positions and the printed numbers, makes the tables.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
from math import exp, log
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
# Figure 7: the axis mark 3 stands at row 96.5, 0 at 620.5, -2 at 970 (log odds). Figure 5A: 2.0 at row 25.5, 1.0 at 427.5 (odds).
LOG = {(q['jobs'], q['years'], q['who']): (620.5 - float(q['bar_end_row_in_pixels'])) / ((970 - 96.5) / 5) for q in tsv('figure_7_bar_ends_in_pixels.tsv')}
F5 = {}
for q in tsv('figure_5a_interval_ends_in_pixels.tsv'):
    hi, lo = (1 + (427.5 - float(q[k])) / 402 for k in ('upper_end_row', 'lower_end_row')); F5[q['jobs'], q['years']] = (exp((log(hi) + log(lo)) / 2), lo, hi)
PRINTED = {q['what']: q for q in tsv('numbers_printed_in_the_2023_study.tsv')}
MM, WJ, NEW = "men's and mixed", "women's", '2009-2020'
REAL, SCI, PUB = 'real tests', '312 scientists guessed', '499 American adults guessed'
def odds(j, y, w): return exp(LOG[j, y, w])
def printed(j, y, w): q = PRINTED.get(f'{j} jobs, {y}, {w}'); return exp(float(q['value'])) if q else None
def best(j, y, w): return printed(j, y, w) or odds(j, y, w)
def calls(women_in_100, o): w = women_in_100 / (100 - women_in_100) * o; return 100 * w / (1 + w)
def tables():
    a = [['jobs', 'years', 'who', 'log_odds_read_off_figure_7', 'mans_odds_for_1_of_a_womans', 'from']]
    for k in LOG: a.append([*k, f'{LOG[k]:.2f}', f'{best(*k):.2f}', 'printed in the text' if printed(*k) else 'read off the figure'])
    b = [['jobs', 'years', 'mans_odds_for_1_of_a_womans', 'low_95', 'high_95']] + [[*k, *(f'{x:.2f}' for x in v)] for k, v in F5.items()]
    c = [['mans_odds_for_1_of_a_womans', 'women_called_in_100', 'men_called_in_100']] + [[o, w, f'{calls(w, o):.1f}'] for o in (0.75, 0.95, 2.05) for w in (10, 25, 40)]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in (('1_guesses_and_real_tests.tsv', a), ('2_before_2009_and_after_by_kind_of_job.tsv', b), ('3_what_the_odds_mean_in_calls.tsv', c))}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    for k in LOG:
        if printed(*k): ok('figure 7 and the printed number agree: ' + ', '.join(k), abs(LOG[k] - log(printed(*k))) <= 0.012)
    for j, n in ((MM, '0.97'), (WJ, '0.76')): ok(f'all years, {j} jobs, read off figure 7', f'{odds(j, "1976-2020", REAL):.2f}', n)
    ok('the same, printed on page 8', [PRINTED[f'{j} jobs, 1976-2020']['value'] for j in (MM, WJ)], ['0.97', '0.75'])
    ok("men's and mixed jobs, 2009-2020: guesses and real", [f'{best(MM, NEW, w):.2f}' for w in (PUB, SCI, REAL)], ['3.03', '2.05', '0.95'])
    ok("women's jobs, 2009-2020: guesses and real", [f'{best(WJ, NEW, w):.2f}' for w in (PUB, SCI, REAL)], ['0.33', '0.50', '0.79'])
    ok("men's and mixed jobs, real, by years", [f'{odds(MM, y, REAL):.2f}' for y in ('1976-1986', '1987-1997', '1998-2008', NEW)], ['1.31', '1.67', '0.92', '0.95'])
    ok("women's jobs, before 2009 and after", [f'{F5[WJ, y][0]:.2f}' for y in ('before 2009', NEW)], ['0.68', '0.78'])
    ok("men's jobs, before 2009 and after", [f'{F5["men" + chr(39) + "s", y][0]:.2f}' for y in ('before 2009', NEW)], ['1.11', '1.02'])
    ok('mixed jobs, before 2009 and after', [f'{F5["mixed", y][0]:.2f}' for y in ('before 2009', NEW)], ['0.99', '0.92'])
    ok('25 women in 100 at odds of 0.75 are so many men', f'{calls(25, 0.75):.1f}', '20.0')
    g = {q['what']: q['number'] for q in tsv('other_studies.tsv')}; lo, up = float(g['points for a woman in a job with no women']), float(g['change from a job with no women to a job with only women'])
    ok('second pooled study, points for a woman, no women and only women', [f'{lo:.2f}', f'{lo + up:.2f}'], ['-3.02', '5.13'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
