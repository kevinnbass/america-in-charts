#!/usr/bin/env python3
"""New York's gang database: the bill, the list, the murders cleared.
  python3 build/count.py --check                  tests the tables and the numbers in README.md and LIMITS.md against each other; exit 1 on any fault
  python3 build/count.py --papers FOLDER --check  finds quotations and numbers in the saved sources, too (needs pdftotext)"""
import csv, html, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
def ok(what, good):
    global bad; bad += not good; print('ok  ' if good else 'BAD ', what)
def load(n): return list(csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
def flat(t): return re.sub(r'\s+', ' ', t.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"'))
R, L = (flat(open(f'{ROOT}/{n}', encoding='utf-8').read()) for n in ('README.md', 'LIMITS.md'))

def tables():
    one = {r['place']: r for r in load('1_murders_cleared_2025.tsv')}
    for p, r in one.items():
        m, c = int(r['murders']), int(r['clearances'])
        ok(f'{p}: {c} of {m} is {r["cleared_per_100"]}', round(100*c/m, 1) == float(r['cleared_per_100']))
        ok(f'{p}: row in README', bool(re.search(re.escape(p)+r'[^|]*\| '+f'{m:,} \\| {c:,} \\| '+re.escape(r['cleared_per_100']), R)))
    card = {r['name']: r for r in json.load(open(f'{ROOT}/build/card_C.json', encoding='utf-8'))['bars']['rows']}
    ok('card C has the five places and their numbers', {k: (v['value'], v['label']) for k, v in card.items()} == {p: (float(r['cleared_per_100']), str(round(float(r['cleared_per_100'])))) for p, r in one.items() if r['on_the_card'] == 'yes'})
    b = json.load(open(f'{ROOT}/build/card_B.json', encoding='utf-8'))['bars']['rows']
    ok('card B: 77.2% lower odds is 22.8 where the others are 100', [x['value'] for x in b] == [100, 22.8] and round(100-77.2, 1) == 22.8 and '77.2% lower' in R)
    q = load('2_new_york_police_own_report_2025.tsv')
    ok('police report: quarters add up', all(int(r['cleared_same_quarter'])+int(r['cleared_older_cases']) == int(r['all_clearances']) for r in q))
    M, S, A = (sum(int(r[k]) for r in q) for k in ('murder_complaints', 'cleared_same_quarter', 'all_clearances'))
    ok(f'police report 2025: {A} of {M}, same quarter {S}', (M, S, A) == (287, 147, 255) and f'{A} clearances for {M} murders' in R and f'{100*A/M:.1f} for every 100' in R and f'{100*S/M:.1f} for every 100' in R)
    n = [int(r['active_entries']) for r in load('3_names_on_the_list.tsv')]
    ok('list: 16,141, 13,989, 8,563 in README', n == [16141, 13989, 8563] and all(f'{x:,}' in R for x in n))
    ok('3,478 taken off and 368 renewed make 3,846', 3478+368 == 3846)
    w = load('5_who_signed_on.tsv'); k = [r['name'] for r in w if r['office'] == 'Council member']
    ok('27 different Council members and the Public Advocate; more than half of 51', len(set(k)) == 27 == len(k) and len(w) == 28 and 27*2 > 51)
    c = {int(r['year']): [int(r[x]) for x in list(r)[1:]] for r in load('6_los_angeles_and_the_rest_of_california.tsv')}
    for y0, y1, la, rest in ((2017, 2019, 75.5, 61.6), (2021, 2024, 71.3, 56.8), (2024, 2024, 65.4, 64.0)):
        s = [sum(c[y][i] for y in range(y0, y1+1)) for i in range(4)]
        got = round(100*s[3]/s[2], 1), round(100*(s[1]-s[3])/(s[0]-s[2]), 1)
        ok(f'{y0} to {y1}: Los Angeles {got[0]}, rest of California {got[1]}', got == (la, rest) and f'{la}' in R and f'{rest}' in R)
    ok('179 of 494 is 36.2%', round(100*179/494, 1) == 36.2); ok('11,221 and 4,729 of 16,141 are 98.8%', round(100*(11221+4729)/16141, 1) == 98.8)
    for r in load('4_the_bill_by_paragraphs.tsv'):
        if r['paragraph'] in 'bc': ok(f'paragraph {r["paragraph"]} stands in README word for word', r['what it orders'] in R)

def papers(P):
    def text(f):
        p = f'{P}/{f}'
        if f.endswith('.pdf'): t = subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True, check=True).stdout; t = re.sub(r'(?m)^\s*\d{1,2}(?=\s)', ' ', t) if f.startswith('council') else t
        else: t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', open(p, encoding='utf-8', errors='replace').read())))
        return flat(t)
    for f, qs in {
      'int_460_2026.html': [load('4_the_bill_by_paragraphs.tsv')[i]['what it orders'].strip('"') for i in (1, 2)] + ['Status: Committee', 'Council Member Sponsors: 28', 'Public Advocate Jumaane Williams'] + [r['name'].split()[-1] for r in load('5_who_signed_on.tsv')],
      'council_legislation.html': ['the entire 51-member body'],
      'council_2025_05_29_chapter.html': ['Every single person indicted was listed in the database.', "don't eliminate it.", 'Doing so will make our city and its people less safe.', 'the indictment of 27 TDA members'],
      'council_2025_02_24.pdf': ['This intelligence assists the investigators working to solve the crime', "we just haven't done that analysis either way", "I don't think we've done any study of that sort, no"],
      'mayor_2026_04_02.html': ['our approach to public safety is working', "Usually every year it's about 60 percent, but we feel also that it is higher, probably about 70 percent of our shootings citywide have a gang or crew nexus", 'we saw 54 murders across the five boroughs, a drop from the previous record low of 60', 'help our deployments to prevent things like retaliatory shootings'],
      'vital_city_2025_09_12.html': ['If City Council legislation to abolish the NYPD gang database were to pass, would you support and sign that?', "I have supported that proposal, it's one that I've supported because of, the vast dragnet"],
      'inspector_2023.pdf': ['the CGD is of limited use to them in their work', '179 (36.2%)', 'makes 17 recommendations', 'Evidence of harm from the CGD was not found', 'NYPD maintains gang-affiliation data in various ways other than within the CGD', 'purposive sample of 26 DD5s', '17. Annually'],
      'inspector_2025.pdf': ['8,563 active entries', '13,989 active entries', 'deactivating 3,478 entries and renewing 368 entries', '3,846'],
      'boston_2021.html': ['the odds of clearing gang/drug nonfatal shootings are 77.2% less likely', '231 nonfatal shootings'],
      'chicago_2021.html': ['Very few cooperated with police investigations of these shootings, although at least half of them could have provided useful information', 'the desire to retaliate against the shooter personally', 'mistrust of the police'],
      'takedowns_2021.pdf': ['fell by approximately one third in the first year after a gang takedown', '73 out of 340 public housing developments'],
      'calgang_2020.pdf': ['On July 10, 2020, LAPD announced they would permanently withdraw from using CalGang'],
      'trace_2026_07_14.html': ['New York City, Chicago, Houston, and Baltimore had clearance rates between 65 and 79 percent last year'],
      'map_united_states.csv': ['2025,"13,471","4,203",68.8']}.items():
        t = text(f)
        for q in qs: ok(f'{f}: {q[:70]}', flat(q) in t)
    t = text('inspector_2023.pdf'); r = t[t.rindex('1. Within 180 days, NYPD should publish a statement'):]; r = r[:r.index('Appendix A-Redacted')]
    ok('the 17 recommendations hold no word of ending the database', not re.search(r'(?i)abolish|eliminat|dismantl|discontinu|shut down|destroy|\bterminat', r) and len(re.findall(r'(?<!\d)(?:1?\d)\. (?=[A-Z][a-z]+|NYPD)', r)) >= 17)
    for r in load('1_murders_cleared_2025.tsv'):
        if r['place'] != 'United States':
            got = open(f'{P}/map_2025_{r["place"].lower().replace(" ", "_")}.csv').read().split()[1]
            ok(f'{r["place"]}: the Project\'s own export says {got}', got == f'{r["clearances"]},{r["murders"]}')

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a: sys.exit(__doc__)
    tables()
    if '--papers' in a: papers(a[a.index('--papers')+1])
    print('faults:', bad); sys.exit(1 if bad else 0)
