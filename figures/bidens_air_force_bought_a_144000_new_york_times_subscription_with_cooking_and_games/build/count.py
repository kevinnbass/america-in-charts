#!/usr/bin/env python3
"""What federal agencies and the House of Representatives paid The New York Times in budget year 2022, counted again.
  python3 -IB build/count.py                  adds up the tables and tests the numbers in README.md, LIMITS.md and ALT.txt
  python3 -IB build/count.py --papers FOLDER  makes the tables again from the original files (names and addresses: sources.tsv) and compares
Standard library only."""
import csv, io, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; bad = 0
def table(f): return list(csv.DictReader(open(ROOT / 'tables' / f, encoding='utf-8', newline=''), delimiter='\t'))
def cents(s): return round(float(str(s).replace(',', '')) * 100)
def ok(what, good):
    global bad; bad += not good; print('OK  ' if good else 'BAD ', what)
def by_office(rows):
    c = {}
    for r in rows: c[r['signed by']] = c.get(r['signed by'], 0) + cents(r['dollars'])
    return sorted(c.items(), key=lambda t: -t[1])

F, C, H = table('contracts_budget_year_2022.tsv'), table('contracts_calendar_year_2022.tsv'), table('house_payments_budget_year_2022.tsv')
f, c = by_office(F), by_office(C); T = {n: ' '.join((ROOT / n).read_text(encoding='utf-8').split()) for n in ('README.md', 'LIMITS.md', 'ALT.txt')}
ok('budget year: 20 contract actions, 10 offices, $394,928.29', (len(F), len(f), sum(v for _, v in f)) == (20, 10, 39492829))
ok('budget year: the Air Force first, $144,000, then the SEC, $67,783', f[:2] == [('Department of the Air Force', 14400000), ('Securities and Exchange Commission', 6778300)])
ok('calendar year: the Air Force first, $144,000, then the SEC, $59,503', c[:2] == [('Department of the Air Force', 14400000), ('Securities and Exchange Commission', 5950300)])
q = {}
for r in H: q[r['quarter']] = q.get(r['quarter'], 0) + cents(r['dollars'])
ok('the House: 1,401 payments, $206,541.31', (len(H), sum(q.values())) == (1401, 20654131))
ok('the House, January to September 2022: $183,854.92', sum(v for k, v in q.items() if k != 'q4_2021') == 18385492)
ok('the largest payment of the House: $104,000 on March 18, 2022', max((cents(r['dollars']), r['paid']) for r in H) == (10400000, '18-Mar-22'))
for n in ('README.md', 'ALT.txt'):
    for k, v in f: ok(f'{n} says ${v / 100:,.0f} ({k})', f'${v / 100:,.0f}' in T[n])
for n, w in (('README.md', '$394,928'), ('README.md', '$206,541'), ('LIMITS.md', '$206,541'), ('LIMITS.md', '1,401'), ('LIMITS.md', '$183,855'), ('LIMITS.md', '$104,000'), ('LIMITS.md', '$59,503'), ('ALT.txt', '$394,928')): ok(f'{n} says {w}', w in T[n])

if '--papers' in sys.argv:
    P = Path(sys.argv[sys.argv.index('--papers') + 1])
    for g, name, rows in (('usaspending_nyt_transactions_fy2022.json', 'budget year', F), ('usaspending_nyt_transactions_calendar_2022.json', 'calendar year', C)):
        j = json.loads((P / g).read_text(encoding='utf-8')); key = lambda r: tuple(map(str, r))
        a = sorted(key((r['Award ID'], r['Mod'], r['Action Date'], cents(r['Transaction Amount']), r['Awarding Sub Agency'], r['Transaction Description'])) for r in j['results'])
        ok(f'{name}: every row as in {g}', not j['page_metadata']['hasNext'] and a == sorted(key((r['contract'], r['change'], r['date'], cents(r['dollars']), r['signed by'], r['what the record says'])) for r in rows))
    j = json.loads((P / 'FA860422PB032_award.json').read_text(encoding='utf-8'))
    ok('the contract: words, sum, day, who signed, who funded', (j['description'], j['total_obligation'], j['date_signed'], j['awarding_agency']['subtier_agency']['name'], j['funding_agency']['office_agency_name']) == ('NYT DIGITAL NEWSPAPER, COOKING, AND GAMES SUBSCRIPTION', 144000.0, '2022-09-29', 'Department of the Air Force', 'MILITARY COMMUNITY & FAMILY POLICY'))
    n = s = 0
    for k in ('q4_2021', 'q1_2022', 'q2_2022', 'q3_2022'):
        for r in csv.DictReader(io.StringIO((P / f'house_disbursements_{k}.csv').read_bytes().decode('utf-8-sig', 'replace'))):
            r = {(x or '').strip(): v for x, v in r.items()}
            if r['SORT SEQUENCE'] == 'DETAIL' and re.search(r'\bNYTIMES|NEW YORK TIMES', (r['VENDOR NAME'] or '').upper()): n += 1; s += cents(r['AMOUNT'])
    ok(f'the House, out of the four original files: {n:,} payments, ${s / 100:,.2f}', (n, s) == (1401, 20654131))
print('CHECK: PASS' if not bad else f'CHECK: {bad} BAD'); sys.exit(bool(bad))
