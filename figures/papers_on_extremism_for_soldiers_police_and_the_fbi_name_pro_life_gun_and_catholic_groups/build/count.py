"""count.py [--check] [--papers FOLDER] : counts the tables again. --check compares README.md and LIMITS.md; --papers looks the quotations up in the saved copies."""
import csv, html, re, sys
from collections import Counter
from pathlib import Path
P = Path(__file__).resolve().parent.parent
rows = lambda n: list(csv.DictReader(open(P/'tables'/n, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
A, B = rows('the_documents.tsv'), rows('homeland_security_bulletins.tsv')
bad = 0


def ok(what, got, want=True):
    global bad
    bad += got != want
    print('ok   ' if got == want else 'WRONG', what, got if got == want else f'{got}, wanted {want}')


c = Counter(r['names'] for r in A)
ok('documents', len(A), 32)
ok('names', dict(c), {'only the right': 7, 'only the left': 8, 'both': 12, 'no side': 2, 'unclear': 3})
ok('right, left', (c['only the right']+c['both'], c['only the left']+c['both']), (19, 20))
ok('countries', dict(Counter(r['country'] for r in A)), {'US': 26, 'Britain': 5, 'Canada': 1})
ok('bulletins', dict(Counter(r['grievances named'] for r in B)), {'only the right': 4, 'only the left': 2, 'both': 3, 'none': 12})
if '--check' in sys.argv:
    R, L = (P/'README.md').read_text(encoding='utf-8'), (P/'LIMITS.md').read_text(encoding='utf-8')
    for k in ('only the right', 'only the left', 'both', 'no side', 'unclear'):
        ok('README has '+k, f'| {k} | {c[k]} |' in R)
    ok('README has all', f'| **all** | **{len(A)}** |' in R)
    s = f"{c['only the right']+c['both']}", f"{c['only the left']+c['both']}"
    ok('README on both sides', f'Of the {len(A)} documents below, {s[0]} clearly name something on the right and {s[1]} something on the left' in R)
    ok('LIMITS on both sides', f'Of {len(A)} documents {s[0]} name something on the right and {s[1]} something on the left' in L)
    ok('rows in README', sum(f"| {r['no']} | {r['names']} | {r['country']}, {r['year']} |" in R and r['its words'].replace('|', '/') in R for r in A), len(A))
    ok('ALT is about the card', '9,100' in (P/'ALT.txt').read_text(encoding='utf-8'))
if '--papers' in sys.argv:
    D = Path(sys.argv[sys.argv.index('--papers')+1])
    flat = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

    def text(f):
        s = (D/f).read_text(encoding='utf-8', errors='replace')
        if f.endswith('.html'):
            s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', s)))
        return flat(s)
    for r in A:
        if r['saved file']:
            t = text(r['saved file'])
            for q in re.findall(r'"([^"]+)"', r['its words']):
                ok(f"no. {r['no']}: {q[:60]}", flat(q) in t)
        else:
            print('     no text to search, read by eye or on its own page: no.', r['no'])
    for r in B:
        if r['its words']:
            ok('bulletin '+r['bulletin'], flat(r['its words']) in text('ntas/'+r['saved file']))
    for f, qs in {'matlock_20240919.txt': ('Approximately 9,100 Soldiers', 'since 2017', 'not reviewed or approved at any level', 'open-source research', 'attempted to further a personal viewpoint', 'are not terrorist groups and should not be described as such', '47 Soldiers'),
                  'hasc_release.html': ('state-issued pro-life license plates, as indicators of terrorism',),
                  'berry_20210324.txt': ('given as generalizations only and may not apply to every group', 'Nowadays, instead of dressing in sheets or publicly espousing hate messages'),
                  'fbi_richmond_memo.txt': ('separate and distinct', 'compose a small minority of overall Roman Catholic adherents', 'frequent adherence to anti-Semitic, anti-immigrant, anti-LGBTQ, and white supremacist ideology', 'Molotov cocktails', 'Southern Poverty Law Center-Defined RTC Hate Groups in the United States', 'does not investigate'),
                  'senate_judiciary_20250602.txt': ('available to law enforcement. However, this product cites more subjective information from SPLC', 'without examining SPLC\'s threshold for determining a hate group'),
                  'hjc_20231204.txt': ('motivated violent extremism does not meet the exacting standards',),
                  'angelus_20240419.html': ('there was no evidence of malicious intent or an improper purpose', 'failed to adhere to analytic tradecraft standards'),
                  'catholicreview_20260828.html': ('a grave failure',),
                  'dhs_napolitano.html': ('monitor ideology or political beliefs',)}.items():
        t = text(f)
        for q in qs:
            ok(f'{f}: {q[:60]}', flat(q) in t)
    print('     "more than 1000 individuals in the FBI" is a picture in senate_judiciary_20250602.pdf, page 1, read by eye')
print('FAILED' if bad else 'ALL RIGHT', bad)
sys.exit(bool(bad))
