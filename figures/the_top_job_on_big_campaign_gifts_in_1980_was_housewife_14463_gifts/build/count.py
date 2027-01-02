#!/usr/bin/env python3
"""Housewives on campaign gifts: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            counts again; exit 1 on any difference
  python3 build/count.py --fec80 itcont.txt counts the FEC's own file of 1979-1980 and compares it with sources/"""
import csv, gzip, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules import GROUPS, answered
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    o = gzip.open if n.endswith('.gz') else open
    with o(f'{ROOT}/sources/{n}', 'rt', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def sort(rows, col):
    r = {'gifts': 0, 'answered': 0, **{g: 0 for g in GROUPS}}
    for q in rows:
        n = int(q[col]); r['gifts'] += n
        if answered(q['entry']):
            r['answered'] += n
            for g, f in GROUPS.items(): r[g] += n * f(q['entry'])
    return r
E80, E24 = tsv('entries_1980_gifts_of_500_dollars_or_more.tsv.gz'), tsv('entries_2024_gifts_of_2000_dollars_or_more.tsv.gz')
A, B, K = sort(E80, 'gifts_500_or_more'), sort(E24, 'gifts_2000_or_more'), sort(E80, 'gifts_1000_or_more')
def pct(r, g): return 100 * r[g] / r['answered']
COM, SAME, EARLY, SPLIT = tsv('homemaker_gifts_by_committee_1980.tsv'), {q['group']: q for q in tsv('same_last_name_1980.tsv')}, tsv('counts_by_cycle_1980_to_1988.tsv'), tsv('splits_2024.tsv')
CPI = {q['year']: float(q['consumer_price_index_1982_84_is_100']) for q in tsv('consumer_price_index.tsv')}
NAMES = {'homemaker': 'housewife or homemaker', 'retired': 'retired', 'lawyer': 'lawyer or attorney', 'not_employed': 'not employed or unemployed'}
COL = 'another_first_name_with_the_same_last_name_city_and_state_gave_500_or_more_to_the_same_committee'
WIDE = {'oil': r'\bOIL\b|PETROLEUM|GEOLOG', 'real estate and building': r'REAL ESTATE|REALTOR|DEVELOPER|BUILDER|CONTRACTOR', 'investments': r'INVEST', 'bosses and managers': r'EXECUTIVE|PRESIDENT|CHAIRMAN|BUSINESS ?MAN|DIRECTOR|MANAGER|OWNER', 'self-employed': r'SELF', 'farm and ranch': r'FARM|RANCH', 'doctors and dentists': r'PHYSICIAN|DOCTOR|SURGEON|^M ?\.?D\.?$|DENTIST'}
def wide(w): return sum(int(q['gifts_500_or_more']) for q in E80 if re.search(WIDE[w], q['entry']))
def party(p): return sum(int(q['homemaker_gifts']) for q in COM if q['party'] == p), sum(int(q['gifts_with_an_answer']) for q in COM if q['party'] == p)
def tables():
    t = {'1_answers_on_big_gifts_1980_and_2024.tsv': [['answer', 'gifts_1980', 'of_100_answered_1980', 'gifts_2024', 'of_100_answered_2024']] + [[NAMES[g], A[g], f'{pct(A, g):.1f}', B[g], f'{pct(B, g):.1f}'] for g in GROUPS] + [['all gifts with an answer', A['answered'], '100', B['answered'], '100'], ['all gifts', A['gifts'], '', B['gifts'], '']],
         '2_every_election_1980_to_1988.tsv': [['election', 'gifts_with_an_answer'] + list(GROUPS) + ['homemaker_of_100']] + [[q['cycle'], q['gifts_with_an_answer']] + [q[g] for g in GROUPS] + [f"{100 * int(q['homemaker']) / int(q['gifts_with_an_answer']):.1f}"] for q in EARLY],
         '3_committees_with_the_most_gifts_from_housewives_1980.tsv': [['committee', 'party', 'gifts_from_housewives']] + [[q['committee'], q['party'], q['homemaker_gifts']] for q in COM[:15]],
         '4_by_party_of_the_committee.tsv': [['year', 'party', 'gifts_with_an_answer', 'homemaker', 'homemaker_of_100', 'not_employed_of_100']] + [['1980', n, party(p)[1], party(p)[0], f'{100 * party(p)[0] / party(p)[1]:.1f}', ''] for n, p in (('Republican', 'REP'), ('Democratic', 'DEM'))] + [['2024', q['part'], q['gifts_with_an_answer'], q['homemaker'], f"{100 * int(q['homemaker']) / int(q['gifts_with_an_answer']):.1f}", f"{100 * int(q['not_employed']) / int(q['gifts_with_an_answer']):.1f}"] for q in sorted(SPLIT, key=lambda q: q['part'] != 'Republican') if q['part'] in ('Republican', 'Democratic')],
         '5_same_last_name_and_city_1980.tsv': [['answer', 'gifts', 'somebody_else_of_that_name_gave_to_the_same_committee', 'nobody_else_did', 'nobody_else_percent']] + [[NAMES[g], n, s, n - s, f'{100 * (n - s) / n:.1f}'] for g in ('homemaker', 'retired', 'lawyer') for n, s in [(int(SAME[g]['gifts']), int(SAME[g][COL]))]]}
    t['6_other_lines_of_work_in_wide_groups_1980.tsv'] = [['line_of_work', 'gifts_of_500_or_more']] + [[NAMES['homemaker'], A['homemaker']]] + [[w, wide(w)] for w in sorted(WIDE, key=wide, reverse=True)]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('1980: gifts, with an answer, four answers', list(A.values()), [171085, 133681, 14463, 8174, 6780, 115])
    ok('2024: gifts, with an answer, four answers', list(B.values()), [555434, 535185, 10586, 87475, 37160, 73886])
    ok('of 100, 1980', [f'{pct(A, g):.1f}' for g in GROUPS], ['10.8', '6.1', '5.1', '0.1']); ok('of 100, 2024', [f'{pct(B, g):.1f}' for g in GROUPS], ['2.0', '16.3', '6.9', '13.8'])
    ok('one in nine and one in 50', (int(A['answered'] / A['homemaker']), int(B['answered'] / B['homemaker'])), (9, 50))
    ok('housewives to lawyers, 1980', f"{A['homemaker'] / A['lawyer']:.2f}", '2.13'); ok('not employed to homemaker, 2024', f"{B['not_employed'] / B['homemaker']:.2f}", '6.98')
    ok('no single answer stands on more gifts in 1980', max((int(q['gifts_500_or_more']), q['entry']) for q in E80 if answered(q['entry']) and not GROUPS['homemaker'](q['entry'])), (7895, 'RETIRED'))
    ok('no wide group of other work stands on half as many', max(wide(w) for w in WIDE) * 2 < A['homemaker'])
    ok('gifts of $1,000 or more in 1980', (K['homemaker'], K['retired'], K['lawyer'], K['answered']), (8219, 3503, 2939, 63468))
    ok('Bush and Carter', [(q['committee'][:13], int(q['homemaker_gifts'])) for q in COM[:2]], [('GEORGE BUSH F', 1457), ('CARTER/MONDAL', 1159)])
    ok('the committees add up', (sum(int(q['homemaker_gifts']) for q in COM), sum(int(q['gifts_with_an_answer']) for q in COM)), (A['homemaker'], A['answered']))
    ok('by party, 1980', (party('REP'), party('DEM')), ((7349, 56359), (4366, 43855)))
    h = SAME['homemaker']; ok('nobody else of that last name and city', f"{100 * (1 - int(h[COL]) / int(h['gifts'])):.1f}", '44.7')
    ok('givers by name and state', [int(SAME['people_' + g]['gifts']) for g in ('homemaker', 'retired', 'lawyer')], [12263, 6375, 5697])
    ok('the top answer of the three in each election', [max(('homemaker', 'retired', 'lawyer'), key=lambda g: int(q[g])) for q in EARLY], ['homemaker', 'homemaker', 'retired', 'homemaker', 'homemaker'])
    ok('the parts of 2024 add up', all(sum(int(q[g]) for q in SPLIT if q['split_by'] == s) == B[g] for g in GROUPS for s in ('committee party', 'way')))
    ok('$500 of 1980 in 2024', f"{500 * CPI['2024'] / CPI['1980']:.0f}", '1904')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def fec80(path):
    c = {}
    for s in open(path, encoding='latin-1'):
        p = s.rstrip('\n').split('|')
        if p[5] in ('15', '15C', '15E') and float(p[14] or 0) >= 500: e = p[11].strip().upper(); c[e] = c.get(e, 0) + 1
    same = c == {q['entry']: int(q['gifts_500_or_more']) for q in E80}; print('the FEC file and sources/ agree' if same else 'DIFFERENT'); return not same
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--fec80' in sys.argv: sys.exit(fec80(sys.argv[sys.argv.index('--fec80') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
