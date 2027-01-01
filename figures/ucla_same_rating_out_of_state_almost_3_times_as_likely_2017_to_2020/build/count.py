#!/usr/bin/env python3
"""UCLA, the same rating, two homes: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py             writes tables/*.tsv
  python3 build/count.py --check     counts again, compares tables, README.md and ALT.txt; exit 1 on any difference
  python3 build/count.py --check audit=FILE   also finds every passage of the audit in your own copy of the PDF (needs pdftotext)"""
import csv, hashlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read('sources/' + n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
SAYS = {q['key']: q for q in tsv('passages.tsv')}
OFFERS, FRESH, ALL = tsv('audit_figure_b4_ucla.tsv'), tsv('uc_ucla_freshmen_by_home.tsv'), tsv('uc_undergraduates_by_home.tsv')
HOMES = ('California', 'other_US_states', 'international')
def num(key, pattern): return re.search(pattern, SAYS[key]['words'].replace('\u2011', '-'))[1]
SHARE, IN, LOWER = int(num('share_2019_20', r'only (\d+) percent')), int(num('share_2019_20', r'about ([\d,]+)').replace(',', '')), int(num('lower_2019_20', r'more than ([\d,]+)').replace(',', ''))
PLACES, SWAPPED = int(num('replacement', r'replacement of (\d+)')), int(num('replaced', r'more than ([\d,]+)').replace(',', ''))
def tables():
    g = lambda y, h: next(q for q in FRESH if q['fall'] == y and q['home'] == h)
    t = {'1_what_the_audit_says.tsv': [['page', 'words']] + [[q['page'], q['words']] for q in SAYS.values() if q['paper'] == 'audit_2020'],
         '2_letters_and_science_2019_20.tsv': [['rating', 'admitted', 'share_admitted_percent', 'share_not_admitted_percent'], ['Recommend for Admission', f'about {IN}', SHARE, 100 - SHARE], ['lower than that', f'more than {LOWER}', 'not printed', 'not printed']],
         '3_ucla_freshman_offers_by_home.tsv': [['academic_year', 'california_percent', 'other_us_states_percent', 'international_percent', 'sum']] + [[*q.values(), f'{sum(float(v) for k, v in q.items() if k != "academic_year"):.1f}'] for q in OFFERS],
         '4_ucla_admitted_freshmen_grades_and_scores.tsv': [['fall', 'gpa_california', 'gpa_other_us_states', 'score_california', 'score_other_us_states', 'score_difference']] + [[y, a['unweighted_gpa_of_admitted'], b['unweighted_gpa_of_admitted'], a['test_score_of_admitted'], b['test_score_of_admitted'], int(b['test_score_of_admitted']) - int(a['test_score_of_admitted'])] for y in ('2017', '2018', '2019', '2020') for a, b in [(g(y, HOMES[0]), g(y, HOMES[1]))]],
         '5_university_of_california_undergraduates.tsv': [['fall', 'total', 'california', 'other_us_states', 'international', 'outside_california', 'outside_california_percent']] + [[*q.values(), int(q['other_us_states']) + int(q['international']), f"{100 * (int(q['other_us_states']) + int(q['international'])) / int(q['total']):.1f}"] for q in ALL]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check(opts):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}'); got == want or bad.append(what)
    T = tables(); readme = read('README.md'); alt = read('ALT.txt'); page = ' '.join((readme + alt).split())
    for n, x in T.items(): ok('table ' + n, read('tables/' + n) == x)
    ok('the audit says almost three times', 'almost three times more likely to be admitted than California resident applicants who received the same rating' in SAYS['same_rating']['words'])
    ok('18, 1,000, 1,100, 902, 3,000', [SHARE, IN, LOWER, PLACES, SWAPPED], [18, 1000, 1100, 902, 3000])
    ok('every line of the offers adds up to 100', all(abs(sum(float(q[k]) for k in list(q)[1:]) - 100) < 0.15 for q in OFFERS))
    ok('every fall adds up to its total', all(sum(int(q[k]) for k in ('california', 'other_us_states', 'international')) == int(q['total']) for q in ALL)); ok('no fall is missing', [int(q['fall']) for q in ALL], list(range(2009, 2026)))
    cells = lambda n: [l.split('\t') for l in T[n].splitlines()[1:]]
    for r in cells('3_ucla_freshman_offers_by_home.tsv'): ok(f'README, offers {r[0]}', f'| {r[0]} | {r[1]}% | {r[2]}% | {r[3]}% |' in readme)
    for r in cells('4_ucla_admitted_freshmen_grades_and_scores.tsv'): ok(f'README, grades {r[0]}', f'| {r[0]} | {r[1]} | {r[2]} | {int(r[3]):,} | {int(r[4]):,} |' in readme)
    for r in cells('5_university_of_california_undergraduates.tsv'):
        if int(r[0]) >= 2017: ok(f'README, undergraduates {r[0]}', f'| {r[0]} | {int(r[2]):,} | {int(r[3]):,} | {int(r[4]):,} | {r[6]}% |' in readme)
    ok('README, the two ratings', f'| Recommend for Admission | about {IN:,} | {SHARE}% |' in readme and f'| Lower than that | more than {LOWER:,} |' in readme)
    for q in re.findall(r'(?m)^> "(.+)"', readme): ok('quotation: ' + q[:50], any(q in s['words'] for s in SAYS.values()))
    for s in (f'{PLACES} undergraduates', f'more than {SWAPPED:,}', '$48,636', '$14,436', f'{100 - SHARE} percent were not', f'{SHARE} percent'): ok('in the words of the page: ' + s, s in page)
    for l in read('MANIFEST.sha256').splitlines():
        h, n = l.split('  ', 1)
        with open(f'{ROOT}/{n}', 'rb') as f: ok('unchanged: ' + n, hashlib.sha256(f.read()).hexdigest() == h)
    if 'audit' in opts:
        norm = lambda s: re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2011', '-').replace('\u201c', '"').replace('\u201d', '"')); x = norm(subprocess.run(['pdftotext', opts['audit'], '-'], capture_output=True, text=True, check=True).stdout)
        for k, q in SAYS.items():
            if q['paper'] == 'audit_2020' and k != 'letter': ok('in the PDF: ' + k, norm(q['words']) in x)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
