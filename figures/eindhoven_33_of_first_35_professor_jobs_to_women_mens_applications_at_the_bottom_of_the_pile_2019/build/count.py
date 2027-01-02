#!/usr/bin/env python3
"""Eindhoven's women-first professor jobs: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py                      writes tables/*.tsv
  python3 build/count.py --check              counts again, compares with the tables; exit 1 on any difference
  python3 build/count.py --check ruling=FILE  also finds each Dutch passage in the ruling that you saved yourself"""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
NUM = {r['key']: int(r['value']) for r in tsv('numbers')}; HIRES = tsv('hires_july_2019_to_december_2024'); RANK = tsv('women_percent_of_each_rank_2015_2019'); PAS = {r['key']: r for r in tsv('passages')}
JOBS, WOMEN = NUM['jobs_opened'], NUM['jobs_filled_by_women']
def hired(sex): return sum(int(r[sex]) for r in HIRES if r['function'] != 'Total')
def pct(a, b): return 100 * a / b
def tables():
    a = [['what', 'number'], ['jobs_opened_from_july_1_2019', JOBS], ['filled_by_women', WOMEN], ['percent', f'{pct(WOMEN, JOBS):.1f}'], ['became_open_to_men', JOBS - WOMEN]]
    b = [['function', 'women', 'men', 'all', 'percent_women', 'percent_men']]
    for f, w, m in [(r['function'], int(r['women']), int(r['men'])) for r in HIRES if r['function'] != 'Total'] + [('All three', hired('women'), hired('men'))]: b.append([f, w, m, w + m, f'{pct(w, w + m):.1f}', f'{pct(m, w + m):.1f}'])
    c = [list(RANK[0])] + [list(r.values()) for r in RANK]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in (('1_first_35_jobs.tsv', a), ('2_hires_july_2019_to_december_2024.tsv', b), ('3_women_percent_of_each_rank_2015_2019.tsv', c))}
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('33 of 35', (WOMEN, JOBS), (33, 35)); ok('the percent that the ruling prints', round(pct(WOMEN, JOBS)), NUM['printed_percent_women']); ok('open to men', JOBS - WOMEN, NUM['jobs_that_became_open_to_men'])
    tot = next(r for r in HIRES if r['function'] == 'Total'); ok('the ranks add up to the printed total', (hired('women'), hired('men')), (int(tot['women']), int(tot['men']))); ok('hires of both sexes', (hired('women'), hired('men'), hired('women') + hired('men')), (150, 178, 328))
    ok('men, a little over half', f"{pct(hired('men'), 328):.1f}", '54.3')
    for r in HIRES: ok('printed percent, ' + r['function'], round(pct(int(r['women']), int(r['women']) + int(r['men']))), int(r['printed_percent_women']))
    ok('women among full professors in 2018', RANK[0]['2018'], '13.9'); ok('months and cap', (NUM['months_for_women_only'], NUM['cap_on_both_exceptions_percent'], NUM['extra_research_money_euros']), (6, 10, 100000))
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', f.read())).split())
        for r in PAS.values():
            if r['source_key'] == k: ok(f"{k}: passage {r['key']} is in the saved text", ' '.join(r['original'].split()) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
