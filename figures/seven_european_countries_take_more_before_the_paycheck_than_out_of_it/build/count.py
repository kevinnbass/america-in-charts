#!/usr/bin/env python3
"""Of every 100 that a worker costs the boss: what goes before the paycheck, what comes out of it, what reaches the worker.
  python3 build/count.py                  writes tables/ from sources/
  python3 build/count.py --check          makes the tables again, compares them, and tests the numbers in README.md and ALT.txt
  python3 build/count.py --papers FOLDER  cuts sources/ again from the original files (names and addresses: sources.tsv) and counts a second way, from the amounts in national money
Standard library only."""
import csv, html, io, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
read = lambda p: open(p, encoding='utf-8-sig', errors='replace').read()
EUROPE = set('AUT BEL CHE CZE DEU DNK ESP EST FIN FRA GBR GRC HUN IRL ISL ITA LTU LUX LVA NLD NOR POL PRT SVK SVN SWE'.split())
EU = EUROPE - set('CHE GBR ISL NOR'.split())
SHORT = {'Slovak Republic': 'Slovakia', 'T\u00fcrkiye': 'Turkey', 'Korea': 'South Korea'}
KEEP = [('AV_R_EMPER_SSC', 'employer_part_pct_of_gross_wage'), ('AV_ITR', 'income_tax_pct_of_gross_wage'), ('AV_R_EMPEE_SSC', 'worker_contributions_pct_of_gross_wage'), ('AV_TW', 'oecd_tax_wedge_pct_of_labor_cost'), ('GLCBT', 'labor_cost_usd_equal_prices'), ('GEBT', 'gross_wage_usd_equal_prices'), ('NIAT', 'take_home_usd_equal_prices')]

def cut(path):
    """the 38 countries' rows out of the OECD's file, as printed there"""
    D = {}
    for r in csv.DictReader(io.StringIO(read(path))):
        if r['TIME_PERIOD'] == '2025' and r['HOUSEHOLD_TYPE'] == 'S_C0' and r['INCOME_PRINCIPAL'] == 'AW100' and len(r['REF_AREA']) == 3 and r['UNIT_MEASURE'] != 'XDC':
            D.setdefault((r['REF_AREA'], r['Reference area']), {})[r['MEASURE']] = r['OBS_VALUE']
    rows = [['code', 'country'] + [n for _, n in KEEP]] + [[c, SHORT.get(n, n)] + [v[k] for k, _ in KEEP] for (c, n), v in sorted(D.items())]
    return '\n'.join('\t'.join(r) for r in rows) + '\n'

def rows():
    out = []
    for r in csv.DictReader(io.StringIO(read(f'{S}/oecd_2025.tsv')), delimiter='\t'):
        er, it, ee = (float(r[n]) for _, n in KEEP[:3]); k = 100 / (100 + er)
        out.append(dict(code=r['code'], country=r['country'], er=er*k, it=it*k, ee=ee*k, out=(it+ee)*k, net=100-(er+it+ee)*k, wedge=float(r[KEEP[3][1]]), cost=float(r[KEEP[4][1]]), take=float(r[KEEP[6][1]])))
    return sorted(out, key=lambda r: (-r['er'], r['country']))

OTHER = ['household', 'main_wage', 'second_wage', 'code', 'employer_part_pct_of_labor_cost', 'income_tax_pct_of_labor_cost', 'worker_contributions_pct_of_labor_cost', 'labor_cost_national_money', 'take_home_national_money']
def cut_other(path):
    """the same shares for every kind of household and wage in the OECD's country tables"""
    D = {}
    for r in csv.DictReader(io.StringIO(read(path))):
        if r['TIME_PERIOD'] == '2025' and len(r['REF_AREA']) == 3 and (r['MEASURE'], r['UNIT_MEASURE']) in (('ERSSC', 'PT_COS_LB'), ('IT_TW', 'PT_COS_LB'), ('EESSC', 'PT_COS_LB'), ('LC', 'XDC'), ('THP', 'XDC')):
            D.setdefault((r['Household type'], r['Earnings of the principal'], r['Earnings of the spouse'], r['REF_AREA']), {})[r['MEASURE']] = r['OBS_VALUE'] or '0'
    return '\n'.join('\t'.join(x) for x in [OTHER] + [list(k) + [v.get(m, '0') for m in ('ERSSC', 'IT_TW', 'EESSC', 'LC', 'THP')] for k, v in sorted(D.items())]) + '\n'

