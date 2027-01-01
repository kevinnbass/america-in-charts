#!/usr/bin/env python3
"""The 42 improper admissions at UC Berkeley: makes the tables from the auditor's own sentences in sources/passages.tsv (Python 3 alone).
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference
  python3 build/count.py --pdf REPORT.pdf  compares every passage word for word with the official report and its checksum (needs pdftotext)"""
import csv, hashlib, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = {w: i for i, w in enumerate('zero one two three four five six seven eight nine'.split())}
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['id']: r for r in read('sources/passages.tsv')}
RULES = {'donors': ('donors', r'admitted (\d+) of the 42'), 'both_lowest': ('both_lowest', r'In fact, (\w+) of these applicants'), 'staff': ('staff', r'another (\d+) of the 42'), 'waitlist': ('waitlist', r'another (\d+) of the 42'),
         'all_berkeley': ('all', r'admitting (\d+) additional applicants'), 'lowest_of_42': ('lowest_42', r'Moreover, (\d+) applicants'), 'all_64': ('sixty_four', r'identified (\d+) applicants'), 'athletes': ('athletes', r'admit (\d+) of these applicants'),
         'sport_berkeley': ('sport', r'UC Berkeley: (\d+)'), 'sport_ucla': ('sport', r'UCLA: (\d+)'), 'sport_san_diego': ('sport', r'UC San Diego: (\d+)'), 'sport_santa_barbara': ('sport', r'UC Santa Barbara: (\d+)'), 'top_percent': ('figure_5', r'top (\d+) percent')}
def number(k):
    p, rule = RULES[k]; m = re.findall(rule, P[p]['words']); assert len(m) == 1, (k, m); return WORDS[m[0]] if m[0] in WORDS else int(m[0])
def tables():
    n = number; page = lambda k: P[RULES[k][0]]['page']
    T = {'1_the_42_improper_admissions_outside_sports.tsv': [['why_admitted_by_the_auditors_finding', 'applicants', 'page'], ['ties to donors or potential donors, referred by the fundraising office', n('donors'), page('donors')], ['ties to staff or to acquaintances of staff', n('staff'), page('staff')], ['from the waitlist, ties to donors, staff or influential people', n('waitlist'), page('waitlist')], ['all', n('all_berkeley'), page('all_berkeley')]],
         '2_lowest_ratings.tsv': [['group', 'applicants', 'with_the_lowest_rating', 'page'], ['referred by the fundraising office, lowest from both readers', n('donors'), n('both_lowest'), page('both_lowest')], ['all outside sports, "lowest possible application ratings"', n('all_berkeley'), n('lowest_of_42'), page('lowest_of_42')]],
         '3_all_64_by_campus.tsv': [['campus', 'as_athletes_2013_14_to_2018_19', 'outside_sports_2016_17_to_2018_19', 'all'], ['Berkeley', n('sport_berkeley'), n('all_berkeley'), n('sport_berkeley') + n('all_berkeley')]] + [[c, n(k), o, n(k)] for c, k, o in (('Los Angeles', 'sport_ucla', 'none reported'), ('San Diego', 'sport_san_diego', 'none reported'), ('Santa Barbara', 'sport_santa_barbara', 'not part of the audit'))] + [['all four', n('athletes'), n('all_berkeley'), n('all_64')]],
         '4_three_applications_figure_5.tsv': [['applicant', 'who', 'reader_1', 'reader_2', 'decision'], [1, 'child of a Berkeley staff member', 'Do Not Recommend', 'Do Not Recommend', 'admitted'], [2, 'child of a donor', 'Do Not Recommend', 'Do Not Recommend', 'admitted'], [3, f'low income, disadvantaged high school, top {n("top_percent")} percent of the class', 'Recommend', 'Recommend', 'denied']],
         '5_what_happened_after.tsv': [['recommendation', 'what_the_auditor_asked', 'newest_status', 'newest_answer_of_the_university']] + [[r['recommendation'], r['asked'], r['status'], r['month']] for r in read('sources/follow_up.tsv')]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return ['| ' + ' | '.join(l.split('\t')) + ' |' for x in tables().values() for l in x.splitlines()[1:]]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every row of every table stands on the page', [r for r in page_rows() if r not in page], [])
    ok('the page has no other row', [l for l in page if l.startswith('| ') and not l.startswith('| **') and l not in page_rows()], [])
    ok('donors, staff and waitlist make 42', number('donors') + number('staff') + number('waitlist'), number('all_berkeley'))
    ok('the four campuses make 22 athletes', sum(number('sport_' + c) for c in ('berkeley', 'ucla', 'san_diego', 'santa_barbara')), number('athletes'))
    ok('athletes and the rest make 64', number('athletes') + number('all_berkeley'), number('all_64'))
    ok('numbers of the cards', [number(k) for k in ('donors', 'both_lowest', 'all_berkeley')], [17, 5, 42])
    ok('lowest ratings among the 42', number('lowest_of_42'), 13)
    ok('figure 5: what it says of each applicant', [P['figure_5']['words'].count(w) for w in ('“Do Not Recommend.”', 'UC Berkeley admitted this applicant', 'denied admission', 'both “recommended” this applicant')], [2, 2, 1, 1])
    marked = ' '.join(r['words'] for r in read('sources/yellow_marks.tsv')); ok('the yellow words stand in the passages', all(w in P['pull']['words'] + P['both_lowest']['words'] for w in marked.split()))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def pdf(path):
    with open(path, 'rb') as f: same = hashlib.sha256(f.read()).hexdigest() == read('sources.tsv')[0]['sha256_of_the_official_file']
    print('OK ' if same else 'BAD', 'checksum of the report'); bad = not same
    pages = subprocess.run(['pdftotext', path, '-'], capture_output=True, text=True, check=True).stdout.split('\f'); flat = lambda t: re.sub(r'[\s\u00ad]+', ' ', t.replace('\u2011', '-')).strip()
    for k, r in P.items():
        if r['page'].startswith('web'): continue
        hit = flat(r['words']) in flat(pages[int(r['page']) + 5]); print('OK ' if hit else 'BAD', 'page', r['page'], k); bad |= not hit
    return bad
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--pdf' in sys.argv: sys.exit(pdf(sys.argv[sys.argv.index('--pdf') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
