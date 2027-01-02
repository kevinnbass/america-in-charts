#!/usr/bin/env python3
"""Divorces after Swedish elections: makes the tables from the rows in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers of the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
PX = {r['what']: int(r['pixel_row']) for r in rows('figure_9_bars_in_pixels.tsv')}
share = lambda who: 15 * (PX['axis 0'] - PX[who]) / (PX['axis 0'] - PX['axis 0.15'])   # percent: the axis runs from 0 to 0.15
WHO = ['women who lost', 'women who won', 'men who lost', 'men who won']
BAR = {w: share(w + ', divorced') for w in WHO}
AGE = {}
for r in rows('figure_11_women_in_pixels.tsv'):
    f = lambda k: (float(r[k]) - float(r['row_of_zero'])) / float(r['rows_per_point'])
    AGE.setdefault(r['couples'], {})[int(r['years_after_election'])] = (f('point_row'), f('range_top_row'), f('range_bottom_row'))
OLD, NEAR = 'husband at least 4 years older', 'less than 4 years apart'
STILL = {}
for r in rows('figure_5_women_still_married_in_pixels.tsv'):
    g = lambda k: 100 - 5 * (float(r[k]) - float(r['row_of_100_percent'])) / float(r['rows_per_5_points']) if r[k] else None
    STILL[int(r['years_after_election'])] = (g('won_row'), g('lost_row'))
start = STILL[0][1]   # in the election year both lines stand on one spot
gone = lambda y: tuple(100 * (1 - v / start) for v in STILL[y])
J = rows('journal_appendix_tables_w3_to_w6.tsv')
jr = lambda t, y, c: next((float(r['points']), float(r['standard_error'])) for r in J if (r['table'], int(r['year']), int(r['column'])) == (t, y, c))
def tables():
    n = lambda v, d=1: f'{v + 0:.{d}f}'
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {
        '1_divorced_within_four_years_of_the_election.tsv': [['who', 'percent_divorced']] + [[w, n(BAR[w])] for w in WHO],
        '2_fewer_still_married_winners_against_losers_by_year.tsv': [['years_after_election', 'women_points', 'women_standard_error', 'men_points', 'men_standard_error']] + [[y, *(n(v, 2) for v in jr('W3', y, 1) + jr('W4', y, 1))] for y in (-4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8)],
        '3_women_by_age_gap_extra_marriages_ended_per_100.tsv': [['years_after_election', 'husband_4_or_more_years_older', 'range_low', 'range_high', 'less_than_4_years_apart', 'range_low', 'range_high']] + [[y, *(n(v) for v in AGE[OLD][y] + AGE[NEAR][y])] for y in range(1, 9)],
        '4_women_third_year_by_how_close_the_election_was.tsv': [['elections', 'married_4_years_before_points', 'standard_error', 'married_in_election_year_points', 'standard_error']] + [[l, *(n(v, 2) for v in jr('W3', 3, c) + jr('W5', 3, c))] for c, l in enumerate(('all', 'within 7 percent', 'within 6 percent', 'within 5 percent', 'within 4 percent', 'within 3 percent'), 1)],
        }.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('divorced within four years, percent', [round(BAR[w], 1) for w in WHO], [6.1, 13.2, 6.5, 7.0])
    ok('whole couples of 100', [round(BAR[w]) for w in WHO], [6, 13, 7, 7])
    ok('women, won against lost, times', round(BAR['women who won'] / BAR['women who lost'], 1), 2.2)
    ok('figure 9 axis is even', [round(5 * i - 15 * (349 - PX[k]) / 293, 1) + 0 for i, k in enumerate(('axis 0', 'axis 0.05', 'axis 0.10', 'axis 0.15'))], [0, 0, 0, 0])
    ok('figure 5, women married at the election, divorced after 3 and after 4 years (won, lost)', [tuple(round(v) for v in gone(y)) for y in (3, 4)], [(11, 4), (13, 5)])
    ok('third year, women and men', (jr('W3', 3, 1), jr('W4', 3, 1)), ((-7.04, 2.47), (-0.60, 1.39)))
    sure = lambda t, c, ys: [y for y in ys if abs(jr(t, y, c)[0]) > 1.96 * jr(t, y, c)[1]]
    ok('years after the election in which the women differ for certain', sure('W3', 1, range(1, 9)), list(range(1, 9)))
    ok('years in which the men do', sure('W4', 1, range(1, 9)), [])
    ok('years before the election in which women or men do', sure('W3', 1, range(-4, 0)) + sure('W4', 1, range(-4, 0)), [])
    ok('closest elections, third year', (jr('W3', 3, 6), jr('W5', 3, 6)), ((-3.22, 4.58), (-6.77, 4.52)))
    ok('older husband, fourth year; range', [round(v, 1) for v in AGE[OLD][4]], [13.9, 5.9, 22.2])
    ok('closer in age, fourth year; range', [round(v, 1) for v in AGE[NEAR][4]], [0.1, -6.5, 7.0])
    ok('older husband, years with a range clear of zero', [y for y in range(1, 9) if AGE[OLD][y][1] > 0], [2, 3, 4, 5, 6, 7, 8])
    ok('closer in age, years with a range clear of zero', [y for y in range(1, 9) if AGE[NEAR][y][1] > 0], [])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('year rows on the page', all(l in page for l in page_rows()))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def page_rows():
    return [f"| {y} | {-jr('W3', y, 1)[0]:.1f} | {-jr('W4', y, 1)[0]:.1f} | {AGE[OLD][y][0]:.1f} ({AGE[OLD][y][1]:.1f} to {AGE[OLD][y][2]:.1f}) | {AGE[NEAR][y][0]:.1f} ({AGE[NEAR][y][1]:.1f} to {AGE[NEAR][y][2]:.1f}) |" for y in range(1, 9)]
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
