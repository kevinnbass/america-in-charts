"""make_tables.py PAPERS : makes tables/WHOLE.tsv and tables/AID_BY_YEAR.tsv from the saved OECD file, the World Bank's income series and its history of income groups. Needs openpyxl."""
import csv
import json
import sys
from pathlib import Path
import openpyxl
OUT, P = Path(__file__).resolve().parent.parent/'tables', Path(sys.argv[1])
TERRITORIES = {'AIA', 'COK', 'HKG', 'MAC', 'MNP', 'MSR', 'NIU', 'SHN', 'TCA', 'PSE', 'XKV'}   # no member of the UN; Taiwan stays in
GROUPS = {'ACP', 'LDC', 'EAC'}
NAMES = {'KOR': 'South Korea', 'TWN': 'Taiwan', 'CIV': 'Ivory Coast', 'COD': 'Congo (Kinshasa)', 'COG': 'Congo (Brazzaville)', 'CHN': 'China', 'PRK': 'North Korea',
         'LAO': 'Laos', 'SYR': 'Syria', 'TUR': 'Turkey', 'VNM': 'Vietnam', 'CPV': 'Cape Verde'}
aid, name = {'V': {}, 'Q': {}}, {}
for r in csv.DictReader((P/'oecd_usa_gross_aid.csv').open(encoding='utf-8')):
    k = r['RECIPIENT']
    if len(k) == 3 and k.isalpha() and k not in TERRITORIES | GROUPS and r['OBS_VALUE']:
        aid[r['PRICE_BASE']].setdefault(k, {})[int(r['TIME_PERIOD'])] = float(r['OBS_VALUE'])
        name[k] = NAMES.get(k, r['Recipient'])
inc = {}
for r in json.loads((P/'wb_income_per_person.json').read_text())[1]:
    if r['value'] is not None:
        inc.setdefault(r['countryiso3code'], {})[int(r['date'])] = r['value']
ws = [list(r) for r in openpyxl.load_workbook(P/'wb_income_history.xlsx', data_only=True)['Country Analytical History'].iter_rows(values_only=True)]
col = {int(v): i for r in ws for i, v in enumerate(r) if any(str(x).startswith('Data for calendar') for x in r) and isinstance(v, int)}
group = {r[0]: r for r in ws if r[0]}
WORD = {'H': 'high', 'UM': 'upper middle', 'LM': 'lower middle', 'L': 'low'}
g = lambda k, y: WORD.get(str(group[k][col[y]]).strip('* '), '') if k in group else ''
rows = []
for k in name:
    a, c = aid['V'].get(k, {}), aid['Q'].get(k, {})
    years = [y for y in range(1961, 2025) if a.get(y, 0) > 0]
    if not years:
        continue
    base = sum(1961 <= y <= 1970 for y in years) >= 3
    still = all(y in years for y in (2022, 2023, 2024))
    f = [y for y in inc.get(k, {}) if 1961 <= y <= 1970]
    i0, i1 = (inc[k][min(f)], inc[k].get(2024)) if f else (None, None)
    rows.append(dict(iso=k, country=name[k], in_the_98='yes' if base else 'no', verdict=('still on aid in 2022, 2023 and 2024' if still else 'out of the count') if base else '',
        years_with_aid_1961_1970=sum(y <= 1970 for y in years), years_with_aid_1961_2024=len(years), years_without_1961_2024=64-len(years), last_year_with_aid_to_2024=max(years),
        aid_2022_musd=a.get(2022, 0), aid_2023_musd=a.get(2023, 0), aid_2024_musd=a.get(2024, 0), aid_2025_musd=a.get(2025, 0),
        aid_1961_2024_musd_in_2024_dollars=round(sum(v for y, v in c.items() if 1961 <= y <= 2024 and v > 0), 1),
        income_first_year=min(f) if f else '', income_first=round(i0) if i0 else '', income_2024=round(i1) if i1 else '', times_as_rich=round(i1/i0, 2) if i0 and i1 else '',
        world_bank_group_by_2024_income=g(k, 2024), world_bank_group_by_2025_income=g(k, 2025)))
rows.sort(key=lambda r: (r['in_the_98'] == 'no', r['verdict'] == 'out of the count', -r['years_with_aid_1961_2024'], r['country']))
with (OUT/'WHOLE.tsv').open('w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(rows[0]), delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
with (OUT/'AID_BY_YEAR.tsv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['iso', 'country', *range(1961, 2026)])
    for r in rows:
        w.writerow([r['iso'], r['country'], *(aid['V'].get(r['iso'], {}).get(y, 0) for y in range(1961, 2026))])
print(len(rows), sum(r['in_the_98'] == 'yes' for r in rows), sum(r['verdict'].startswith('still') for r in rows))
