#!/usr/bin/env python3
"""Makes the tables from sources/ (numbers and words copied from the papers in sources.tsv) and tests every number of the post.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a table has changed
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
JOBS = tsv('report_tables_4_and_5'); WORK = {r['group']: [int(r[k]) for k in list(r)[1:]] for r in tsv('people_at_work')}
RATE = {r['month']: [float(r[k]) for k in list(r)[1:]] for r in tsv('unemployment_2009')}; WORDS = [r['words'] for r in tsv('words')]; MEN = tsv('men_in_the_order')
def say(start, pattern):
    w = [x for x in WORDS if start in x]; assert len(w) == 1, start
    return float(re.search(pattern, w[0]).group(1).replace(',', ''))
LOST_W = say('roughly 20%', r'roughly (\d+)%'); NEW_W = say('roughly 42%', r'roughly (\d+)%'); LOST_M, NEW_M = 100 - LOST_W, 100 - NEW_W
TOTAL = JOBS[-1]; ALL, FOR_W = int(TOTAL['new_jobs']), int(TOTAL['new_jobs_for_women'])
PEW = say('5.4 million', r'or (\d+)%'); GAIN = say('768,000', r'gained ([\d,]+) jobs'); MORE = say('218,000', r'lost ([\d,]+) jobs')
END = {g: -v[3] for g, v in WORK.items()}; FEWER = {g: -v[4] for g, v in WORK.items()}   # the changes as the table prints them
def tables():
    a = [['industry', 'women_percent_of_workers', 'new_jobs_forecast_end_of_2010', 'for_women', 'for_men_our_subtraction']]
    for r in JOBS: a.append([r['industry'], r['women_percent_of_workers'], r['new_jobs'], r['new_jobs_for_women'], int(r['new_jobs']) - int(r['new_jobs_for_women'])])
    b = [['what', 'men', 'women', 'unit', 'cutoff', 'how_counted', 'source']]
    b += [['payroll jobs lost', f'about {LOST_M:.0f}', f'roughly {LOST_W:.0f}', 'percent', 'November 2007 to November 2008', "the report's share for women; men by our subtraction", 1],
          ['new jobs forecast', f'about {NEW_M:.0f}', f'roughly {NEW_W:.0f}', 'percent', 'last quarter of 2010, a model plan before the law', "each industry's jobs split by its share of women; men by our subtraction", 1],
          ['new jobs forecast', ALL - FOR_W, FOR_W, 'jobs', 'last quarter of 2010, a model plan before the law', 'the same', 1],
          ['unemployed', RATE['March 2009'][1], RATE['March 2009'][2], 'percent', 'March 2009', 'household survey, seasonally adjusted', 2],
          ['payroll jobs lost', f'{PEW:.0f}', f'{100 - PEW:.0f}', 'percent', 'December 2007 to June 2009', "Pew's share for men; women by our subtraction", 5],
          ['payroll jobs after the recession', f'+{GAIN:.0f}', f'-{MORE:.0f}', 'jobs', 'June 2009 to May 2011', 'Pew', 5],
          ['fewer people at work', END['men'] * 1000, END['women'] * 1000, 'people', 'December 2007 to June 2009', 'household survey, the change as printed', 6],
          ['fewer people at work', FEWER['men'] * 1000, FEWER['women'] * 1000, 'people', 'December 2007 to September 2012', 'household survey, the change as printed', 6]]
    c = [['number', 'sentence', 'about_jobs_lost_by_men']] + [list(r.values()) for r in MEN]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {'1_new_jobs_by_industry.tsv': a, '2_every_number_with_its_cutoff.tsv': b, '3_every_sentence_on_men_or_sons_in_the_order.tsv': c}.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    ok('new jobs and those for women', (ALL, FOR_W), (3675000, 1529000)); ok('for men', ALL - FOR_W, 2146000)
    ok('women, percent, by division', round(100 * FOR_W / ALL, 1), 41.6); ok('men, percent, by division', round(100 * (ALL - FOR_W) / ALL, 1), 58.4)
    ok('the 14 industries add up to women\'s total', sum(int(r['new_jobs_for_women']) for r in JOBS[:-1]), FOR_W)
    ok('the 14 industries add up to all jobs but for rounding', ALL - sum(int(r['new_jobs']) for r in JOBS[:-1]), 1000)
    ok('jobs times share of women, each industry within 1,000 per point of rounding', [r['industry'] for r in JOBS[:-1] if abs(int(r['new_jobs']) * int(r['women_percent_of_workers']) / 100 - int(r['new_jobs_for_women'])) > int(r['new_jobs']) * .005 + 1000], [])
    ok('shares on the card', (LOST_M, LOST_W, NEW_M, NEW_W), (80, 20, 58, 42)); ok('women among all payroll workers', int(TOTAL['women_percent_of_workers']), 49)
    ok('unemployed in March 2009', RATE['March 2009'], [8.6, 9.6, 7.6]); ok('Pew', (PEW, GAIN, MORE), (71, 768000, 218000))
    ok('5.4 of 7.5 million is near 71 percent', abs(100 * 5.4 / 7.5 - PEW) <= 1.2, True)
    ok('fewer at work, September 2012', FEWER, {'men': 2555, 'women': 743}); ok('fewer at work, June 2009', END, {'men': 4615, 'women': 1653})
    ok('printed change against the levels, off by thousands', {g: (v[0] - v[1] + v[3], v[0] - v[2] + v[4]) for g, v in WORK.items()}, {'men': (0, 0), 'women': (2, 2)})
    ok('sentences on men or sons in the order', len(MEN), 4); ok('of them on lost jobs', sum(r['about_jobs_lost_by_men'] != 'no' for r in MEN), 0)
    print('all good' if not bad else f'{len(bad)} BAD'); return 1 if bad else 0
if __name__ == '__main__':
    if sys.argv[1:] != ['--check']:
        os.makedirs(ROOT + '/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check())
