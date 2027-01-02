#!/usr/bin/env python3
"""The federal hiring rule of 1979 and who is short by its test (Python 3, standard library only).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards; exit 1 on any difference"""
import csv, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
KINDS, PEOPLE, EEOC, WORDS = tsv('program_reports_kinds_of_jobs'), tsv('program_reports_men_and_women'), tsv('eeoc_2021_rows'), {r['key']: r['exact_words'] for r in tsv('rule_passages')}
def people(year, group, sex):
    r = next(r for r in PEOPLE if r['fiscal_year'] == str(year) and r['group'] == group); return 100 * int(r[sex]) / int(r['all'])
def women(year, kind): return float(next(r for r in KINDS if r['fiscal_year'] == str(year) and r['category'] == kind)['women_percent_as_printed'])
def men(year, kind): return round(100 - women(year, kind), 1)
def verdict(w, lw):
    """what the definition says of a kind of job with w percent women when women are lw percent of the labor force"""
    if w < lw: return 'short of women', 'yes'
    if 100 - w < 100 - lw: return 'below the share of men', 'no word for it'
    return 'neither', ''
def rows(year):
    lw = people(year, 'labor force', 'women'); o = []
    for r in KINDS:
        if r['fiscal_year'] == str(year):
            w = float(r['women_percent_as_printed']); v = verdict(w, lw); o.append([r['category'], f'{w:.1f}', f'{100 - w:.1f}', f'{w - lw:+.1f}', v[0], v[1]])
    return o
def tables():
    H = ['kind_of_federal_job', 'women_percent', 'men_percent', 'women_minus_their_share_of_the_labor_force_points', 'who_is_below_their_share', 'does_the_definition_count_it']
    T = {f'{i}_kinds_of_jobs_{y}.tsv': [H] + rows(y) for i, y in ((1, 2025), (2, 2024))}
    T['3_grades_and_agencies_2021.tsv'] = [['group', 'all', 'men', 'women', 'men_percent', 'women_percent']] + [[r['group'], r['all'], r['men'], r['women'], f"{100 * int(r['men']) / int(r['all']):.1f}", f"{100 * int(r['women']) / int(r['all']):.1f}"] for r in EEOC]
    T['4_men_and_women_in_all.tsv'] = [['fiscal_year', 'group', 'men_percent', 'women_percent']] + [[r['fiscal_year'], r['group']] + [f"{people(r['fiscal_year'], r['group'], s):.1f}" for s in ('men', 'women')] for r in PEOPLE]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {a} | {w}% | {m}% | {v} | {d or "nobody"} |' for a, w, m, _, v, d in rows(2025)]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the table on the page', all(r in page.splitlines() for r in page_rows()))
    ok('the definition on the page', WORDS['definition'] in page)
    ok('labor force 2025, women and men', [round(people(2025, 'labor force', s)) for s in ('women', 'men')], [47, 53])
    ok('federal workforce 2025, women and men', [round(people(2025, 'federal workforce', s)) for s in ('women', 'men')], [46, 54])
    ok('women, administrative, 2025 and 2024', [women(y, 'Administrative') for y in (2025, 2024)], [43.3, 44.1])
    ok('men, clerical, 2025 and 2024', [men(y, 'Clerical') for y in (2025, 2024)], [38.0, 36.0])
    ok('men, professional, 2025 and 2024', [men(y, 'Professional') for y in (2025, 2024)], [48.0, 47.9])
    ok('men and women make up the whole', all(int(r['men']) + int(r['women']) == int(r['all']) for r in PEOPLE))
    ok('printed shares agree with the other table of each report, within 1.5 points', all(abs(100 * float(r['women_percent_of_workforce']) / (float(r['women_percent_of_workforce']) + float(r['men_percent_of_workforce'])) - float(r['women_percent_as_printed'])) < 1.5 for r in KINDS))
    ok('the same kinds of jobs fall on the same side in both years', [r[4] for r in rows(2025)] == [r[4] for r in rows(2024)])
    ok('grades in 2021, men in 1 to 10 and women in 11 and up', [round(100 * int(EEOC[0]['men']) / int(EEOC[0]['all']), 1), round(100 * int(EEOC[1]['women']) / int(EEOC[1]['all']), 1)], [42.1, 45.3])
    ok('the definition names women and minorities, and men nowhere', 'women or members of a minority group' in WORDS['definition'] and ' men' not in WORDS['definition'])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
