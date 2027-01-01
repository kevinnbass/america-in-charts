#!/usr/bin/env python3
"""Two trials of ovarian cancer screening: makes the tables from the official words and tables in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
WORDS = {r['name']: r['words'] for r in rows('passages.tsv')}
def say(name, pattern):
    """the numbers in an official sentence"""
    m = re.search(pattern, WORDS[name]); assert m, (name, pattern)
    return [float(x) if '.' in x else int(re.sub('[, ]', '', x)) for x in m.groups()]
N = r'([\d, ]*\d)'
US = dict(zip(('screened', 'usual'), say('us_assigned', rf'n = {N}\) or usual care \(n = {N}\)')))
US['alarms'], US['operated'] = say('us_surgery', rf'Of the {N} women with false-positive results, {N} underwent')
US['complications'], = say('us_surgery', rf'surgical follow-up, {N} women experienced at least one serious')
US['ovaries'] = say('us_surgery', rf'total of {N} women in the intervention group \([\d.]+%\) and {N} in the usual')
US['median'], US['rate_s'], US['deaths_s'], US['rate_u'], US['deaths_u'], US['ratio'], US['low'], US['high'] = say('us_deaths_17', r'median of (\d+) years.*?rate of ([\d.]+) deaths.*?\((\d+) ovarian.*?and ([\d.]+) deaths.*?\((\d+) ovarian.*?rate ratio, ([\d.]+); 95% CI, ([\d.]+)–([\d.]+)')
US['early_s'], US['early_rate_s'], US['early_u'], US['early_rate_u'] = say('us_deaths_12', r'caused (\d+) deaths \(([\d.]+).*?and (\d+) deaths \(([\d.]+)')
UK = {r['group']: {k: int(v) for k, v in r.items() if k != 'group'} for r in rows('uk_trial_tables_2_and_3.tsv')}
OPS = rows('operations_without_cancer.tsv')
COUNTED = {r['group']: [int(r['women_with_an_ovary_counted']), int(r['ovarian_cancer_deaths_median_12.4_years'])] for r in rows('american_trial_women_counted.tsv')}
NAMES = {'blood_test_first': 'Yearly blood test, ultrasound if needed', 'ultrasound': 'Yearly ultrasound', 'no_screening': 'No screening'}
def early(g): return UK[g]['stage_1_cancers'] + UK[g]['stage_2_cancers']
def per(n, g): return f"{10000 * n / UK[g]['women']:.2f}"
def whole(n, g): return round(10000 * n / UK[g]['women'])
def tables():
    a = [['group', 'women_assigned', 'women_with_an_ovary_counted', 'ovarian_cancer_deaths_median_12.4_years', 'deaths_per_10000_person_years', f'ovarian_cancer_deaths_median_{US["median"]}_years', 'deaths_per_10000_person_years', 'false_alarms', 'surgery_after_a_false_alarm', 'of_them_with_a_serious_complication'],
         ['offered_screening', US['screened'], COUNTED['offered_screening'][0], US['early_s'], US['early_rate_s'], US['deaths_s'], US['rate_s'], US['alarms'], US['operated'], US['complications']],
         ['usual_care', US['usual'], COUNTED['usual_care'][0], US['early_u'], US['early_rate_u'], US['deaths_u'], US['rate_u'], 'not given', 'not given', 'not given']]
    b = [['group', 'women', 'stage_1_or_2_cancers', 'per_10000_women', 'all_ovarian_and_tubal_cancers', 'deaths', 'per_10000_women']] + [[g, UK[g]['women'], early(g), per(early(g), g), UK[g]['all_cancers'], UK[g]['deaths'], per(UK[g]['deaths'], g)] for g in UK]
    c = [['trial_and_group', 'women_without_ovarian_cancer', 'operated_on', 'percent', 'with_major_complication', 'percent_of_operated']]
    for r in OPS: n, o, m = int(r['women_without_ovarian_cancer']), int(r['operated_on']), int(r['with_major_complication']); c.append([r['trial_and_group'], n, o, f'{100 * o / n:.2f}', m, f'{100 * m / o:.1f}'])
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {'1_american_trial.tsv': a, '2_british_trial.tsv': b, '3_operations_on_women_without_the_cancer.tsv': c}.items()}
def page_rows():
    u = US; o = [f'| Women assigned | {u["screened"]:,} | {u["usual"]:,} |', f'| Of them with at least one ovary, counted in the first report | {COUNTED["offered_screening"][0]:,} | {COUNTED["usual_care"][0]:,} |', f'| Ovarian cancer deaths, median 12.4 years | {u["early_s"]} | {u["early_u"]} |', f'| Ovarian cancer deaths, median {u["median"]} years | {u["deaths_s"]} | {u["deaths_u"]} |',
         f'| The same per 10,000 women and year | {u["rate_s"]} | {u["rate_u"]} |', f'| Women with a false alarm | {u["alarms"]:,} | not given |', f'| Surgery after a false alarm | {u["operated"]:,} | not given |', f'| At least one serious complication of it | {u["complications"]} | not given |', f'| Ovary removal for any reason, as reported | {u["ovaries"][0]:,} | {u["ovaries"][1]:,} |']
    o += [f'| {NAMES[g]} | {UK[g]["women"]:,} | {early(g)} | {per(early(g), g)} | {UK[g]["deaths"]} | {per(UK[g]["deaths"], g)} |' for g in UK]
    for l in tables()['3_operations_on_women_without_the_cancer.tsv'].splitlines()[1:]: n, w, x, p, m, q = l.split('\t'); o.append(f'| {n} | {int(w):,} | {int(x):,} | {p}% | {m} | {q}% |')
    return o
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the three tables on the page', [l for l in page if l.startswith('| ') and not l.startswith('| Group') and not l.startswith('| American')] == page_rows())
    ok('false alarms, surgery, complications', [US[k] for k in ('alarms', 'operated', 'complications')], [3285, 1080, 163])
    ok('American deaths, screening and usual care', [US['deaths_s'], US['deaths_u'], US['median']], [246, 209, 17])
    ok('rate ratio and its range', [US['ratio'], US['low'], US['high']], [1.18, .98, 1.4])
    a = next(r for r in OPS if r['trial_and_group'].startswith('United')); ok('the evidence review has the same three numbers', [int(a[k]) for k in ('false_alarms', 'operated_on', 'with_major_complication')], [3285, 1080, 163])
    ok('British deaths and women, sentence against table', say('uk_deaths', rf'disease: (\d+) \([\d.]+%\) of {N} in the MMS group, (\d+) \([\d.]+%\) of {N} in the USS group, and (\d+) \([\d.]+%\) of {N} in'), [UK[g][k] for g in ('blood_test_first', 'ultrasound', 'no_screening') for k in ('deaths', 'women')])
    ok('first American deaths, sentence against table', [US['early_s'], US['early_u']], [v[1] for v in COUNTED.values()])
    ok('stages add up to all cancers', all(sum(v for k, v in UK[g].items() if k.startswith('stage')) == UK[g]['all_cancers'] for g in UK))
    ok('more early cancers, percent, as printed', say('uk_stage', r'was ([\d.]+)%'), [39.2])
    ok('the same out of the numbers of women, within 1 point', abs(100 * (early('blood_test_first') / UK['blood_test_first']['women'] / (early('no_screening') / UK['no_screening']['women']) - 1) - 39.2) < 1)
    ok('per 10,000 women, early cancers and deaths', [whole(x, g) for g in ('no_screening', 'blood_test_first') for x in (early(g), UK[g]['deaths'])], [28, 61, 39, 58])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
