#!/usr/bin/env python3
"""Cancer kills Americans at the lowest rate since 1909: makes the tables from the saved official files.
  python3 build/count.py                    writes tables/*.tsv from sources/
  python3 build/count.py --check            makes them again, compares, and checks selected figures
  python3 build/count.py --check --papers FOLDER   the same from a folder with the original downloads, and checks eight text excerpts and two PDF headers"""
import csv, html, json, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS = sys.argv[sys.argv.index('--papers') + 1] if '--papers' in sys.argv else None
S, T = PAPERS or os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
rows = lambda n: list(csv.DictReader(open(os.path.join(S, n), encoding='utf-8-sig')))
fall = lambda a, b: 100 * (b - a) / a

def rate():
    """year -> deaths per 100,000, adjusted for age. 1900 to 2018 from the long file, 2019 to 2024 from the newer one; 2018 stands in both"""
    old = {int(r['year']): float(r['age_adjusted_death_rate']) for r in rows('nchs_major_causes_since_1900.csv') if r['leading_causes'] == 'Cancer'}
    new = {int(r['time_period']): float(r['estimate']) for r in rows('nchs_dqs_cancer_by_sex_age.csv') if r['group'] == 'Total' and r['estimate_type'].endswith('age adjusted')}
    assert old[2018] == new[2018]
    return {**new, **old}

def seer(name):
    """sex -> year -> (rate, deaths). 1 both, 2 men, 3 women"""
    d = json.load(open(os.path.join(S, name), encoding='utf-8')); d = json.loads(d) if isinstance(d, str) else d
    return {k.split('_')[0]: {int(r[0]): (float(r[1]), int(r[-1])) for r in v['data_series']} for k, v in d['data'].items()}

def people():
    out = {}
    for r in csv.reader(open(os.path.join(S, 'census_population_by_age_1991.csv'), encoding='utf-8-sig')):
        if len(r) > 2 and r[0] == 'July 1, 1991': out[r[1].strip()] = int(r[2])
    a = {k: v for k, v in out.items() if k != 'All Age'}; old = sum(v for k, v in a.items() if int(re.match(r'\d+', k)[0]) >= 65)
    b = {int(r['AGE']): int(r['POPESTIMATE2024']) for r in rows('census_population_by_age_2024.csv') if r['SEX'] == '0'}
    assert sum(a.values()) == out['All Age'] and sum(v for k, v in b.items() if k < 999) == b[999]
    return {1991: (out['All Age'], old), 2024: (b[999], sum(v for k, v in b.items() if 65 <= k < 999))}

# typed from the National Cancer Institute's release: cancer, deaths avoided, deaths there would have been, percent by prevention and screening, percent by treatment, the sentence
FIVE = [('lung', 3450000, 9200000, 98, 2, 'In lung cancer, prevention through tobacco control efforts accounted for 98% of the 3.45 million deaths averted (out of 9.2 million), and treatment advances accounted for the rest.'),
    ('breast', 1000000, 2710000, 25, 75, 'In breast cancer, 1 million deaths (out of 2.71 million that would have occurred in the absence of all interventions) were averted from 1975 to 2020, with treatment advances contributing to three-quarters of the deaths averted and mammography screening contributing to the rest.'),
    ('colon and rectum', 940000, 3450000, 79, 21, 'In colorectal cancer, of the 940,000 deaths averted (out of 3.45 million), 79% were due to screening and removal of precancerous polyps, with treatment advances accounting for the remaining 21%.'),
    ('prostate', 360000, 1010000, 56, 44, 'In prostate cancer, of the 360,000 deaths averted (out of 1.01 million), screening via PSA testing contributed 56% and treatment advances contributed 44%.'),
    ('cervix', 160000, 370000, 100, 0, 'In cervical cancer, the 160,000 deaths averted (out of 370,000) were entirely through cervical cancer screening (i.e., Pap and HPV, or human papillomavirus, testing) and removal of precancerous lesions.')]
RELEASE = 'nci_release_deaths_averted.html'

def tables():
    r, a, l, k = rate(), seer('seer_us_deaths_all_sites_by_sex.json'), seer('seer_us_deaths_lung_by_sex.json'), seer('seer_us_deaths_under15_all_sites.json')
    t = {'1_death_rate_1900_2024.tsv': [['year', 'cancer_deaths_per_100000_adjusted_for_age']] + [[y, r[y]] for y in sorted(r)]}
    t['2_deaths_men_women_lung_children_1975_2024.tsv'] = [['year', 'deaths', 'rate_all', 'rate_men', 'rate_women', 'lung_deaths', 'rate_lung', 'rate_all_other_cancers', 'deaths_under_15', 'rate_under_15']] + [
        [y, a['1'][y][1], *(f'{a[s][y][0]:.2f}' for s in '123'), l['1'][y][1], f"{l['1'][y][0]:.2f}", f"{a['1'][y][0] - l['1'][y][0]:.2f}", k['1'][y][1], f"{k['1'][y][0]:.2f}"] for y in sorted(a['1'])]
    t['3_twelve_months_ending_provisional.tsv'] = [['quarter', 'rate_all', 'rate_men', 'rate_women']] + [[q['year_and_quarter'], q['rate_overall'], q['rate_sex_male'], q['rate_sex_female']]
        for q in rows('nchs_quarterly_provisional_cancer.csv') if q['rate_type'] == 'Age-adjusted' and q['time_period'].startswith('12')]
    t['4_population.tsv'] = [['july_1', 'people', 'age_65_and_older']] + [[y, *v] for y, v in people().items()]
    t['5_five_cancers_1975_2020.tsv'] = [['cancer', 'deaths_avoided', 'deaths_without_any_intervention', 'percent_prevention_and_screening', 'percent_treatment']] + [list(x[:5]) for x in FIVE]
    return {n: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for n, v in t.items()}

