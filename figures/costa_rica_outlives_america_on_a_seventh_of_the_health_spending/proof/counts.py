"""Every number of the post and the card, counted from the saved files of the OECD and the World Bank in proof/sources."""
import csv, json
from pathlib import Path
H = Path(__file__).resolve().parent; SRC = H / 'sources'; Y = 2024
SAVED = ['ref1_totals_2024.csv', 'oecd_total_ppp.csv', 'oecd_le.csv', 'ref4_purpose_2024.csv', 'oecd_functions_ppp.csv', 'oecd_consult.csv', 'ref6_payer_2024.csv', 'oecd_schemes_ppp.csv',
         'wb_SP.DYN.LE00.IN.json', 'wb_SH.XPD.CHEX.PP.CD.json', 'wb_SH.XPD.GHED.PP.CD.json']
def rows(n):
    with open(SRC / n, encoding='utf-8') as f: yield from csv.DictReader(f)
def put(d, k, v): assert k not in d, k; d[k] = v
def wb(n):
    m, r = json.loads((SRC / n).read_text(encoding='utf-8')); assert m['total'] == len(r)
    return {(x['countryiso3code'], int(x['date'])): x['value'] for x in r if x['value'] is not None and x['countryiso3code']}
NAME, T, L, MARK, F, S, V = {}, {}, {}, {}, {}, {}, {}
for x in rows('oecd_total_ppp.csv'):      # all health spending per person, dollars at purchasing power; V each year's prices, Q prices of 2020
    NAME[x['REF_AREA']] = x['Reference area']
    if x['OBS_VALUE']:
        put(T, (x['REF_AREA'], int(x['TIME_PERIOD']), x['PRICE_BASE']), float(x['OBS_VALUE']))
        if x['PRICE_BASE'] == 'V': MARK['spending', x['REF_AREA'], int(x['TIME_PERIOD'])] = x['Observation status']
for x in rows('oecd_le.csv'):             # life expectancy at birth (Y0) and at 65 (Y65)
    if x['MEASURE'] == 'LFEXP' and x['OBS_VALUE'] and x['AGE'] in ('Y0', 'Y65'):
        put(L, (x['REF_AREA'], x['AGE'], x['SEX'], int(x['TIME_PERIOD'])), float(x['OBS_VALUE'])); NAME.setdefault(x['REF_AREA'], x['Reference area'])
        if x['AGE'] == 'Y0' and x['SEX'] == '_T': MARK['life', x['REF_AREA'], int(x['TIME_PERIOD'])] = x['Observation status']
for x in rows('oecd_functions_ppp.csv'):
    if x['OBS_VALUE'] and x['REF_AREA'] in ('USA', 'FRA'): put(F, (x['REF_AREA'], x['FUNCTION'], int(x['TIME_PERIOD'])), float(x['OBS_VALUE']))
for x in rows('oecd_schemes_ppp.csv'):
    if x['OBS_VALUE'] and x['REF_AREA'] == 'USA': put(S, (x['FINANCING_SCHEME'], int(x['TIME_PERIOD'])), float(x['OBS_VALUE']))
for x in rows('oecd_consult.csv'):
    if x['OBS_VALUE'] and x['Occupation'] == 'Medical doctors': put(V, (x['REF_AREA'], x['Consultation type'], int(x['TIME_PERIOD'])), float(x['OBS_VALUE']))
