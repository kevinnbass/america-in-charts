#!/usr/bin/env python3
"""The Australian blind hiring test of 2016: makes the tables from sources/ and checks the numbers of the page and the cards (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, os, sys
from math import sqrt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
RES = {(q['who_reviewed'], q['whose_resume'], q['named_as']): float(q['change_in_percent_against_no_name']) for q in tsv('trial_results.tsv')}
DES = {q['what']: float(q['number']) for q in tsv('trial_design.tsv')}; ORC = tsv('orchestra_study.tsv'); SAID = [q['passage'] for q in tsv('passages.tsv')]
ALL = 'all officials'; WOMAN, MAN = (RES[ALL, 'all 16', s] for s in ('woman', 'man'))
ARMS = [int(DES[k]) for k in ('group without names, as registered', 'first group with names, as registered', 'second group with names, as registered')]
BASE = 100 * DES['places on the shortlist'] / DES['resumes']  # without names every official fills 5 of 16 places, so the average is fixed
def of_100(change): return BASE * (1 + change / 100)
def error(share):
    """standard error, in points, of the gap for ONE resume between the group without names and the smallest group with names"""
    return 100 * sqrt(share * (1 - share) * (1 / ARMS[0] + 1 / min(ARMS)))
def sure(points, share): return abs(points) / error(share) > 1.96
SHARES = [i / 100 for i in range(5, 96)]; IW, IM = (RES[ALL, 'Indigenous candidate', s] for s in ('woman', 'man'))
def tables():
    a = [['who_reviewed', 'whose_resume', 'named_as', 'change_in_percent_against_no_name']] + [[*k, f'{v:+.2f}'.rstrip('0').rstrip('.') if v == 1.84 else f'{v:+.1f}'] for k, v in RES.items()]
    b = [['resume', 'picked_of_100_our_arithmetic'], ['no name', f'{BASE:.2f}'], ["a woman's name", f'{of_100(WOMAN):.1f}'], ["a man's name", f'{of_100(MAN):.1f}']]
    c = [['if_this_many_of_100_picked_the_resume_without_a_name', 'standard_error_points', 'man_9.4_as_points_over_error', 'man_9.4_as_percent_over_error', 'woman_22.2_as_percent_over_error']]
    c += [[f'{100 * s:.0f}', f'{error(s):.2f}', f'{IM / error(s):.1f}', f'{IM * s / error(s):.1f}', f'{IW * s / error(s):.1f}'] for s in (.1, .2, .3, .4, .5)]
    d = [['table', 'page', 'what', 'estimate', 'standard_error', 'estimate_over_error']] + [[q['table'], q['page'], q['what'], q['estimate'], q['standard_error'], f"{float(q['estimate']) / float(q['standard_error']):.1f}"] for q in ORC]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {'1_results.tsv': a, '2_of_100_resumes.tsv': b, '3_percent_or_points.tsv': c, '4_orchestra_study.tsv': d}.items()}
def page_rows(): return [f'| {a[0].upper() + a[1:]} | {b} | {c} | {("+" if v > 0 else "\u2212")}{abs(v):g}% |' for (a, b, c), v in RES.items()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith(('| All off', '| Male', '| Female', '| Officials', '| The agency'))] == page_rows())
    ok('the two bars', (WOMAN, MAN), (2.9, -3.2)); ok('human resources', RES['officials in human resources', 'all 16', 'woman'], 9.0)
    ok('officials, agencies, resumes, shortlist', [int(DES[k]) for k in ('officials in the trial', 'agencies', 'resumes', 'places on the shortlist')], [2108, 14, 16, 5])
    ok('of 100 resumes: no name, woman, man', [round(x, 1) for x in (BASE, of_100(WOMAN), of_100(MAN))], [31.2, 32.2, 30.2])
    ok('the three groups as registered', sum(ARMS), 2018); ok('with 694 for 604', sum(ARMS) + 90, 2108)
    ok('women, all 16, from 4 minority and 12 other resumes', round((4 * RES[ALL, 'four minority candidates', 'woman'] + 12 * RES[ALL, 'twelve Anglo-Celtic candidates', 'woman']) / 16, 1), 2.9)
    ok('men, the same way', round((4 * RES[ALL, 'four minority candidates', 'man'] + 12 * RES[ALL, 'twelve Anglo-Celtic candidates', 'man']) / 16, 1), -3.4)
    ok('9.4 POINTS would be sure at every share, the report says it is not', all(sure(IM, s) for s in SHARES))
    ok('9.4 PERCENT is not sure and 22.2 percent is, as the report says, at a share of 30', (sure(IM * .3, .3), sure(IW * .3, .3)), (False, True))
    ok('orchestras: women hired, estimate over error below 1.96', round(float(ORC[-1]['estimate']) / float(ORC[-1]['standard_error']), 1), 1.3)
    from_cards = [CARD2[0][1], CARD2[1][1]]; ok('the passages of the second card are word for word', all(any(x in s.replace('\u2019', "'") for s in SAID) for x in from_cards))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
CARD2 = [('What the test found', 'The public servants reviewing the job applicants engaged in discrimination that favoured female applicants and disadvantaged male candidates.', 'disadvantaged male candidates.'),
         ('What the report advised', "the results indicate the need for caution when moving towards 'blind' recruitment processes in the Australian Public Service, as de-identification may frustrate efforts aimed at promoting diversity.", 'de-identification may frustrate efforts aimed at promoting diversity.')]
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
