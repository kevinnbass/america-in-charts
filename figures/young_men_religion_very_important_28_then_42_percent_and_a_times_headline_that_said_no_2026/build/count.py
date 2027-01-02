#!/usr/bin/env python3
"""Young men and young women in Gallup's tables: makes tables/ from sources/ and tests the numbers of the page.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check gallup=FILE pew26=FILE pew25=FILE   also looks up every row and quotation in a page that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
VI, AT, PA, PEW, QUO = (tsv(n) for n in ('gallup_religion_very_important_by_sex_and_age', 'gallup_at_services_at_least_monthly_by_sex_and_age', 'gallup_at_services_at_least_monthly_age_18_29_by_party', 'pew_2025_2026_men_and_women_by_birth_years', 'quotations'))
def line(rows, col): return {r['years']: int(r[col]) for r in rows}
def tables():
    a = [['years', 'men_18_29_very_important', 'women_18_29_very_important', 'men_18_29_monthly', 'women_18_29_monthly']]
    a += [[v['years'], v['men_18_29'], v['women_18_29'], t['men_18_29'], t['women_18_29']] for v, t in zip(VI, AT) if v['years'] == t['years']]
    b = [['group', 'measure', '2022-2023', '2024-2025', 'points']]
    def add(g, m, rows, col): s = line(rows, col); x, y = s['2022-2023'], s['2024-2025']; b.append([g, m, str(x), str(y), f'{y - x:+d}'])
    for c in list(VI[0])[1:]: add(c, 'very important', VI, c)
    for c in list(AT[0])[1:]: add(c, 'services at least monthly', AT, c)
    for c in list(PA[0])[1:]: add(c + '_18_29', 'services at least monthly', PA, c)
    return {'1_young_men_and_women_2000_2025': a, '2_change_from_2022_2023_to_2024_2025': b}
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)))
    return ' '.join(re.sub(r"[^\w' ]+", ' ', s.replace('\u2019', "'").lower()).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, rows in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == text(rows), True)
    m, w, a, aw = line(VI, 'men_18_29'), line(VI, 'women_18_29'), line(AT, 'men_18_29'), line(AT, 'women_18_29')
    ok('periods', len(m), 13)
    ok('men 18-29, very important, 2022-2023 and 2024-2025', (m['2022-2023'], m['2024-2025']), (28, 42))
    ok('women 18-29, very important, the same', (w['2022-2023'], w['2024-2025']), (32, 29))
    ok('the share of men grew by half', m['2024-2025'] / m['2022-2023'], 1.5)
    ok('periods in which young men are ahead of young women by more than 5 points', [y for y in m if m[y] - w[y] > 5], ['2024-2025'])
    ok('men 18-29, services at least monthly', (a['2022-2023'], a['2024-2025']), (33, 40))
    ok('women 18-29, services at least monthly', (aw['2022-2023'], aw['2024-2025']), (36, 39))
    ok('by party, 2022-2023 and 2024-2025', [(line(PA, c)['2022-2023'], line(PA, c)['2024-2025']) for c in ('republican_men', 'democratic_men', 'republican_women', 'democratic_women')], [(45, 52), (23, 26), (50, 58), (30, 31)])
    p = next(r for r in PEW if '2004-08' in r['born']); ok('Pew, born 2004-08, men and women monthly', (p['men_monthly'], p['women_monthly']), ('47', '35'))
    ok('Pew, born 2004-08, men and women very important', (p['men_very_important'], p['women_very_important']), ('37', '36'))
    key = {'gallup': None, 'pew25': '2025/12/08', 'pew26': '2026/10/28'}
    for k, f in files:
        with open(f, encoding='utf-8', errors='replace') as h: t = plain(h.read())
        if k == 'gallup':
            for rows in (VI, AT, PA):
                for r in rows:
                    v = list(r.values()); y = '2020 2011' if v[0] == '2010-2011' else v[0].replace('-', ' ')
                    alt = '2010 2011' if v[0] == '2010-2011' else y; nums = ' '.join(v[1:])
                    ok(f'gallup row {v[0]} {nums}', f'{y} {nums}' in t or f'{alt} {nums}' in t, True)
        else:
            for q in QUO:
                if key[k] in q['address']: ok(f'{k}: {q["exact_words"][:50]}', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    args = sys.argv[1:]
    if '--check' not in args:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, rows in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(rows))
    sys.exit(check([x.split('=', 1) for x in args if '=' in x]))
