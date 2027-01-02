#!/usr/bin/env python3
"""One fact asked two ways (Pew, 2011): makes the tables from the rows and passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the passages; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {(r['question'], r['group']): [int(r[k]) for k in ('good', 'bad', 'no_difference')] for r in read('pew_2011_answers.tsv')}
WORDS = {r['key']: r['words'] for r in read('pew_2011_passages.tsv')}
ASKED = {'women_ahead': 1374, 'men_behind': 768}
def margin(q):
    """95 percent margin for one group, points: simple random sample, widened as Pew's own 2.7 points for all 2,142 people is"""
    plain = lambda n: 196 * (.25 / n) ** .5; return 2.7 / plain(2142) * plain(ASKED[q])
BOTH = [g for q, g in ROWS if q == 'men_behind']
def tables():
    a = [['group', 'good_when_women_ahead', 'bad_when_women_ahead', 'no_difference_when_women_ahead', 'good_when_men_behind', 'bad_when_men_behind', 'no_difference_when_men_behind', 'bad_points_apart']]
    a += [[g] + ROWS['women_ahead', g] + ROWS['men_behind', g] + [ROWS['men_behind', g][1] - ROWS['women_ahead', g][1]] for g in BOTH]
    b = [['question', 'group', 'good', 'bad', 'no_difference', 'not_shown']] + [[q, g] + v + [100 - sum(v)] for (q, g), v in ROWS.items()]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_same_fact_two_questions.tsv', a), ('2_every_printed_answer.tsv', b))}
def page_rows(): return [f'| {g} | {ROWS["women_ahead", g][0]} | **{ROWS["women_ahead", g][1]}** | {ROWS["women_ahead", g][2]} | {ROWS["men_behind", g][0]} | **{ROWS["men_behind", g][1]}** | {ROWS["men_behind", g][2]} |' for g in BOTH]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got} wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', [l for l in page.splitlines() if l.startswith(tuple(f'| {g} |' for g in BOTH))] == page_rows())
    ok('women ahead, all adults', ROWS['women_ahead', 'All'], [52, 7, 39]); ok('men behind, all adults', ROWS['men_behind', 'All'], [12, 46, 38])
    ok('the same answers in the report\'s sentences', all(s in WORDS[k] for k, v in (('answers_women_ahead', ('52%', '39%', '7%')), ('answers_men_behind', ('46%', '12%', '38%'))) for s in v))
    ok('men', [ROWS[q, 'Men'] for q in ('women_ahead', 'men_behind')], [[50, 5, 45], [14, 43, 39]]); ok('women', [ROWS[q, 'Women'] for q in ('women_ahead', 'men_behind')], [[55, 9, 34], [10, 50, 37]])
    ok('no row above 100 percent', all(sum(v) <= 100 for v in ROWS.values()))
    a, b = WORDS['question_women_ahead'], WORDS['question_men_behind']; ok('the questions differ only in their first sentence', a.split('. ', 1)[1] == b.split('. ', 1)[1] and a != b)
    ok('both questions stand on the page', a in page and b in page); ok('people asked', all(s in WORDS['who_was_asked'] for s in ('1,374', '768', 'March 15-22', 'March 23-29')) and 1374 + 768 == 2142)
    ok('margins for the two groups, our arithmetic', [round(margin(q), 1) for q in ASKED], [3.4, 4.5])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
