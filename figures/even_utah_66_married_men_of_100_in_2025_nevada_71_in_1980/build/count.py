#!/usr/bin/env python3
"""Married men in their thirties and forties, by state and by job: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = dict(p.split('=') for p in 'AL=Alabama AK=Alaska AZ=Arizona AR=Arkansas CA=California CO=Colorado CT=Connecticut DE=Delaware DC=Washington,_D.C. FL=Florida GA=Georgia HI=Hawaii ID=Idaho IL=Illinois IN=Indiana IA=Iowa KS=Kansas KY=Kentucky LA=Louisiana ME=Maine MD=Maryland MA=Massachusetts MI=Michigan MN=Minnesota MS=Mississippi MO=Missouri MT=Montana NE=Nebraska NV=Nevada NH=New_Hampshire NJ=New_Jersey NM=New_Mexico NY=New_York NC=North_Carolina ND=North_Dakota OH=Ohio OK=Oklahoma OR=Oregon PA=Pennsylvania RI=Rhode_Island SC=South_Carolina SD=South_Dakota TN=Tennessee TX=Texas UT=Utah VT=Vermont VA=Virginia WA=Washington WV=West_Virginia WI=Wisconsin WY=Wyoming'.split())
NAMES = {k: v.replace('_', ' ') for k, v in NAMES.items()}; STATES = [s for s in NAMES if s != 'DC']
def read(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
C80 = read('census_1980_men_30_to_49_by_state_age.tsv'); ACS = {y: read(f'acs_{y}_table_b12002_men_30_to_49.tsv') for y in (2024, 2025)}; JOBS = read('jobs_men_30_to_49_1980_and_2024.tsv')
BANDS = ('30 to 34', '35 to 39', '40 to 44', '45 to 49'); MARRIED = ('married_spouse_present', 'married_spouse_absent_other')
def y80(state, lo=30, hi=49):
    """(percent married, 95 percent margin if the sample were drawn man by man, men in the sample); the separated don't count as married"""
    r = [x for x in C80 if (state == 'US' or x['state'] == state) and lo <= int(x['age']) <= hi]
    m = sum(int(x['married']) for x in r); n = sum(int(x[k]) for x in r for k in ('married', 'widowed', 'divorced', 'separated', 'never_married')); p = m / n
    return 100 * p, 196 * math.sqrt(p * (1 - p) / n), n
def acs(year, state, bands=BANDS):
    """(percent married, 95 percent margin worked out from the printed 90 percent margins, men)"""
    r = [x for x in ACS[year] if x['state'] == state and x['age'] in bands]; assert len(r) == 6 * len(bands)
    part = lambda keep: (sum(float(x['estimate']) for x in r if (x['status'] in MARRIED) == keep), math.sqrt(sum(max(0, float(x['margin_90'])) ** 2 for x in r if (x['status'] in MARRIED) == keep)))
    (m, em), (o, eo) = part(True), part(False); p = m / (m + o)
    return 100 * p, 100 * math.hypot((1 - p) * em, p * eo) / (m + o) * 1.96 / 1.645, m + o
def job(r):
    """(percent married 1980, 2024, 95 percent margin 2024 from the 80 replicate weights, men in the two samples)"""
    s = [100 * float(r[f'married_w{i}']) / float(r[f'w{i}']) for i in range(81)]
    return 100 * int(r['married_1980']) / int(r['men_1980']), s[0], 1.96 * math.sqrt(4 / 80 * sum((x - s[0]) ** 2 for x in s[1:])), int(r['men_1980']), int(r['men_in_sample_2024'])
