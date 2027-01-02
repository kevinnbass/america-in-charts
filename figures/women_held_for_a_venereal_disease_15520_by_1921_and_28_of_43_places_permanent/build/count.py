#!/usr/bin/env python3
"""The women held for a venereal disease: makes the tables from sources/numbers.tsv and checks the sums of the report.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = tsv('numbers.tsv'); V = {q['key']: float(q['value']) for q in ROWS}; PAGE = {q['key']: q['page'] for q in ROWS}
FATE = [('now permanent', 'permanent'), ('outlived their need', 'outlived'), ('destroyed by fire', 'fire'), ('lacked interest or money', 'no_support'), ('absorbed', 'absorbed'), ('abandoned', 'abandoned')]
pct = lambda a, b: f'{100 * a / b:.1f}'
def tables():
    g = lambda k: f'{V[k]:.0f}'
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {
        '1_what_became_of_the_43_places.tsv': [['what', 'places', 'page']] + [[w, g(k), PAGE[k]] for w, k in FATE] + [['all', g('places'), PAGE['places']]],
        '2_the_32_detention_houses.tsv': [['kind', 'houses', 'treated_for_a_venereal_disease', 'percent_of_treated']] + [['guards, barbed wire, both, or police supervision', g('houses_guarded'), g('treated_guarded'), pct(V['treated_guarded'], V['treated_houses'])], ['freedom under supervision', g('houses_free'), g('treated_free'), pct(V['treated_free'], V['treated_houses'])], ['all', g('houses'), g('treated_houses'), '100.0']],
        '3_first_offenders_against_each_possible_whole.tsv': [['whole', 'number', 'first_offenders', 'percent']] + [[w, f'{n:.0f}', g('first_all'), pct(V['first_all'], n)] for w, n in (('all admitted, as printed', V['admitted_all']), ('all admitted, parts added', V['admitted_reformatories'] + V['admitted_detention']), ('held with a venereal disease', V['held']), ('treated in detention houses, the whole that gives the printed 26 percent', V['treated_houses']))],
        '4_federal_money_dollars_of_the_time.tsv': [['fund', 'dollars']] + [['President Wilson\'s national security and defense fund', f"{V['president_dollars']:.2f}"], ['the board, out of the law of July 9, 1918', f"{V['board_dollars']:.2f}"], ['both', f"{V['federal_dollars']:.2f}"]]}.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    for q in ROWS:  # the number has to stand in the printed words, as digits or as a word
        w = {'16': 'Sixteen', '28': 'Twenty-eight', '4': 'Four', '5': 'Five', '1': 'one'}; s = q['printed_as'].replace(',', ''); ok('printed: ' + q['key'], q['value'] in s or w.get(q['value'], '~').lower() in s.lower())
    ok('28 + 4 + 5 + 4 + 1 + 1', sum(V[k] for _, k in FATE), V['places']); ok('716 + 14,804', V['held_reformatories'] + V['held_detention'], V['held'])
    ok('17 + 15', V['houses_guarded'] + V['houses_free'], V['houses']); ok('9,794 + 3,870', V['treated_guarded'] + V['treated_free'], V['treated_houses']); ok('percent treated in guarded houses', pct(V['treated_guarded'], V['treated_houses']), '71.7')
    ok('558 + 3,028', V['first_reformatories'] + V['first_detention'], V['first_all']); ok('the two funds', round(V['president_dollars'] + V['board_dollars'], 2), V['federal_dollars'])
    ok('share of the upkeep', pct(V['board_dollars'], V['upkeep_dollars']), str(V['upkeep_share'])); ok('70 days in weeks', V['days_detention'] / 7, 10.0)
    ok('average days of all 15,520, weighted', f"{(V['held_detention'] * V['days_detention'] + V['held_reformatories'] * V['days_reformatory']) / V['held']:.1f}", '83.6')
    ok('the report adds up wrong: admitted, parts minus printed', V['admitted_reformatories'] + V['admitted_detention'] - V['admitted_all'], 20.0); ok('the report adds up wrong: diseased, parts on page 69 minus 15,520', V['diseased_reformatories'] + V['treated_houses'] - V['held'], 40.0)
    ok('first offenders, percent of admitted, of held, of treated in houses', [pct(V['first_all'], V[k]) for k in ('admitted_all', 'held', 'treated_houses')], ['19.9', '23.1', '26.2'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