life = lambda c, y=Y: L.get((c, 'Y0', '_T', y)); spend = lambda c, y=Y: T.get((c, y, 'V')); at65 = lambda c, y, s='F': L.get((c, 'Y65', s, y))
BOTH = sorted(c for c in NAME if spend(c) is not None and life(c) is not None); OTHERS = [c for c in BOTH if c != 'USA']
def longer(D=L): return [c for c in OTHERS if D[c, 'Y0', '_T', Y] > D['USA', 'Y0', '_T', Y]]
W80 = sorted({c for c, a, s, y in L if (a, s, y) == ('Y65', 'F', 1980)})
AHEAD80 = [c for c in W80 if at65(c, 1980) > at65('USA', 1980)]; AHEAD24 = [c for c in W80 if (at65(c, Y) or 0) > at65('USA', Y)]
GOV = lambda y: S['HF11', y] + S['HF121', y]
GAP = spend('USA') - spend('FRA')
PARTS = [('treatment: curative and rehabilitative care (HC1HC2) and ancillary services such as lab tests and scans (HC4)', ('HC1HC2', 'HC4')), ('pharmaceuticals and other medical non-durable goods (HC51)', ('HC51',)), ('running and financing the system (HC7)', ('HC7',)), ('prevention (HC6)', ('HC6',)), ('long-term care (HC3)', ('HC3',)), ('other medical goods (HC5 without HC51)', ('HC5', '-HC51'))]
def part(c, ks): return sum((-1 if k[0] == '-' else 1) * F.get((c, k.lstrip('-'), Y), 0) for k in ks)
CENTS = [100 * (part('USA', ks) - part('FRA', ks)) / GAP for _, ks in PARTS]
def path(c): return [(y, spend(c, y), life(c, y)) for y in range(1970, Y + 1) if spend(c, y) is not None and life(c, y) is not None]
def tables():
    t = lambda R: ''.join('\t'.join('' if v is None else str(v) for v in r) + '\n' for r in R); o = {}
    o['1_life_and_spending_44_countries_2024.tsv'] = t([('country', 'life_expectancy_at_birth', 'health_spending_per_person_usd_ppp', 'lives_longer_than_america', 'mark_on_life', 'mark_on_spending')] + [(NAME[c], life(c), spend(c), '' if c == 'USA' else 'yes' if c in longer() else 'no', MARK['life', c, Y], MARK['spending', c, Y]) for c in sorted(BOTH, key=lambda c: (-life(c), spend(c)))])
    o['2_the_lines_of_the_card_1970_2024.tsv'] = t([('code', 'country', 'year', 'health_spending_per_person_usd_ppp', 'same_in_prices_of_2020', 'life_expectancy_at_birth')] + [(c, NAME[c], y, s, T.get((c, y, 'Q')), l) for c in BOTH for y, s, l in path(c)])
    o['3_years_left_at_65_1980_and_2024.tsv'] = t([('country', 'women_1980', 'women_2024', 'men_1980', 'men_2024')] + [(NAME[c], at65(c, 1980), at65(c, Y), at65(c, 1980, 'M'), at65(c, Y, 'M')) for c in sorted(W80, key=lambda c: -at65(c, 1980))])
    o['4_where_the_gap_with_france_goes_2024.tsv'] = t([('purpose', 'america_usd_ppp', 'france_usd_ppp', 'difference', 'cents_of_each_extra_dollar')] + [(n, f"{part('USA', ks):.1f}", f"{part('FRA', ks):.1f}", f"{part('USA', ks) - part('FRA', ks):.1f}", f'{z:.1f}') for (n, ks), z in zip(PARTS, CENTS)] + [('all health spending', f"{spend('USA'):.1f}", f"{spend('FRA'):.1f}", f'{GAP:.1f}', '100.0')])
    o['5_american_programs_and_all_of_france.tsv'] = t([('year', 'american_government_schemes', 'american_social_insurance', 'both', 'all_health_spending_in_france')] + [(y, S['HF11', y], S['HF121', y], f'{GOV(y):.1f}', spend('FRA', y)) for y in range(2014, Y + 1)])
    o['6_doctor_visits_per_person.tsv'] = t([('year', 'america_in_person', 'france_in_person', 'france_with_video_visits', 'costa_rica_in_person')] + [(y, V.get(('USA', 'In-person', y)), V.get(('FRA', 'In-person', y)), V.get(('FRA', 'Total', y)), V.get(('CRI', 'In-person', y))) for y in range(2008, 2024)])
    return o
