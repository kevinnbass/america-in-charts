#!/usr/bin/env python3
"""Men among 100 flight attendants and 100 registered nurses, then and in 2025: makes tables/ from sources/ and counts.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one number has changed
  python3 build/count.py --check FILE [FILE ...]   also looks up the quotations in texts of the rulings and laws that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ACS = {r['occupation']: {k: int(v) for k, v in r.items() if k != 'occupation'} for r in tsv('acs_2025_us_rows')}
OLD = {r['year']: r for r in tsv('census_1970_registered_nurses')}
SAID = {r['key']: r for r in tsv('passages')}
RN = ['Registered nurses', 'Nurse anesthetists', 'Nurse midwives', 'Nurse practitioners']
def pct(m, t): return 100 * m / t
def margin(name):
    """90 percent margin of the share of men, by the Census Bureau's formula for a proportion"""
    r = ACS[name]; p = r['men'] / r['workers']; return 100 * (r['men_margin'] ** 2 - p * p * r['workers_margin'] ** 2) ** .5 / r['workers']
WOMEN_1967 = int(re.search(r'some (\d+)% of the', SAID['airlines_1967']['exact_words'])[1])
def nurses(): return sum(ACS[n]['men'] for n in RN), sum(ACS[n]['workers'] for n in RN)
SHARE = {('Flight attendants', 1967): 100 - WOMEN_1967, ('Flight attendants', 2025): pct(ACS['Flight attendants']['men'], ACS['Flight attendants']['workers']),
         ('Registered nurses', 1970): pct(int(OLD['1970']['male']), int(OLD['1970']['total'])), ('Registered nurses', 2025): pct(*nurses())}
def tables():
    m, t = nurses(); f = ACS['Flight attendants']; o = OLD['1970']
    a = [['job', 'year', 'men', 'all', 'men_percent', 'men_of_100', 'who_counted']]
    a.append(['Flight attendants', '1967', '', 'more than 23,000', str(100 - WOMEN_1967), str(100 - WOMEN_1967), 'the trial court, 311 F. Supp. 559, 564'])
    a.append(['Flight attendants', '2025', str(f['men']), str(f['workers']), f'{SHARE["Flight attendants", 2025]:.1f}', f'{SHARE["Flight attendants", 2025]:.0f}', 'Census Bureau, American Community Survey'])
    a.append(['Registered nurses', '1970', o['male'], o['total'], f'{SHARE["Registered nurses", 1970]:.1f}', f'{SHARE["Registered nurses", 1970]:.0f}', 'Census Bureau, census of 1970'])
    a.append(['Registered nurses, with nurse anesthetists, midwives and practitioners', '2025', str(m), str(t), f'{pct(m, t):.1f}', f'{pct(m, t):.0f}', 'Census Bureau, American Community Survey'])
    b = [['job', 'workers', 'men', 'women', 'men_percent']] + [[n, str(r['workers']), str(r['men']), str(r['women']), f'{pct(r["men"], r["workers"]):.1f}'] for n, r in ACS.items()]
    return {'1_men_of_100_then_and_2025': a, '2_the_lines_of_2025': b}
def text(t): return '\n'.join('\t'.join(r) for r in t) + '\n'
def plain(s): return re.sub(r'[\s-]+', '', re.sub(r'\*\d+', '', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': "'", '\u201d': "'", '"': "'", '\u00ad': None}))))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == text(t), True)
    for n, r in ACS.items(): ok(f'men and women add up, {n}', r['men'] + r['women'], r['workers'])
    for y, r in OLD.items(): ok(f'nurses {y} add up', int(r['male']) + int(r['female']), int(r['total'])); ok(f'percent women as printed, {y}', f'{pct(int(r["female"]), int(r["total"])):.1f}', r['percent_female_printed'])
    ok('men of 100', [round(v) for v in SHARE.values()], [4, 25, 3, 13]); ok('registered nurses alone, 2025', round(pct(ACS[RN[0]]['men'], ACS[RN[0]]['workers']), 1), 12.7)
    ok('margin, flight attendants, points', round(margin('Flight attendants'), 1), 2.3); ok('survey in an emergency: stewardesses, stewards', re.findall(r'(\d+)%', SAID['emergency']['exact_words'])[:2], ['25', '54'])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for s in ('20,785 of 762,298', '35,702 of 140,903', '374,751 of 2,902,859', '2.7', '25.3', '12.9', '2,822', '54%'): ok(f'on the page: {s}', s in page, True)
    if files:
        t = ''
        for p in files:
            with open(p, encoding='utf-8', errors='replace') as f: t += plain(re.sub(r'<[^>]+>', '', f.read()))
        for q in SAID.values(): ok(f'{q["key"]} is in a saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check([x for x in a if x != '--check']))
