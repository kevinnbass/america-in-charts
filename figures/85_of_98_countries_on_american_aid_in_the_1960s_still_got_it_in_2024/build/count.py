"""count.py [--papers FOLDER] : counts tables/ again, holds the page, the limits and the card in words against it, and stops at the first number that changed. With --papers it also counts the OECD's own file from scratch and checks the sum of every file."""
import argparse
import csv
import hashlib
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TERRITORIES = {'AIA', 'COK', 'HKG', 'MAC', 'MNP', 'MSR', 'NIU', 'SHN', 'TCA', 'PSE', 'XKV'}
GROUPS = {'ACP', 'LDC', 'EAC'}


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p, sep='\t'):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=sep))


def count(aid, first=1961, last=1970, years=3, floor=0):
    """aid: country -> year -> dollars in millions"""
    ok = lambda a, y: a.get(y, 0) >= floor if floor else a.get(y, 0) > 0
    then = {k for k, a in aid.items() if sum(ok(a, y) for y in range(first, last+1)) >= years}
    return then, {k for k in then if all(ok(aid[k], y) for y in (2022, 2023, 2024))}


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    aid = {r['iso']: {int(y): float(v) for y, v in r.items() if y.isdigit()} for r in rows(ROOT/'tables'/'AID_BY_YEAR.tsv')}
    whole = {r['iso']: r for r in rows(ROOT/'tables'/'WHOLE.tsv')}
    then, still = count(aid)
    off = then-still
    need((len(aid), len(then), len(still), len(off)) == (152, 98, 85, 13), f'the count: {len(aid)} {len(then)} {len(still)} {len(off)}')
    need({k for k, r in whole.items() if r['in_the_98'] == 'yes'} == then and {k for k, r in whole.items() if r['verdict'] == 'out of the count'} == off, 'WHOLE.tsv against AID_BY_YEAR.tsv')
    for k, r in whole.items():
        n = [y for y in range(1961, 2025) if aid[k][y] > 0]
        need((int(r['years_with_aid_1961_2024']), int(r['last_year_with_aid_to_2024']), float(r['aid_2024_musd'])) == (len(n), max(n), aid[k][2024]), 'row '+k)
    every = {k for k in still if all(aid[k][y] > 0 for y in range(1961, 2025))}
    need(len(every) == 33 and {'THA', 'PAN', 'CRI'} <= every, 'aid in every year')
    need(sum(aid[k][2024] >= 1 for k in still) == 83, 'a million or more in 2024')
    need(sum(aid[k][2024] < 5 for k in still) == 8, 'under five million in 2024')
    need(sum(sum(aid[k][y] <= 0 for y in range(1961, 2025)) >= 15 for k in still) == 16, '15 years or more without')
    need(round(aid['PAN'][2024]) == 58 and round(aid['CRI'][2024]) == 44 and round(aid['PAN'][2024]+aid['CRI'][2024]) == 102 and round(aid['THA'][2024]) == 88, 'Panama, Costa Rica, Thailand')
    need(round(float(whole['THA']['times_as_rich'])) == 11 and whole['THA']['income_first_year'] == '1961', 'Thailand, income')
    need(round(float(whole['KOR']['times_as_rich'])) == 35 and round(float(whole['SGP']['times_as_rich'])) == 18, 'South Korea, Singapore, income')
    high = lambda s: {k for k in s if whole[k]['world_bank_group_by_2024_income'] == 'high'}
    need(len(high(off)) == 12 and off-high(off) == {'IRN'} and high(still) == {'PAN', 'CRI', 'GUY'}, 'high income')
    t = [float(whole[k]['times_as_rich']) for k in still if whole[k]['times_as_rich']]
    need((len(t), sum(x > 1 for x in t), sum(x >= 2 for x in t)) == (73, 65, 43), 'richer')
    need(sum(aid[k][2025] > 0 for k in then) == 84, '2025')
    need((round(sum(aid[k][2024] for k in still)/1000, 1), round(sum(aid[k][2025] for k in still)/1000, 1)) == (20.3, 12.6), 'sums of 2024 and 2025')
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for kw, want in (({}, (98, 85)), (dict(years=1), (99, 86)), (dict(years=5), (87, 77)), (dict(years=10), (54, 48)), (dict(floor=1), (79, 70))):
        x = tuple(map(len, count(aid, **kw)))
        need(x == want, f'other rule {kw}: {x}')
        need(f'| {x[0]} | {x[1]} | {round(100*x[1]/x[0])}% |' in page, f'not on the page: {x}')
    for s in ('85 of them still got it in 2024, and 13 were out of the count', '33 of the 85', '$102 million together', '84 of the 98', '$20.3 billion in 2024 to $12.6 billion'):
        need(s in page, 'not on the page: '+s)
    for s in ('12 of the 13', '65 are richer', '43 at least twice', '52 of the 85', '16 of them 15 years', '76 of 86', '84 of the 98', '86 of 98', '85 of 101', '85 of 105'):
        need(s in limits, 'not in the limits: '+s)
    for k in off-{'ISR'}:                                        # the card gives Israel no year
        need(re.search(rf"{whole[k]['country'].split(' and ')[0]} {whole[k]['last_year_with_aid_to_2024']}", alt), 'not in the card in words: '+k)
    for head, n in (('## The 13 that are out of the count', 13), ('## The 85 that were still on it in 2024', 85)):
        part = page.split(head+'\n')[1].split('\n## ')[0]
        need(sum(x.startswith('| ') for x in part.splitlines())-2 == n, 'rows on the page: '+head)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if papers:
        for r in rows(ROOT/'sources.tsv'):
            need(hashlib.sha256((papers/r['file']).read_bytes()).hexdigest() == r['sha256'], 'changed: '+r['file'])
        raw = {'V': {}, 'Q': {}}
        for r in rows(papers/'oecd_usa_gross_aid.csv', ','):
            k = r['RECIPIENT']
            need(r['MEASURE'] == '240' and r['DONOR'] == 'USA', 'not the gross aid of the United States')
            if len(k) == 3 and k.isalpha() and k not in TERRITORIES | GROUPS and r['OBS_VALUE']:
                raw[r['PRICE_BASE']].setdefault(k, {})[int(r['TIME_PERIOD'])] = float(r['OBS_VALUE'])
        need(count(raw['V']) == (then, still) and count(raw['Q']) == (then, still), 'the OECD file against the tables')
        need(tuple(map(len, count(raw['V'], 1960, 1969))) == (98, 85), '1960 to 1969')
        need([tuple(map(len, count(raw['Q'], floor=n))) for n in (1, 10)] == [(86, 76), (73, 60)], 'floors in 2024 dollars')
        ends = {}
        for r in rows(papers/'oecd_all_donors_13.csv', ','):
            if r['OBS_VALUE'] and float(r['OBS_VALUE']):
                ends[r['RECIPIENT']] = max(ends.get(r['RECIPIENT'], 0), int(r['TIME_PERIOD']))
        same = {k for k in off if ends[k] == max(y for y in range(1961, 2025) if aid[k][y] > 0)}
        need(same == {'BRB', 'CHL', 'CYP', 'ISR', 'SAU', 'SGP', 'KOR', 'TTO', 'URY'}, 'rows that end for every donor in the same year')
        for k in off-{'IRN'}:
            need(re.search(rf"\| {whole[k]['country']} \| {whole[k]['last_year_with_aid_to_2024']} \| {ends[k]} \|", page), 'last years on the page: '+k)
        paid = {}
        for r in rows(papers/'usaid_payments_to_the_13.tsv'):
            paid.setdefault(r['country'], {})[int(r['budget_year'])] = int(r['usaid_disbursements_usd'])
        need({k for k, p in paid.items() if all(p.get(y, 0) > 0 for y in (2022, 2023, 2024))} == {'Barbados', 'Israel', 'Malta', 'Korea, Republic of', 'Taiwan', 'Trinidad and Tobago'}, 'payments by USAID')
        need({k for k, p in paid.items() if all(p.get(y, 0) > 1e6 for y in (2022, 2023, 2024))} == {'Israel'}, 'payments by USAID over a million')
    print('count: PASS 98 countries, 85 still on it, 13 out of the count'+(', the OECD file counted from scratch' if papers else ''))


if __name__ == '__main__':
    main()
