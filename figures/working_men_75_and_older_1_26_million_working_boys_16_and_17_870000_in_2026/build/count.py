#!/usr/bin/env python3
"""Men of 75 and older and boys of 16 and 17 with a job: makes the tables from sources/monthly_survey_count.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/monthly_survey_count.tsv', encoding='utf-8') as f: ROWS = list(csv.DictReader(f, delimiter='\t'))
D = {(int(r['year']), int(r['month']), r['sex'], r['age']): r for r in ROWS}; MONTHS = sorted({k[:2] for k in D})
OLD, BOY, GIRL, OLDW = ('men', '75+'), ('men', '16-17'), ('women', '16-17'), ('women', '75+'); GROUPS = (OLD, BOY, GIRL, OLDW)
LAST = [m for m in MONTHS if (2025, 12) <= m <= (2026, 11)]; PERIODS = [str(y) for y in range(2000, 2026)] + ['2026']
def ms(p): return LAST if p == '2026' else [m for m in MONTHS if m[0] == int(p)]  # "2026" is the twelve months from December 2025 to November 2026
def mean(months, g, col): return sum(int(D[m + g][col]) for m in months) / len(months)
def jobs(p, g): return mean(ms(p), g, 'with_a_job')
def share(p, g): return 100 * jobs(p, g) / mean(ms(p), g, 'people')
def th(x): return int(x / 1000 + .5)
def gap(m): return int(D[m + OLD]['with_a_job']) - int(D[m + BOY]['with_a_job'])
def july(y, g, col): return int(D[(y, 7) + g][col])
def pool(ys, g, what): return 100 * sum(july(y, g, what + '_with_a_job') for y in ys) / sum(july(y, g, what) for y in ys)
def tables():
    n = ('men_75_and_older', 'boys_16_and_17', 'girls_16_and_17', 'women_75_and_older'); T = {}
    T['1_with_a_job_every_year.tsv'] = [['year', 'months'] + [f'{x}_with_a_job_thousands' for x in n] + [f'{x}_percent_with_a_job' for x in n] + [f'{x}_all_thousands' for x in n]] + [[p, len(ms(p))] + [th(jobs(p, g)) for g in GROUPS] + [f'{share(p, g):.1f}' for g in GROUPS] + [th(mean(ms(p), g, 'people')) for g in GROUPS] for p in PERIODS]
    T['2_last_twelve_months.tsv'] = [['year', 'month', 'men_75_and_older_with_a_job_thousands', 'boys_16_and_17_with_a_job_thousands', 'boys_16_and_17_looking_thousands']] + [[*m, th(int(D[m + OLD]['with_a_job'])), th(int(D[m + BOY]['with_a_job'])), th(int(D[m + BOY]['looking_for_a_job']))] for m in LAST]
    T['3_july_work_and_school_16_and_17.tsv'] = [['july_of', 'men_75_and_older_with_a_job_thousands', 'boys_with_a_job_thousands', 'boys_percent_with_a_job', 'boys_percent_in_school', 'boys_in_school_percent_with_a_job', 'boys_not_in_school_percent_with_a_job', 'girls_percent_with_a_job', 'girls_percent_in_school']] + [[y, th(july(y, OLD, 'with_a_job')), th(july(y, BOY, 'with_a_job')), f"{100 * july(y, BOY, 'with_a_job') / july(y, BOY, 'people'):.1f}", f"{in_school(y, BOY):.1f}", f"{pool([y], BOY, 'in_school'):.1f}", f"{pool([y], BOY, 'not_in_school'):.1f}", f"{100 * july(y, GIRL, 'with_a_job') / july(y, GIRL, 'people'):.1f}", f"{in_school(y, GIRL):.1f}"] for y in range(2000, 2027)]
    c = ('with_a_job', 'employee', 'self_employed', 'unpaid_in_family_business', 'usually_35_hours_or_more', 'in_stores', 'in_construction', 'in_farming')
    T['4_kind_of_work.tsv'] = [['year', 'group'] + [x + '_thousands' for x in c]] + [[p, f'{g[0]} {g[1]}'] + [th(mean(ms(p), g, x)) if D[ms(p)[0] + g][x] else '' for x in c] for p in ('2000', '2010', '2026') for g in GROUPS[:2]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def in_school(y, g): a, b = july(y, g, 'in_school'), july(y, g, 'not_in_school'); return 100 * a / (a + b)
def page_rows(): return [f'| {p} | {th(jobs(p, OLD)) * 1000:,} | {th(jobs(p, BOY)) * 1000:,} | {share(p, OLD):.1f}% | {share(p, BOY):.1f}% | {th(jobs(p, GIRL)) * 1000:,} | {share(p, GIRL):.1f}% |' for p in PERIODS]
def facts():
    b26 = mean(LAST, BOY, 'people')
    return [('men 75 and older with a job, thousands, 2000, 2010, 2026', [th(jobs(p, OLD)) for p in ('2000', '2010', '2026')], [456, 688, 1258]),
        ('boys 16 and 17 with a job, thousands, 2000, 2010, 2026', [th(jobs(p, BOY)) for p in ('2000', '2010', '2026')], [1405, 675, 870]),
        ('boys for every man in 2000', round(jobs('2000', BOY) / jobs('2000', OLD), 1), 3.1),
        ('first year with more men than boys, and every year since', [p for p in PERIODS if jobs(p, OLD) > jobs(p, BOY)], [str(y) for y in range(2010, 2027)]),
        ('shares of the men, percent', [round(share(p, OLD), 1) for p in ('2000', '2026')], [7.8, 10.4]), ('shares of the boys, percent', [round(share(p, BOY), 1) for p in ('2000', '2026')], [34.2, 18.8]), ('shares of the girls, percent', [round(share(p, GIRL), 1) for p in ('2000', '2026')], [35.2, 22.5]),
        ('all men 75 and older, thousands', [th(mean(ms(p), OLD, 'people')) for p in ('2000', '2026')], [5850, 12116]), ('all boys 16 and 17, thousands', [th(mean(ms(p), BOY, 'people')) for p in ('2000', '2026')], [4108, 4637]),
        ('boys with a job at the share of 2000, thousands', th(b26 * share('2000', BOY) / 100), 1586), ('men with a job at the share of 2000, thousands', th(mean(LAST, OLD, 'people') * share('2000', OLD) / 100), 944),
        ('boys looking for a job, thousands, last twelve months', th(mean(LAST, BOY, 'looking_for_a_job')), 174),
        ('boys in school in July, percent, 2000 and 2026', [round(in_school(y, BOY)) for y in (2000, 2026)], [31, 62]),
        ('boys not in school in July with a job, percent, 2000-2002 and 2024-2026', [round(pool(ys, BOY, 'not_in_school')) for ys in ((2000, 2001, 2002), (2024, 2025, 2026))], [46, 33]),
        ('men who work for themselves, and for an employer, thousands', [th(mean(LAST, OLD, c)) for c in ('self_employed', 'employee')], [471, 782]), ('boys who work for an employer, thousands', th(mean(LAST, BOY, 'employee')), 842),
        ('men who usually work 35 hours or more, thousands', th(mean(LAST, OLD, 'usually_35_hours_or_more')), 567), ('men in stores, construction, farming, thousands', [th(mean(LAST, OLD, c)) for c in ('in_stores', 'in_construction', 'in_farming')], [154, 107, 96]),
        ('months of the last twelve with more boys than men', sum(gap(m) < 0 for m in LAST), 0), ('last month with more boys than men', max(m for m in MONTHS if gap(m) < 0), (2024, 7)), ('months in the files', len(MONTHS), 322),
        ('old women and girls with a job, thousands', [th(jobs('2026', g)) for g in (OLDW, GIRL)], [1043, 1024])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: pin = dict(reversed(l.split()) for l in f)
    with open(f'{ROOT}/sources/monthly_survey_count.tsv', 'rb') as f: ok('the monthly count is unchanged', hashlib.sha256(f.read()).hexdigest() == pin['sources/monthly_survey_count.tsv'])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the table on the page', [l for l in page if re.match(r'\| 20\d\d \| [\d,]+ \|', l)] == page_rows())
    for f in facts(): ok(*f)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