ALL = 'ALL MEN WITH A JOB'
def jobs(): return {r['job']: job(r) for r in JOBS}
def f(x): return f'{x:.1f}'
def tables():
    T = {'1_married_men_30_to_49_by_state.tsv': [['state', 'married_percent_1980', 'margin_1980', 'men_in_sample_1980', 'married_percent_2024', 'margin_2024', 'married_percent_2025', 'margin_2025']] + [[NAMES.get(s, 'United States')] + [f(y80(s)[0]), f(y80(s)[1]), y80(s)[2]] + [f(v) for y in (2024, 2025) for v in acs(y, s)[:2]] for s in list(NAMES) + ['US']],
         '2_men_in_their_forties_by_state.tsv': [['state', 'married_percent_1980', 'married_percent_2025', 'margin_2025']] + [[NAMES.get(s, 'United States'), f(y80(s, 40)[0])] + [f(v) for v in acs(2025, s, BANDS[2:])[:2]] for s in list(NAMES) + ['US']],
         '3_jobs_men_30_to_49.tsv': [['job', 'married_percent_1980', 'married_percent_2024', 'margin_2024', 'men_in_sample_1980', 'men_in_sample_2024']] + [[k, f(a), f(b), f(m), n, z] for k, (a, b, m, n, z) in sorted(jobs().items(), key=lambda kv: kv[1][0] - kv[1][1])]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {NAMES[s]} | {f(y80(s)[0])} | {f(acs(2024, s)[0])} | {f(acs(2025, s)[0])} |' for s in sorted(STATES, key=lambda s: -acs(2025, s)[0])]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 200 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as h: ok('table ' + n, h.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as h: page = h.read().splitlines()
    ok('the fifty rows on the page', [l for l in page if l.startswith('| ') and l.split(' | ')[0][2:] in [NAMES[s] for s in STATES]] == page_rows())
    a, b, c = ({s: fn(s)[0] for s in STATES} for fn in (y80, lambda s: acs(2024, s), lambda s: acs(2025, s)))
    ok('fifty states', len(a), 50); ok('1980, the five lowest', sorted(a, key=a.get)[:5], ['NV', 'CA', 'NY', 'HI', 'AK']); ok('1980, the highest', max(a, key=a.get), 'UT')
    ok('Nevada 1980, 2024, 2025', [f(v['NV']) for v in (a, b, c)], ['71.3', '50.2', '47.9']); ok('Utah 1980, 2024, 2025', [f(v['UT']) for v in (a, b, c)], ['86.0', '66.0', '66.1'])
    ok('2025, highest and lowest', [sorted(c, key=c.get)[-1], sorted(c, key=c.get)[0]], ['UT', 'NV']); ok('2024, highest', [max(b, key=b.get), f(max(b.values()))], ['WY', '66.5'])
    ok('no state of 2024 or 2025 reaches Nevada of 1980', max(list(b.values()) + list(c.values())) < a['NV'])
    far = {s: (a['NV'] - c[s]) / math.hypot(y80('NV')[1] / 1.96, acs(2025, s)[1] / 1.96) for s in STATES}
    ok('distance to Nevada of 1980 at least four standard errors in every state, 2025', min(far.values()) > 4)
    ok('United States 1980, 2025', [f(y80('US')[0]), f(acs(2025, 'US')[0])], ['79.0', '56.1']); ok('Washington, D.C. 1980, 2025', [f(y80('DC')[0]), f(acs(2025, 'DC')[0])], ['45.2', '45.3'])
    q = {s: acs(2025, s, BANDS[2:])[0] for s in STATES}; z = {s: y80(s, 40)[0] for s in STATES}
    ok('men in their forties: lowest 1980, highest 2025', [min(z, key=z.get), f(min(z.values())), max(q, key=q.get), f(max(q.values()))], ['NV', '76.0', 'ID', '72.4'])
    j = jobs(); g = j.pop(ALL); ok('jobs', len(j), 62); ok('jobs with at least 500 men in both samples', all(v[3] >= 500 and v[4] >= 500 for v in j.values()))
    ok('jobs where the share did not fall', [k for k, v in j.items() if v[1] >= v[0]], ['clergy']); ok('clergy 1980, 2024, margin', [f(v) for v in j['clergy'][:3]], ['84.0', '86.0', '2.1'])
    ok('all men with a job 1980, 2024', [f(v) for v in g[:2]], ['81.7', '60.5']); ok('falls no larger than the margin', sorted(k for k, v in j.items() if 0 < v[0] - v[1] <= v[2]), ['architect', 'dentist', 'registered nurse'])
    w = read('acs_2024_men_30_to_49_married_or_with_partner.tsv'); pr = {r['state']: 100 * int(r['married_or_living_with_a_partner']) / int(r['men']) for r in w}
    ok('2024, with live-in partners: states at or above Nevada of 1980', sorted((s for s in STATES if pr[s] >= a['NV']), key=lambda s: -pr[s]), ['VT', 'WY', 'NE', 'ID', 'UT'])
    ok('United States 2024, married or with a partner', f(100 * sum(int(r['married_or_living_with_a_partner']) for r in w) / sum(int(r['men']) for r in w)), '66.2')
    e = {(r['year'], r['state']): (100 * int(r['men_married']) / int(r['men']), 100 * int(r['women_married']) / int(r['women']), 100 * (int(r['men_married']) + int(r['women_married'])) / (int(r['men']) + int(r['women']))) for r in read('everybody_15_and_older.tsv')}
    ok('everybody 15 and older, Nevada 1980: men, women, both', [f(v) for v in e['1980', 'NV']], ['57.4', '57.1', '57.3']); ok('the highest state of 2025: men, women, both', [f(max(e['2025', s][i] for s in STATES)) for i in (0, 1, 2)], ['55.7', '55.4', '55.2'])
    g = {(r['year'], r['state']): 100 * int(r['women_married']) / int(r['women']) for r in read('women_30_to_49.tsv')}; o, n = ({s: g[y, s] for s in STATES} for y in ('1980', '2025'))
    ok('women 30 to 49: lowest 1980, Nevada 1980, highest 2025', [min(o, key=o.get), f(min(o.values())), f(o['NV']), max(n, key=n.get), f(max(n.values()))], ['NY', '69.0', '72.8', 'ID', '70.4'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as h: h.write(x)
