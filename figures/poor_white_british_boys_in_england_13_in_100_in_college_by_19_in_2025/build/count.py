#!/usr/bin/env python3
"""College by 19 among England's poor boys: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f))
WB, BA, BD, IT = 'White British', 'Black African', 'Bangladeshi', 'Irish Traveller'
NAMES = {('White', 'English / Welsh / Scottish / Northern Irish / British'): WB, ('White', 'Irish'): 'Irish', ('White', 'Traveller of Irish Heritage'): IT, ('White', 'Gypsy / Roma'): 'Gypsy or Roma', ('White', 'Any other White background'): 'Other white',
    ('Mixed / Multiple ethnic groups', 'White and Black Caribbean'): 'White and Black Caribbean', ('Mixed / Multiple ethnic groups', 'White and Black African'): 'White and Black African', ('Mixed / Multiple ethnic groups', 'White and Asian'): 'White and Asian', ('Mixed / Multiple ethnic groups', 'Any other Mixed / Multiple ethnic background'): 'Other mixed',
    ('Asian / Asian British', 'Indian'): 'Indian', ('Asian / Asian British', 'Pakistani'): 'Pakistani', ('Asian / Asian British', 'Bangladeshi'): BD, ('Asian / Asian British', 'Chinese'): 'Chinese', ('Asian / Asian British', 'Any other Asian background'): 'Other Asian',
    ('Black / African / Caribbean / Black British', 'African'): BA, ('Black / African / Caribbean / Black British', 'Caribbean'): 'Black Caribbean', ('Black / African / Caribbean / Black British', 'Any other Black / African / Caribbean background'): 'Other Black',
    ('Other ethnic group', 'Any other ethnic group'): 'Any other group', ('Unknown', 'Unknown'): 'Not recorded', ('Total', 'Total'): 'All'}
D = {}
for r in rows('dfe_fsm_sex_ethnicity_by_19_and_25.csv'):
    g = NAMES.get((r['ethnicity_major'], r['ethnicity_minor']))
    if g: D[int(r['entry_age'][-2:]), r['sex'], g, int(r['time_period'][:4])] = (int(r['number_of_he_students']), int(r['number_of_students']), float(r['participation_rate']))
def pct(g, sex='Male', start=2020, age=19): a, b, _ = D[age, sex, g, start]; return 100 * a / b
STARTS = list(range(2005, 2021))            # the school year at whose start the class was 15
def spring(start, age=19): return start + age - 14     # a class aged 15 in 2020/21 is counted by 19 in 2024/25, which ends in 2025
GROUPS = sorted([g for g in NAMES.values() if g not in ('All', 'Not recorded')], key=lambda g: -pct(g))
LARGE = [g for g in GROUPS if D[19, 'Male', g, 2020][1] >= 500]
SMALL = [g for g in GROUPS if g not in LARGE]
OLD = {}
for r in rows('dfe_earlier_releases_poor_boys.csv'): OLD[r['release'], r['group'], int(r['school_year_turned_19'][:4]) - 4] = float(r['progression_rate'])
def tables():
    t = {}
    t['1_poor_children_in_college_by_19_by_group_2025.tsv'] = [['group', 'boys_in_college', 'boys', 'boys_percent', 'girls_in_college', 'girls', 'girls_percent']] + [[g, D[19, 'Male', g, 2020][0], D[19, 'Male', g, 2020][1], f'{pct(g):.1f}', D[19, 'Female', g, 2020][0], D[19, 'Female', g, 2020][1], f"{pct(g, 'Female'):.1f}"] for g in GROUPS + ['Not recorded', 'All']]
    t['2_three_groups_of_poor_boys_2010_2025.tsv'] = [['class_aged_15_in', 'by_19_in_school_year_ending', 'white_british_in_college', 'white_british_boys', 'white_british_percent', 'bangladeshi_percent', 'black_african_percent', 'all_poor_boys_percent']] + [[f'{s}/{(s + 1) % 100:02d}', spring(s), *D[19, 'Male', WB, s][:2], f'{pct(WB, start=s):.1f}', f'{pct(BD, start=s):.1f}', f'{pct(BA, start=s):.1f}', f"{pct('All', start=s):.1f}"] for s in STARTS]
    t['3_by_age_25_class_of_2014_15.tsv'] = [['group', 'boys_percent', 'girls_percent']] + [[g, f'{pct(g, start=2014, age=25):.1f}', f"{pct(g, 'Female', 2014, 25):.1f}"] for g in (WB, BD, BA, 'All')]
    t['4_same_class_in_earlier_releases.tsv'] = [['release', 'group', 'classes_compared', 'largest_difference_in_points']]
    for rel in sorted({k[0] for k in OLD}):
        for g in (WB, BD, BA):
            c = [abs(v - D[19, 'Male', g, k[2]][2]) for k, v in OLD.items() if k[0] == rel and k[1] == g]; t['4_same_class_in_earlier_releases.tsv'].append([rel, g, len(c), f'{max(c):.1f}'])
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every printed percentage follows from the heads', all(abs(100 * a / b - p) <= 0.0501 for a, b, p in D.values() if b))
    ok('the three groups and Irish Traveller boys, heads', [D[19, 'Male', g, 2020][:2] for g in (WB, BD, BA, IT)], [(4421, 33919), (809, 1561), (1772, 3237), (5, 58)])
    ok('in 100', [round(pct(g)) for g in (WB, BD, BA)], [13, 52, 55]); ok('poor white British girls in 100', round(pct(WB, 'Female')), 21)
    ok('the groups add up to all poor boys', [sum(D[19, 'Male', g, 2020][i] for g in GROUPS + ['Not recorded']) for i in (0, 1)], list(D[19, 'Male', 'All', 2020][:2]))
    ok('white British share of all poor boys', f"{100 * D[19, 'Male', WB, 2020][1] / D[19, 'Male', 'All', 2020][1]:.1f}", '61.7')
    ok('only Irish Traveller boys are lower', [g for g in GROUPS if pct(g) < pct(WB)], [IT])
    ok('first class and last class', (f'{pct(WB, start=2005):.1f}', f'{pct(WB):.1f}', spring(2005), spring(2020)), ('8.8', '13.0', 2010, 2025))
    ok('sixteen classes, highest', (len(STARTS), f'{max(pct(WB, start=s) for s in STARTS):.1f}'), (16, '13.8'))
    ok('the letter of 2021: by 2019/20', f'{pct(WB, start=2015):.1f}', '12.6'); ok('access targets in figure 1: areas, socioeconomic, poor white men, state schools, low income', 128 + 57 + 11 + 3 + 2, 201); ok('all stages', 257 + 199 + 19 + 3 + 11, 489)
    ok('by 25', f'{pct(WB, start=2014, age=25):.1f}', '18.0')
    far = lambda gs: f'{max(abs(v - D[19, "Male", k[1], k[2]][2]) for k, v in OLD.items() if k[1] in gs):.1f}'
    ok('earlier releases differ at most, white British boys and the two smaller groups', (far([WB]), far([BD, BA])), ('0.1', '1.2'))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
