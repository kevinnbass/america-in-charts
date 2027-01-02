#!/usr/bin/env python3
"""The slap, 1968 to 1994: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers in words; exit 1 on any difference"""
import csv, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def num(v): return int(v) if v.isdigit() else None
YEARS = {int(q['year']): (int(q['adults_asked']), num(q['husband_slaps_wife_percent']), num(q['wife_slaps_husband_percent'])) for q in tsv('surveys_1968_1994.tsv')}
SEX = {q['who_answered']: (int(q['husband_slaps_wife_percent']), int(q['wife_slaps_husband_percent'])) for q in tsv('men_and_women_1968.tsv')}
NY = {(q['act'].split()[0], q['question'].split()[0]): tuple(int(q[k]) for k in ('yes_percent', 'no_percent', 'dont_know_percent')) for q in tsv('new_york_2000_table_3_1_slap.tsv')}
def give(p, n): return 1.96 * math.sqrt(p * (100 - p) / n)   # 95 percent, as for a simple random sample
def tables():
    g = lambda p, n: '' if p is None else f'{give(p, n):.1f}'
    t = {'1_four_surveys.tsv': [['year', 'adults_asked', 'husband_slaps_wife', 'give_or_take', 'wife_slaps_husband', 'give_or_take']] + [[y, n, h, g(h, n), 'not given' if w is None else w, g(w, n)] for y, (n, h, w) in YEARS.items()],
         '2_men_and_women_1968.tsv': [['who_answered', 'husband_slaps_wife', 'wife_slaps_husband']] + [[k, *v] for k, v in SEX.items()] + [['middle_of_the_two', *(sum(v[i] for v in SEX.values()) / 2 for i in (0, 1))]],
         '3_new_york_2000.tsv': [['who_slaps', 'question', 'yes', 'no', 'dont_know']] + [[a, {'against': 'against the law', 'domestic': 'domestic violence'}[q], *v] for (a, q), v in NY.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('husband slaps wife', [v[1] for v in YEARS.values()], [21, 13, 12, 10]); ok('wife slaps husband', [v[2] for v in YEARS.values()], [22, None, None, 22])
    ok('adults asked', [v[0] for v in YEARS.values()], [1176, 6002, 1970, 524])
    word = ' '.join(q['words'] for q in tsv('passages.tsv')); ok('the same numbers stand in the passages', re.findall(r'(\d+)% in (\d{4})', word), [('21', '1968'), ('13', '1985'), ('12', '1992'), ('10', '1994'), ('22', '1968')])
    ok('the author: 20 in 1968, half of it by 1995', '(20%), but it declined to half that by 1995' in word)
    ok('men and women in the middle are close to the whole survey', [sum(v[i] for v in SEX.values()) / 2 for i in (0, 1)], [20.5, 22.5])
    ok('the gap of 1994 is larger than chance', (22 - 10) > 2 * (give(22, 524) + give(10, 524)) / 2)
    ok('New York, against the law', [NY['husband', 'against'], NY['wife', 'against']], [(64, 7, 29), (40, 17, 43)]); ok('every row of New York adds up to 100', [sum(v) for v in NY.values()], [100] * 4)
    ok('New York, domestic violence', [NY['husband', 'domestic'][0], NY['wife', 'domestic'][0]], [91, 82])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
