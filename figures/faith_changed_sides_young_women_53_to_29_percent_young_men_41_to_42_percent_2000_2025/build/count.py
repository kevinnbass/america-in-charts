#!/usr/bin/env python3
"""Young women, young men and religion: makes tables/ from sources/ and tests the numbers of the page.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check gallup=FILE pew16=FILE pew16a=FILE pew26=FILE   also looks up every row and passage in a page that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
VI, AT, PA, PEW, QUO, WORLD = (tsv(n) for n in ('gallup_religion_very_important_by_sex_and_age', 'gallup_at_services_at_least_monthly_by_sex_and_age', 'gallup_at_services_at_least_monthly_age_18_29_by_party', 'pew_2025_2026_men_and_women_by_birth_years', 'quotations', 'pew_2008_2015_religion_very_important_men_and_women_84_countries'))
FIRST, LAST = '2000-2001', '2024-2025'
def line(rows, col): return {r['years']: int(r[col]) for r in rows}
def tables():
    a = [['years', 'women_18_29_very_important', 'men_18_29_very_important', 'women_minus_men', 'women_18_29_monthly', 'men_18_29_monthly', 'women_minus_men_monthly']]
    for v, t in zip(VI, AT):
        assert v['years'] == t['years']; w, m, x, y = (int(z) for z in (v['women_18_29'], v['men_18_29'], t['women_18_29'], t['men_18_29']))
        a.append([v['years'], str(w), str(m), f'{w - m:+d}', str(x), str(y), f'{x - y:+d}'])
    b = [['group', 'measure', FIRST, LAST, 'points']]
    for rows, name, end in ((VI, 'very important', ''), (AT, 'services at least monthly', ''), (PA, 'services at least monthly', '_18_29')):
        for c in list(rows[0])[1:]: s = line(rows, c); b.append([c + end, name, str(s[FIRST]), str(s[LAST]), f'{s[LAST] - s[FIRST]:+d}'])
    c = [['years', 'women', 'men', 'men_for_every_100_women', 'women_for_every_100_men']]
    for v in VI: w, m = int(v['women_18_29']), int(v['men_18_29']); c.append([v['years'], str(w), str(m), str(round(100 * m / w)), str(round(100 * w / m))])
    return {'1_young_women_and_men_2000_2025': a, '2_every_age_2000_2001_and_2024_2025': b, '3_matched_up_ages_18_29_very_important': c}
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    return ' '.join(re.sub(r"[^\w' ]+", ' ', s.replace('\u2019', "'").lower()).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, rows in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == text(rows), True)
    w, m, aw, am = line(VI, 'women_18_29'), line(VI, 'men_18_29'), line(AT, 'women_18_29'), line(AT, 'men_18_29')
    ok('periods', len(w), 13)
    ok('women 18-29, very important, first and last', (w[FIRST], w[LAST]), (53, 29))
    ok('men 18-29, very important, first, 2022-2023, last', (m[FIRST], m['2022-2023'], m[LAST]), (41, 28, 42))
    ok('lowest period of the men', min(m, key=m.get), '2022-2023')
    ok('the women lost', w[FIRST] - w[LAST], 24)
    fall = {r[0]: int(r[4]) for r in tables()['2_every_age_2000_2001_and_2024_2025'] if r[1] == 'very important'}
    ok('largest fall of the eight groups', (min(fall, key=fall.get), sorted(fall.values())[:2]), ('women_18_29', [-24, -18]))
    ok('groups that did not end lower', [g for g in fall if fall[g] >= 0], ['men_18_29'])
    ok('periods with more women than men', [y for y in w if w[y] > m[y]] == [y for y in w if y not in ('2020-2021', LAST)], True)
    ok('services, women first and last', (aw[FIRST], aw[LAST]), (52, 39))
    ok('services, men first, 2022-2023, last', (am[FIRST], am['2022-2023'], am[LAST]), (45, 33, 40))
    ok('women lead at 30 and older in the last period', [a for a in ('30_49', '50_64', '65_plus') if line(VI, 'women_' + a)[LAST] > line(VI, 'men_' + a)[LAST]], ['30_49', '50_64', '65_plus'])
    ok('men for every 100 women, first; women for every 100 men, last', (round(100 * m[FIRST] / w[FIRST]), round(100 * w[LAST] / m[LAST])), (77, 69))
    ok('by party at services, first and last', [(line(PA, c)[FIRST], line(PA, c)[LAST]) for c in ('republican_women', 'democratic_women', 'republican_men', 'democratic_men')], [(63, 58), (50, 31), (55, 52), (40, 26)])
    ok('84 countries: even, women, men', [int(r['countries']) for r in WORLD], [46, 36, 2]); ok('countries', sum(int(r['countries']) for r in WORLD), 84)
    p = next(r for r in PEW if '2004-08' in r['born']); ok('Pew, born 2004-08, very important, men and women', (p['men_very_important'], p['women_very_important']), ('37', '36'))
    ok('Pew, born 2004-08, monthly, men and women', (p['men_monthly'], p['women_monthly']), ('47', '35'))
    for k, f in files:
        with open(f, encoding='utf-8', errors='replace') as h: t = plain(h.read())
        if k == 'gallup':
            for rows in (VI, AT, PA):
                for r in rows:
                    v = list(r.values()); y = v[0].replace('-', ' '); nums = ' '.join(v[1:])
                    ok(f'gallup row {v[0]} {nums}', any(f'{z} {nums}' in t for z in ([y, '2020 2011'] if v[0] == '2010-2011' else [y])), True)
        if k == 'pew26':
            for r in PEW:
                v = list(r.values()); ok(f'pew26 row {v[0]}', ' '.join(re.sub(r'\W+', ' ', z) for z in (v[1], v[4])) in t and plain(f'{v[2]} {v[3]} {v[5]} {v[6]}') in t and plain(f'{v[8]} {v[9]} {v[11]} {v[12]}') in t and f'{v[7]} {v[10]}' in t, True)
        for q in QUO:
            if q['key'] == k: ok(f'{k}: {q["exact_words"][:60]}', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    args = sys.argv[1:]
    if '--check' not in args:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, rows in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(rows))
    sys.exit(check([x.split('=', 1) for x in args if '=' in x]))
