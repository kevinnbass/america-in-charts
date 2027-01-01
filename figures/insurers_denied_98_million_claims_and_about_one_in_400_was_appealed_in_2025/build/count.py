#!/usr/bin/env python3
"""Appeals against insurers' denials: makes the tables from sources/ and tests every number of the page.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only. An insurer counts once in each state. A ratio uses only insurers that gave both numbers."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
INS = tsv('marketplace_insurers_2025'); MA = tsv('medicare_advantage_june_2024'); MD = tsv('maryland_investigations_2025'); WORDS = tsv('passages')
NAMES = dict(zip('AK AL AR AZ DE FL HI IA IN KS LA MI MO MS MT NC ND NE NH OH OK SC SD TN TX UT WI WV WY'.split(), 'Alaska,Alabama,Arkansas,Arizona,Delaware,Florida,Hawaii,Iowa,Indiana,Kansas,Louisiana,Michigan,Missouri,Mississippi,Montana,North Carolina,North Dakota,Nebraska,New Hampshire,Ohio,Oklahoma,South Carolina,South Dakota,Tennessee,Texas,Utah,Wisconsin,West Virginia,Wyoming'.split(',')))
CD = ['claims_denied_in_network', 'claims_denied_out_of_network']
KIND = [('claims denied and appeals filed', CD, 'claim_appeals_filed'), ('claim appeals filed and reversed in whole or part', ['claim_appeals_filed'], 'claim_appeals_reversed_in_whole_or_part'),
        ('requests before care denied and appeals filed', ['requests_before_care_denied'], 'appeals_before_care_filed'), ('appeals before care filed and reversed in whole or part', ['appeals_before_care_filed'], 'appeals_before_care_reversed_in_whole_or_part')]
def pair(below, above, state=None):
    """(insurers, sum of the lower numbers, sum of the upper number) over insurers that gave all of them as numbers"""
    a = [r for r in INS if state in (None, r['state']) and all(r[c].isdigit() for c in below + [above])]
    return len(a), sum(int(r[c]) for r in a for c in below), sum(int(r[above]) for r in a)
TOTAL = {k: pair(b, a) for k, b, a in KIND}
STATES = sorted(NAMES)
WON = {s: pair(KIND[3][1], KIND[3][2], s) for s in STATES}
def pct(a, b, d=2): return f'{100 * a / b:.{d}f}'
def tables():
    o = {'1_marketplace_2025.tsv': [['what', 'insurers_counted_once_a_state', 'first_number', 'second_number', 'second_per_100_of_the_first', 'one_in']] + [[k, n, d, a, pct(a, d), f'{d / a:.1f}'] for k, (n, d, a) in TOTAL.items()]}
    rows = [['state'] + [x for k, _, _ in KIND for x in (k + ': insurers', k + ': first number', k + ': second number', k + ': percent')]]
    for s in STATES:
        rows.append([NAMES[s]])
        for _, b, a in KIND: n, d, u = pair(b, a, s); rows[-1] += [n, d, u, pct(u, d) if d else 'none']
    o['2_marketplace_by_state_2025.tsv'] = rows
    o['3_medicare_advantage_june_2024.tsv'] = [['what', 'denied', 'appealed', 'appealed_percent', 'reversed', 'reversed_percent_of_appeals', 'place', 'address']]
    for r in MA:
        d, w, u = (int(r[k]) for k in ('initially_denied', 'appeals_reversed', 'appeals_upheld'))
        o['3_medicare_advantage_june_2024.tsv'].append([r['what'], d, w + u, pct(w + u, d, 1), w, pct(w, w + u, 1), r['place'], r['address']])
    o['4_maryland_investigations_2025.tsv'] = [['type_of_service', 'investigated', 'insurer_upheld', 'reversed_by_the_state', 'modified_by_the_state', 'insurer_reversed_itself']] + [list(r.values()) for r in MD]
    o['5_what_the_papers_say.tsv'] = [list(WORDS[0])] + [list(r.values()) for r in WORDS]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in o.items()}
def check():
    bad = []
    def ok(what, got, want=True):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('insurers once a state, states', (len({(r['state'], r['issuer_id']) for r in INS}), len(INS), len({r['state'] for r in INS})), (152, 152, 29))
    ok('the four pairs', list(TOTAL.values()), [(127, 97978176, 241596), (118, 241367, 64647), (119, 1187434, 85421), (112, 85092, 33215)])
    ok('states add up to the whole', all(sum(pair(b, a, s)[i] for s in STATES) == TOTAL[k][i] for k, b, a in KIND for i in range(3)))
    ok('UnitedHealth, nursing homes and rehabilitation', [(int(r['appeals_reversed']), int(r['appeals_reversed']) + int(r['appeals_upheld'])) for r in MA if r['what'].startswith('UnitedHealth')], [(1022, 1025), (606, 1652)])
    k = list(MD[0])[1:]; *parts, whole = [[int(r[c]) for c in k] for r in MD]
    # the report's own row on therapy has 7 investigated and only 4 with an outcome: its self-reversals add up to 168, its total says 171
    ok('Maryland: the services added up', [sum(c) for c in zip(*parts)], [446, 138, 134, 3, 168])
    ok('Maryland: the total as printed', whole, [446, 138, 134, 3, 171])
    ok('Maryland, drugs: 212 are 51, 64 and 97', [[int(r[c]) for c in k] for r in MD if r['type_of_service'].startswith('Pharmacy')], [[212, 51, 64, 0, 97]])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
