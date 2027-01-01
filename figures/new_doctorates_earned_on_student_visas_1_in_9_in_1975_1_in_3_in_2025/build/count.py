#!/usr/bin/env python3
"""New doctorates of American universities by citizenship: makes the tables from sources/ and checks every number of the post.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in the post; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def yearly():
    """year: all, citizens and permanent residents, temporary visas, unknown. 1975 to 2004 from table 1-6, 2005 to 2025 from figures 1 and 2 of the newest report, which carry the office's corrections."""
    Y = {}
    for r in tsv('table_1_6_all_fields_five_editions.tsv'): Y[int(r['year'])] = tuple(int(r[k]) for k in ('all_doctorates', 'us_citizens_and_permanent_residents', 'temporary_visa_holders', 'citizenship_unknown'))
    T = dict(Y); A = {int(r['year']): int(r['all_doctorates']) for r in tsv('report_2025_figure_1_all_doctorates_1958_2025.tsv')}
    for r in tsv('report_2025_figure_2_by_citizenship_2005_2025.tsv'):
        y = int(r['year']); u = int(r['se_citizens_and_permanent_residents']) + int(r['other_citizens_and_permanent_residents']); t = int(r['se_temporary_visa_holders']) + int(r['other_temporary_visa_holders']); Y[y] = (A[y], u, t, A[y] - u - t)
    return dict(sorted(Y.items())), T, A
Y, TABLE, ALL = yearly()
def pct(y): return 100 * Y[y][2] / Y[y][0]
SUMS = ('Science and engineering', 'Non-science and engineering')
def fields():
    """field: first year, share then, share in 2025, counts"""
    F = {}
    for r in tsv('table_1_6_by_field_editions_2023_and_2025.tsv'): F.setdefault(r['field'], {})[int(r['year'])] = tuple(int(r[k]) if r[k] else 0 for k in ('all_doctorates', 'us_citizens_and_permanent_residents', 'temporary_visa_holders', 'citizenship_unknown'))
    out = {}
    for f, d in F.items():
        if f in SUMS: continue
        a = min(y for y in d if d[y][0]); out[f] = (a, 100 * d[a][2] / d[a][0], 100 * d[2025][2] / d[2025][0], d[a], d[2025])
    return dict(sorted(out.items(), key=lambda k: -k[1][2]))
FIELDS = fields()
def tables():
    T = {'1_new_doctorates_by_citizenship_1975_2025.tsv': [['year', 'all_new_doctorates', 'us_citizens_and_permanent_residents', 'temporary_visa_holders', 'citizenship_unknown', 'temporary_visa_percent_of_all', 'temporary_visa_percent_of_known']] + [[y, *v, f'{pct(y):.1f}', f'{100 * v[2] / (v[0] - v[3]):.1f}'] for y, v in Y.items()]}
    T['2_by_field_then_and_2025.tsv'] = [['field', 'first_year', 'all_then', 'temporary_visa_then', 'percent_then', 'all_2025', 'temporary_visa_2025', 'percent_2025']] + [[f, a, d[0], d[2], f'{p:.1f}', e[0], e[2], f'{q:.1f}'] for f, (a, p, q, d, e) in FIELDS.items()]
    g = [Y[2025][i] - Y[1975][i] for i in range(4)]
    T['3_who_earned_the_added_doctorates.tsv'] = [['who', '1975', '2025', 'added', 'percent_of_all_added']] + [[n, Y[1975][i], Y[2025][i], g[i], f'{100 * g[i] / g[0]:.1f}'] for i, n in enumerate(('all', 'us_citizens_and_permanent_residents', 'temporary_visa_holders', 'citizenship_unknown'))]
    return {k: '\n'.join('\t'.join(map(str, x)) for x in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x, True)
    a, b = Y[1975], Y[2025]
    ok('every year from 1975 to 2025 is there', list(Y), list(range(1975, 2026))); ok('the parts add up in every year of table 1-6', all(v[0] == sum(v[1:]) for v in TABLE.values()), True)
    ok('1 in so many, 1975 and 2025', (round(100 / pct(1975)), round(100 / pct(2025))), (9, 3)); ok('percent, 1975 and 2025', (round(pct(1975), 1), round(pct(2025), 1)), (10.8, 32.8))
    ok('doctorates added since 1975: all, citizens and permanent residents, temporary visas, unknown', [b[i] - a[i] for i in range(4)], [26063, 7363, 15778, 2922]); ok('temporary visas, part of the added doctorates in percent', round(100 * (b[2] - a[2]) / (b[0] - a[0]), 1), 60.5)
    ok('more than half of the added, even if every unknown one were a citizen', b[2] - a[2] > (b[1] - a[1]) + (b[3] - a[3]), True); ok('1975: highest possible share if every unknown one had a temporary visa', round(100 * (a[2] + a[3]) / a[0], 1), 12.4)
    ok('1975 is the lowest year', min(Y, key=pct), 1975); ok('2007 in percent', round(pct(2007)), 31); ok('since 2007, lowest and highest', (round(min(pct(y) for y in Y if y >= 2007), 1), round(max(pct(y) for y in Y if y >= 2007), 1)), (28.4, 34.2)); ok('1990 in percent', round(pct(1990), 1), 22.6)
    ok('added from 2007 to 2025: citizens and permanent residents, temporary visas', [b[i] - Y[2007][i] for i in (1, 2)], [6734, 4217])
    e, c = FIELDS['Engineering'], FIELDS['Computer and information sciences']; ok('engineering, 1975 and 2025', (e[0], round(e[1]), round(e[2])), (1975, 27, 50)); ok('engineering is more than half', 2 * e[4][2] > e[4][0], True); ok('computer science, first year and 2025', (c[0], round(c[1]), round(c[2])), (1978, 22, 56)); ok('higher in every field', all(q > p for _, p, q, _, _ in FIELDS.values()), True)
    s = {int(r['year']): r for r in tsv('table_2_8_plan_to_stay_2019_2025.tsv')}; ok('intend to stay, 2025, percent', s[2025]['percent_who_intend_to_stay'], '75.4'); ok('same number of people in tables 1-6, 2-8 and figure 2', (TABLE[2025][2], int(s[2025]['temporary_visa_holders']), b[2]), (19340,) * 3)
    k = {r['country_or_economy']: int(r['doctorates_earned_by_temporary_visa_holders']) for r in tsv('table_7_8_countries_2025.tsv')}; ok('China and India', (k['China, with Hong Kong'], k['India']), (6545, 2715)); ok('China is the largest', max((v, n) for n, v in k.items() if 'All' not in n and 'Top' not in n)[1], 'China, with Hong Kong')
    d = max(abs(TABLE[y][2] / TABLE[y][0] * 100 - pct(y)) for y in Y); ok('older editions and the newest report differ by less than half a point in every year', d < .5, True)
    ok('totals of table 1-6 and figure 1 are the same up to 2016', all(TABLE[y][0] == ALL[y] for y in Y if y <= 2016), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