QUOTES = [('islami_2025_record.json', 'averted lung cancer deaths accounted for 51.4% of the estimated declines in overall cancer deaths and was substantially greater in men (60.1%) than in women (42.7%)'),
    (RELEASE, 'In total, the modeling showed, 5.94 million deaths were averted from these five cancers between 1975 and 2020.'),
    (RELEASE, 'Of these, prevention and screening interventions accounted for 4.75 million, or 80%, of the averted deaths.'), *((RELEASE, x[5]) for x in FIVE),
    ('un_iivrs_paper8_us_vital_statistics_history.pdf', None), ('surgeon_general_1964_report.pdf', None)]

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; bad += a != b; print('OK  ' if a == b else 'BAD ', what, '' if a is True else a, '' if a == b else f'wanted {b}')
    for n, x in tables().items(): ok('table made again: ' + n, os.path.exists(f'{T}/{n}') and open(f'{T}/{n}', encoding='utf-8').read() == x)
    r, a, l, k, p = rate(), seer('seer_us_deaths_all_sites_by_sex.json'), seer('seer_us_deaths_lung_by_sex.json'), seer('seer_us_deaths_under15_all_sites.json'), people()
    ok('125 years, none missing', sorted(r) == list(range(1900, 2025)))
    ok('1909, 1990, 2024', [r[1909], r[1990], r[2024]], [138.1, 216.0, 139.4])
    ok('years at or below the rate of 2024', [y for y in sorted(r) if r[y] <= r[2024] and y < 2024], list(range(1900, 1910)))
    ok('highest year', max(r, key=r.get), 1990); ok('fall since 1990, percent', round(fall(r[1990], r[2024])), -35)
    ok('fall since 1971, percent', round(fall(r[1971], r[2024])), -30)
    gap = {y: abs(r[y] - a['1'][y][0]) for y in a['1']}; ok('the cancer institute, own count from 1975: never more than 3.3 away, 0.3 in 2024', [round(max(gap.values()), 1), round(gap[2024], 1)], [3.3, 0.3])
    ok('2024 is the lowest year in its count too', min(a['1'], key=lambda y: a['1'][y][0]), 2024)
    ok('deaths 1991 and 2024', [a['1'][1991][1], a['1'][2024][1]], [514684, 619871]); ok('men and women add up', all(a['2'][y][1] + a['3'][y][1] == a['1'][y][1] for y in a['1']))
    d = {int(q['year']): int(q['deaths']) for q in rows('nchs_leading_causes_cancer_us.csv')}; ok('deaths 1999 to 2017: two offices within 0.1 percent', all(abs(d[y] - a['1'][y][1]) < d[y] / 1000 for y in d))
    ok('deaths up, percent', round(fall(a['1'][1991][1], a['1'][2024][1])), 20)
    o = {y: a['1'][y][0] - l['1'][y][0] for y in a['1']}; ok('without lung cancer 1991 to 2024, percent', round(fall(o[1991], o[2024])), -29)
    ok('lung cancer share of the fall, percent', round(100 * (l['1'][1991][0] - l['1'][2024][0]) / (a['1'][1991][0] - a['1'][2024][0])), 41)
    ok('men since 1990 and women since 1991, percent', [round(fall(a['2'][1990][0], a['2'][2024][0])), round(fall(a['3'][1991][0], a['3'][2024][0]))], [-42, -31])
    ok('children under 15 since 1975, percent', round(fall(k['1'][1975][0], k['1'][2024][0])), -60); ok('children, deaths', [k['1'][1975][1], k['1'][2024][1]], [2636, 1168])
    ok('people, 65 and older, percent more', [round(fall(p[1991][i], p[2024][i])) for i in (0, 1)], [34, 92])
    crude = [float(q['estimate']) for q in rows('nchs_dqs_cancer_by_sex_age.csv') if q['group'] == 'Total' and q['estimate_type'].endswith('crude') and q['time_period'] == '2024'][0]
    ok('deaths by people gives the printed crude rate of 2024', round(1e5 * a['1'][2024][1] / p[2024][0], 1), crude)
    ok('newest twelve months', tables()['3_twelve_months_ending_provisional.tsv'].strip().split('\n')[-1].split('\t')[:2], ['2025 Q3', '137.6'])
    ok('five cancers: 4.75 of 5.94 million, percent', round(100 * 4.75 / 5.94), 80); ok('five cancers: prevention and screening, added up cancer by cancer, percent', round(sum(x[1] * x[3] for x in FIVE) / sum(x[1] for x in FIVE)), 80)
    ok('five cancers: they add up to the total within rounding, millions', round(sum(x[1] for x in FIVE) / 1e6, 2), 5.91); ok('five cancers: the two shares make 100', all(x[3] + x[4] == 100 for x in FIVE))
    if PAPERS:
        c = seer('seer_us_deaths_under50_colorectal.json')['1']; ok('colon and rectum under 50, 1991 and 2024', [f'{c[y][0]:.2f}' for y in (1991, 2024)], ['1.67', '1.94'])
        for f, q in QUOTES:
            if q: ok(f'the sentence "{q[:32]}..." stands in ' + f, q in re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', open(os.path.join(S, f), encoding='utf-8').read()))))
            else: ok('saved: ' + f, open(os.path.join(S, f), 'rb').read(4) == b'%PDF')
    page = {n: open(f'{ROOT}/{n}', encoding='utf-8').read() for n in ('README.md', 'LIMITS.md', 'ALT.txt')}
    pc = lambda a, b: f'{fall(a, b):+.0f}%'
    row = lambda name, a, b, n=1: f'| {name} | {a:.{n}f} | {b:.{n}f} | {pc(a, b)} |'
    num = lambda name, a, b: f'| {name} | {a:,} | {b:,} | {pc(a, b)} |'
    want = [row('All cancers, since 1990', r[1990], r[2024]), row('Men, since 1990', a['2'][1990][0], a['2'][2024][0]), row('Women, since 1991', a['3'][1991][0], a['3'][2024][0]),
        row('Lung cancer, since 1991', l['1'][1991][0], l['1'][2024][0]), row('All other cancers, since 1991', o[1991], o[2024]), row('Children under 15, all cancers, since 1975', k['1'][1975][0], k['1'][2024][0], 2),
        num('Cancer deaths', a['1'][1991][1], a['1'][2024][1]), num('People', p[1991][0], p[2024][0]), num('People 65 and older', p[1991][1], p[2024][1])]
    want += [f'| {x[0].capitalize()} | {x[1]:,} | {x[3]}% | {x[4]}% |' for x in FIVE]
    have = [x for x in page['README.md'].split('\n') if x.startswith('| ') and re.search(r'\d.*\|.*%', x)]
    ok('README.md, the rows of the three tables', have, want)
    q = {x[0]: x[1] for x in csv.reader(tables()['3_twelve_months_ending_provisional.tsv'].split('\n'), delimiter='\t') if x}
    low = sorted((r[y], y) for y in range(1910, 2024)); at = lambda y: f'{r[y]:.1f}'
    said = {'README.md': [f'In 2024 cancer killed {at(2024)} of every 100,000', f'since 1909 ({at(1909)}) was lower', f'rose to {at(1990)} in 1990 and has fallen {-fall(r[1990], r[2024]):.0f}% since', f"provisional rate is {q['2025 Q3']}.",
            f"there were {k['1'][1975][1]:,} cancer deaths in 1975 and {k['1'][2024][1]:,} in 2024", f'In 1900 the rate was {at(1900)}', 'makes up 41% of the fall', f'the rate still fell {-fall(o[1991], o[2024]):.0f}%',
            'accounted for 51.4% of the estimated', '60.1% for men, 42.7% for women', '5.94 million deaths from five cancers', '4.75 million of them, or 80%', 'about 1,123,000 men in seven studies', 'included 37,391 deaths'],
        'LIMITS.md': [f'2024 ({at(2024)}) and 1909 ({at(1909)}) are {r[2024] - r[1909]:.1f} apart', f'are {low[0][1]} ({low[0][0]:.1f}) and {low[1][1]} ({low[1][0]:.1f})', f"provisional rate is {q['2025 Q3']}", f'since 1908 ({at(1908)})',
            f'1990 ({at(1990)}) ahead of 1991 ({at(1991)})', f"1991 ({a['1'][1991][0]:.2f}) ahead of 1990 ({a['1'][1990][0]:.2f})", f'From 1971 the rate is down {-fall(r[1971], r[2024]):.0f}%, from 1950 {-fall(r[1950], r[2024]):.0f}%. From 1900 it is up {fall(r[1900], r[2024]):.0f}%',
            f'at most {max(gap.values()):.1f} in any year from 1975 to 2024, and by {gap[2024]:.1f} in 2024', f'the rate of 2024 is {crude}', '37,391 deaths are 26,223 of cigarette smokers and 11,168 of nonsmokers', 'add up to 5.91 million and not 5.94'],
        'ALT.txt': [f'starts at {r[1900]:.0f} in 1900, passes {r[1909]:.0f} in 1909 and climbs to {r[1990]:.0f} in 1990', f'to {r[2024]:.0f} in 2024', f'Down {-fall(r[1990], r[2024]):.0f}% since the peak of 1990']}
    for n, x in said.items(): ok(f'selected figures in the sentences of {n}', [w for w in x if w not in page[n]], [])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    print('tables written')
