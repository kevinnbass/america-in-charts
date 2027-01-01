#!/usr/bin/env python3
"""Foster children in government offices: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the passages and the page; exit 1 on any difference
  python3 build/count.py --check audit=FILE   also looks up each passage in a text of the audit that you made yourself (pdftotext -layout)
Needs Python 3 and nothing else."""
import csv, datetime, os, re, sys, unicodedata
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
STATES, SAYS, FIG, WASH = tsv('sources/appendix_b_states.tsv'), {r['key']: r for r in tsv('sources/passages.tsv')}, tsv('sources/figures_3_and_4.tsv'), tsv('sources/washington_state_nights.tsv')
def words(key): return SAYS[key]['exact_words']
def num(key, i=0): return int(re.findall(r'\d[\d,]*', words(key))[i].replace(',', ''))
KINDS = {'hotels': 'hotels, motels, apartments, temporary rentals', 'offices': 'government offices', 'other_unlicensed': 'shelters, cabins, transitional centers and other places', 'type_not_given': 'kind of place not given'}
STAYS = {'hotels': num('hotels'), 'offices': num('offices'), 'other_unlicensed': num('other'), 'type_not_given': num('type_unknown')}
COUNTED = [r for r in STATES if r['answer'] == 'counted']
ALL, CHILDREN = sum(int(r['stays']) for r in COUNTED), sum(int(r['children'] or 0) for r in COUNTED)
def who(answer): return [r['state'] for r in STATES if r['answer'] == answer]
def marked(kind): return [r['state'] for r in STATES if r[kind]]
def figure(n): return [(r['group'], int(r['number'])) for r in FIG if r['figure'].startswith(n)]
LONG, LONGEST, YOUNG = dict(figure('3'))['11 days or more'], num('longest'), dict(figure('4'))['0 to 5 years']
WKINDS = ('hotel', 'leased_facility', 'night_to_night_foster_home', 'agency_office')
def wash(sheet): return [sum(int(r[k]) for r in WASH if r['sheet'] == sheet) for k in WKINDS]
def tables():
    share = lambda v, a: f'{100 * v / a:.0f}'
    T = {'1_stays_by_kind_of_place.tsv': [['kind_of_place', 'agencies', 'stays', 'percent_of_all_stays']] + [[KINDS[k], len(marked(k)), STAYS[k], share(STAYS[k], ALL)] for k in KINDS] + [['all', len(COUNTED), sum(STAYS.values()), '100']],
         '2_every_state.tsv': [['state', 'answer', 'children', 'stays_in_all_kinds_of_places', 'hotels', 'offices', 'other_unlicensed', 'kind_not_given', 'audit_page']] + [list(r.values()) for r in STATES],
         '3_length_of_stay.tsv': [['length', 'stays', 'percent']] + [[a, b, share(b, ALL)] for a, b in figure('3')] + [['all', ALL, '100']],
         '4_age_of_the_children.tsv': [['age', 'children', 'percent']] + [[a, b, share(b, CHILDREN)] for a, b in figure('4')] + [['all', CHILDREN, '100']],
         '5_washington_state_nights.tsv': [['months', *WKINDS, 'all']] + [[m, *wash(s), sum(wash(s))] for m, s in (('September 2025 to August 2026', 'August 2026'), ('September 2026', 'September 2026'))]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def plain(s): return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'}))).strip()
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, read('tables/' + n) == x)
    ok('51 agencies: counted, used without a count, no use, no reply', [len(STATES), len(COUNTED), len(who('used_no_count')), len(who('no_use')), len(who('no_reply'))], [51, 34, 8, 7, 2])
    ok('used such places, as the audit prints it', [num('used_and_counted', i) for i in (0, 1)], [len(COUNTED) + len(who('used_no_count')), len(COUNTED)])
    ok('stays of the states add up to the printed total', [ALL, num('used_and_counted', 2)], [15705, 15705]); ok('children of the states add up', CHILDREN, 9045); ok('agencies with a number of children', sum(bool(r['children']) for r in COUNTED), 30)
    ok('the four kinds add up', sum(STAYS.values()), ALL); ok('offices by subtraction', ALL - STAYS['hotels'] - STAYS['other_unlicensed'] - STAYS['type_not_given'], STAYS['offices']); ok('office stays', STAYS['offices'], 2698); ok('hotel stays', STAYS['hotels'], 1922)
    ok('states without a kind add up to its total', sum(int(r['stays']) for r in COUNTED if r['type_not_given']), STAYS['type_not_given'])
    ok('marks: hotels, offices, other, not given', [len(marked(k)) for k in KINDS], [17, 22, 16, 7]); ok('D.C. marked offices, not hotels', ('D.C.' in marked('offices'), 'D.C.' in marked('hotels')), (True, False))
    ok('lengths add up', sum(v for _, v in figure('3')), ALL); ok('ages add up', sum(v for _, v in figure('4')), CHILDREN); ok('five or younger, in figure and passage', [YOUNG, num('youngest')], [1496, 1496]); ok('11 days or more, longest', [LONG, LONGEST], [2136, 251])
    ok('percent by length', [round(100 * v / ALL) for _, v in figure('3')], [60, 14, 14, 13])
    nov = num('georgia_days_2', 2) + 3 * num('georgia_days_2', 3); ok('Georgia: 21 + 3 x 3 days are all of November 2022', nov, (datetime.date(2022, 12, 1) - datetime.date(2022, 11, 1)).days); ok('Georgia: days in five stays', num('georgia_days_1') + nov, 70)
    ok('Thanksgiving 2022, the fourth Thursday of November', [d for d in range(1, 31) if datetime.date(2022, 11, d).weekday() == 3][3], 24)
    ok('dollars a day in Georgia', num('georgia_cost_2'), 1200)
    ok('Washington State, 12 months and September 2026', [wash('August 2026'), sum(wash('August 2026')), wash('September 2026')], [[125, 595, 25, 4], 749, [0, 43, 0, 1]])
    page = plain(read('README.md') + read('LIMITS.md') + read('ALT.txt')); known = {f'{int(x):,}' for x in re.findall(r'\d{4,}', ' '.join(v for k, v in tables().items()))} | {'1,200', f'{STAYS["offices"]:,}'}
    for v in (STAYS['offices'], STAYS['hotels'], ALL, CHILDREN, YOUNG, LONG, LONGEST, 749): ok(f'{v:,} stands on the page', f'{v:,}' in page)
    ok('no other large number on the page', sorted(set(re.findall(r'\d{1,3}(?:,\d{3})+', page)) - known), [])
    rows = [l for l in read('README.md').splitlines() if l.startswith('| ')]
    for r in COUNTED: ok('row on the page: ' + r['state'], any(l.startswith(f'| {r["state"]} |') and f'| {int(r["stays"]):,} |' in l for l in rows))
    said = [plain(r['exact_words']) for r in SAYS.values()]
    for q in [q for l in read('README.md').split('## Sources')[0].splitlines() for q in plain(l).split('"')[1::2] if len(q) > 15]: ok('quotation on the page is in the passages: ' + q[:50], any(q.rstrip('.,') in s for s in said))
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for r in SAYS.values():
            if r['paper'] == k: ok(f'{r["key"]} stands in the paper, page {r["page"]}', plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
