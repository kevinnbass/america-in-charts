"""count.py [--papers FOLDER] : adds up the tables again, holds the page's numbers against them, and stops at the first that changed."""
import argparse
import csv
import hashlib
import re
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+str(what))


def rows(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    # the fund: what came in, less what went out, is what is left
    d = {r['key']: Decimal(r['dollars']) for r in rows('tables/fund.tsv')}
    out = sum(v for k, v in d.items() if k.startswith('to_'))
    left = d['came_in']+d['interest']+d['other_income']-out-d['refunds']-d['fees']-d['bank']
    need(left == d['left'] == Decimal('0.56'), left)
    need((d['asked'], d['came_in'], d['usaid'], out) == (400000000, Decimal('21888100.53'), 10000000, Decimal('22261744.49')), 'the fund')
    # the register
    w = rows('tables/WHOLE.tsv')
    unif = [r for r in w if r['who'] != 'civilian']
    prov = [r for r in unif if r['result'] == 'proven']
    got = dict(rows=len(w), soldiers=sum(r['who'] == 'soldier' for r in w), police=sum(r['who'] == 'police' for r in w), proven=sum(r['result'] == 'proven' for r in w),
               proven_uniform=len(prov), jail=sum(r['jail_by_the_home_country'] == 'yes' for r in prov), open=sum(r['result'] == 'open' for r in w))
    need(got == dict(rows=871, soldiers=552, police=98, proven=367, proven_uniform=251, jail=102, open=215), got)
    for r in w:
        need(('Substantiated' in r['result_un_words']) == (r['result'] == 'proven'), 'result of row '+r['row'])
        jail = r['result'] == 'proven' and r['who'] != 'civilian' and 'jail' in r['final_action_un_words'].lower()
        need(jail == (r['jail_by_the_home_country'] == 'yes'), 'jail of row '+r['row'])
    for c in rows('tables/by_country.tsv'):
        q = [r for r in unif if r['country_in_the_un_table'] == c['country_in_the_un_table']]
        p = [r for r in q if r['result'] == 'proven']
        need([str(len(q)), str(len(p)), str(sum(r['jail_by_the_home_country'] == 'yes' for r in p))] == [c['allegations'], c['proven'], c['proven_with_jail']], c)
    cam = [r for r in prov if r['country_in_the_un_table'] == 'Cameroon']
    need((len(cam), sum(r['jail_by_the_home_country'] == 'yes' for r in cam)) == (45, 41), 'Cameroon')
    # America's payments in the books
    y = rows('tables/america_by_year.tsv')
    need([r['year'] for r in y] == [str(n) for n in range(2015, 2025)], 'years')
    need(abs(sum(int(r['together']) for r in y)-120799105426) <= 10, 'the ten years')
    need(all(abs(int(r['dues'])+int(r['voluntary_and_other'])-int(r['together'])) <= 1 for r in y), 'a year')
    need(len(rows('tables/inquiries.tsv')) == 15, 'inquiries')
    page, limits = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md'))
    for s in ('$21,888,100.53', '56 cents', '871 allegations', '41 of 45', 'In 102 of the 251', '$120,799,105,426', '9,792', '779', '1 of the 47'):
        need(s in page, 'not on the page: '+s)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if papers:
        for r in rows('sources.tsv'):
            need(hashlib.sha256((papers/r['file']).read_bytes()).hexdigest() == r['sha256'], 'changed: '+r['file'])
        with (papers/'un_table_allegations.csv').open(encoding='utf-8-sig', newline='') as f:
            raw = list(csv.DictReader(f, skipinitialspace=True))
        need(len(raw) == 871 and sum(bool(re.search(r'\bSubstantiated', r['result'])) for r in raw) == 367, 'the UN table itself')
        with (papers/'un_revenue_by_government.csv').open(encoding='utf-8-sig', newline='') as f:
            s = sum(float(r['amount'] or 0) for r in csv.DictReader(f) if r['government_donor'] == 'United States of America' and 2015 <= int(r['calendar_year']) <= 2024)
        need(round(s) == 120799105426 or round(s) == 120799105425, s)
        with (papers/'un_table_allegations.csv').open(encoding='utf-8-sig', newline='') as f:
            sent = [r['personnel_type'].split(' ')[0] for r in csv.DictReader(f, skipinitialspace=True) if r['referral_for_criminal_accountability'].strip() == 'Yes']
        need([sent.count(k) for k in ('Civilian', 'Police', 'Military')] == [27, 3, 3], 'referred for prosecution')
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'changed: '+f)
    print('count: PASS', got)


sys.dont_write_bytecode = True
main()