def other():
    G = {}
    for r in csv.DictReader(io.StringIO(read(f'{S}/oecd_2025_other_workers.tsv')), delimiter='\t'):
        G.setdefault(tuple(r[n] for n in OTHER[:3]), {})[r['code']] = [float(r[n]) for n in OTHER[4:]]
    seven = {r['code'] for r in rows()[:7]}; out = [['household', 'main_wage', 'second_wage', 'countries_where_the_employer_part_is_more', 'of_the_seven', 'the_others', 'reaches_the_french_worker', 'reaches_the_american_worker', 'european_countries_where_less_reaches_the_worker_than_in_america']]
    for k, d in sorted(G.items()):
        m = {c for c, v in d.items() if v[0] > v[1] + v[2]}; net = {c: 100*v[4]/v[3] for c, v in d.items()}
        out.append([*k, len(m), len(m & seven), ', '.join(sorted(m - seven)), f"{net['FRA']:.1f}", f"{net['USA']:.1f}", sum(net[c] < net['USA'] for c in EUROPE)])
    return out

def tables():
    R = rows(); big = lambda r: r['er'] > max(r['it'], r['ee']); more = lambda r: r['er'] > r['out']; yn = lambda b: 'yes' if b else 'no'
    a = [['country', 'in_europe', 'before_the_paycheck', 'income_tax', 'workers_contributions', 'all_out_of_the_paycheck', 'reaches_the_worker', 'employer_part_is_the_biggest_of_three', 'employer_part_is_more_than_all_out_of_the_paycheck']]
    a += [[r['country'], yn(r['code'] in EUROPE)] + [f'{r[k]:.1f}' for k in ('er', 'it', 'ee', 'out', 'net')] + [yn(big(r)), yn(more(r))] for r in R]
    def line(n, f): m = [r for r in R if f(r['code'])]; return [n, len(m), sum(map(big, m)), sum(map(more, m)), ', '.join(r['country'] for r in m if more(r))]
    b = [['group', 'countries', 'employer_part_is_the_biggest_of_three', 'employer_part_is_more_than_all_out_of_the_paycheck', 'which'], line('all of the OECD', lambda c: True), line('Europe, without Turkey', lambda c: c in EUROPE), line('European Union', lambda c: c in EU)]
    x = {r['code']: r for r in R}; us, fr = x['USA'], x['FRA']; ins, own, fam = 9804 - 1672, 1672, 28303 - 7471
    c = [['number', 'value'], ['France, yearly cost to the boss, dollars at equal prices', round(fr['cost'])], ['United States, the same', round(us['cost'])], ['difference', round(fr['cost'] - us['cost'])],
         ['France, take-home pay a year, dollars at equal prices', round(fr['take'])], ['United States, the same', round(us['take'])], ['difference', round(us['take'] - fr['take'])],
         ["United States, boss's part of the premium for one person, 2026", ins], ['United States, before the paycheck with it, of every 100', f"{100*(us['er']/100*us['cost']+ins)/(us['cost']+ins):.1f}"],
         ["United States, reaches the worker with it and after the worker's own premium, of every 100", f"{100*(us['take']-own)/(us['cost']+ins):.1f}"],
         ['difference in cost with the single plan', round(fr['cost'] - us['cost'] - ins)], ['difference in take-home with the single plan', round(us['take'] - own - fr['take'])],
         ["United States, boss's part of the premium for a family, 2026", fam], ['United States, before the paycheck with the family plan, of every 100', f"{100*(us['er']/100*us['cost']+fam)/(us['cost']+fam):.1f}"]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in (('1_of_every_100.tsv', a), ('2_count.tsv', b), ('3_france_and_america.tsv', c), ('4_other_workers.tsv', other()))}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; bad += a != b; print('OK  ' if a == b else 'BAD ', what, '' if a == b else f'{a} wanted {b}')
    t = tables(); R = rows(); A = read(f'{ROOT}/ALT.txt'); M = read(f'{ROOT}/README.md'); q = ' '.join(read(f'{S}/passages.txt').split())
    for n, x in t.items(): ok('table made again: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    ok('38 countries, 26 in Europe, 22 in the European Union', [len(R), sum(r['code'] in EUROPE for r in R), sum(r['code'] in EU for r in R)], [38, 26, 22])
    ok("the parts add up to the OECD's own tax wedge", [r['country'] for r in R if abs(100 - r['net'] - r['wedge']) > .02], [])
    ok('counts', [l.split('\t')[1:4] for l in t['2_count.tsv'].split('\n')[1:4]], [['38', '16', '8'], ['26', '12', '7'], ['22', '12', '7']])
    for r in R:
        ok('README row ' + r['country'], f"| {r['country']} | {r['er']:.1f} | {r['it']:.1f} | {r['ee']:.1f} | {r['net']:.1f} |" in M)
        ok('ALT ' + r['country'], re.search(rf"\b{r['country']} {r['er']:.0f}, {r['out']:.0f}, {r['net']:.0f}[;.]", A) is not None)
    c = dict(l.split('\t') for l in t['3_france_and_america.tsv'].strip().split('\n')[1:] if not l.startswith('difference') and 'the same' not in l)
    for s in ('$91,724', '$79,466', '$48,450', '$55,644', '$12,258', '$7,194', '$8,132', '16.1', '61.6', '$4,126', '$5,522', '$20,832'): ok('README says ' + s, s in M and s.strip('$').replace(',', '') in t['3_france_and_america.tsv'])
    ok('README says 26.7 with the family plan', '26.7 with the family plan' in M and 'family plan, of every 100\t26.7' in t['3_france_and_america.tsv'])
    w = [r for r in other()[1:]]; ok('the seven hold everywhere but at 167%', [r[4] for r in w if '167%' not in r[1]], [7]*7); ok('at 167% five of the seven hold', [r[4] for r in w if '167%' in r[1]], [5])
    for s in ('$9,804 for single coverage', '$1,672 for single coverage', '$28,303 for family coverage', '$7,471 for family coverage', 'the employer should contribute 12% over the basis', 'both sides of the payroll tax ultimately fall on workers', 'the true incidence of the payroll tax is unclear', "Montant total versé par l'employeur"): ok('passage: ' + s, s in q)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(d):
    bad = 0
    def ok(what, good):
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what)
    ok("the OECD's rows cut again are the same", cut(f'{d}/oecd_taxing_wages_comparative_2025.csv') == read(f'{S}/oecd_2025.tsv'))
    ok('the rows for the other workers cut again are the same', cut_other(f'{d}/oecd_taxing_wages_country_tables_2025.csv') == read(f'{S}/oecd_2025_other_workers.tsv'))
    B = {}
    for r in csv.DictReader(io.StringIO(read(f'{d}/oecd_taxing_wages_country_tables_2025.csv'))):
        if r['TIME_PERIOD'] == '2025' and r['HOUSEHOLD_TYPE'] == 'S_C0' and r['INCOME_PRINCIPAL'] == 'AW100': B.setdefault(r['REF_AREA'], {})[r['MEASURE']] = float(r['OBS_VALUE'] or 0)
    off = []
    for r in rows():
        b = B[r['code']]; er = b['LC'] - b['GEBT']; out = b['GEBT'] - b['THP']
        if abs(100*er/b['LC'] - r['er']) > .02 or abs(100*out/b['LC'] - r['out']) > .02: off.append(r['country'])
    ok(f'38 countries a second way, from amounts in national money, apart by more than 0.02: {off}', not off)
    web = {n: ' '.join(html.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>', ' ', read(f'{d}/{n}'), flags=re.S)).split()) for n in os.listdir(d) if n.endswith('.html')}
    n = None
    for l in read(f'{S}/passages.txt').split('\n'):
        if l.startswith('# '): n = l[2:].split(' ')[0]
        elif l.strip(): ok(f'{n}: {l[:60]}', ' '.join(l.split()) in web[n])
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--cut']: open(f'{S}/oecd_2025.tsv', 'w', encoding='utf-8').write(cut(a[1])); sys.exit()
    if '--check' not in a and '--papers' not in a:
        for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
        print('written'); sys.exit()
    bad = check() if '--check' in a else 0
    if '--papers' in a: bad += papers(a[a.index('--papers') + 1])
    sys.exit(bool(bad))
