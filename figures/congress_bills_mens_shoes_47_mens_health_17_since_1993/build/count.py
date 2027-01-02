#!/usr/bin/env python3
"""Men's shoes and men's health in the titles of bills in Congress, 1993 to 2026.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/bills_with_the_words_in_the_title.tsv', encoding='utf-8') as f: ROWS = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def has(p): return re.compile(p, re.I).search
SHOE = has(r'footwear|\bshoes?\b|\bboots?\b')
RULES = {"men's shoes": lambda t: SHOE(t) and has(r'\bmen\b')(t) and not has(r'other than men|\bwom[ae]n')(t),
         "men's health": has(r"\bmen's health|men and families health"),
         "women's shoes": lambda t: SHOE(t) and has(r'\bwom[ae]n')(t) and not has(r'other than men or women|non-women')(t),
         "women's health": has(r"\bwom[ae]n'?s'? health"),
         'prostate': has('prostate'), 'breast cancer': has('breast cancer')}
BILLS = {k: [r for r in ROWS if r['type'] in ('hr', 's') and f(r['title'])] for k, f in RULES.items()}
RESOLUTIONS = {k: [r for r in ROWS if r['type'] not in ('hr', 's') and RULES[k](r['title'])] for k in RULES}
def law(r): return r['last_action'].startswith('Became Public Law')
def party(r): m = re.search(r'\[([A-Z])-', r['sponsor']); return m.group(1) if m else ''
def plain(n): 
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', ' ', f.read()).replace('’', "'"))
def bill_list(k): return [['congress', 'bill', 'introduced', 'sponsor', 'title', 'last_action']] + [[r['congress'], ('S. ' if r['type'] == 's' else 'H.R. ') + r['number'], r['introduced'], r['sponsor'], r['title'], r['last_action'] or 'referred to committee (the last step in the list of actions)'] for r in BILLS[k]]
YEARS = range(1993, 2027)
def tables():
    y = {k: Counter(int(r['introduced'][:4]) for r in BILLS[k]) for k in RULES}
    T = {'1_bills_by_title.tsv': [['words_in_the_title', 'house_and_senate_bills', 'first_introduced', 'last_introduced', 'sponsor_democrat', 'sponsor_republican', 'sponsor_other']] + [[k, len(b), b[0]['introduced'], b[-1]['introduced'], *[sum(party(r) == p for r in b) for p in 'DR'], sum(party(r) not in ('D', 'R') for r in b)] for k, b in BILLS.items()],
         '2_bills_by_year.tsv': [['year', *RULES]] + [[v, *[y[k][v] for k in RULES]] for v in YEARS],
         '3_the_47_shoe_bills.tsv': bill_list("men's shoes"), '4_the_17_health_bills.tsv': bill_list("men's health"),
         '5_resolutions_on_mens_health.tsv': [['congress', 'type', 'number', 'introduced', 'title']] + [[r[c] for c in ('congress', 'type', 'number', 'introduced', 'title')] for r in RESOLUTIONS["men's health"]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every row stands once', len({(r['congress'], r['type'], r['number']) for r in ROWS}), len(ROWS))
    ok('bills by title', {k: len(b) for k, b in BILLS.items()}, {"men's shoes": 47, "men's health": 17, "women's shoes": 67, "women's health": 111, 'prostate': 56, 'breast cancer': 148})
    s, h = BILLS["men's shoes"], BILLS["men's health"]
    ok('all 47 are about a duty', sum(bool(has('dut(y|ies)')(r['title'])) for r in s), 47); ok('first and last shoe bill', [s[0]['introduced'], s[-1]['introduced']], ['2005-07-27', '2012-05-09'])
    ok('first and last health bill', [h[0]['introduced'], h[-1]['introduced']], ['2000-06-14', '2026-07-23'])
    ok('sponsors, D and R, shoes and health', [[sum(party(r) == p for r in b) for p in 'DR'] for b in (s, h)], [[34, 13], [6, 11]])
    ok('of both, law under their own number', [sum(map(law, b)) for b in (s, h)], [0, 0])
    texts = sorted(os.listdir(f'{ROOT}/sources/health_bills')); full = [plain('health_bills/' + n) for n in texts]
    ok('the 17 texts are the 17 bills', {re.match(r'BILLS-(\d{3})(hr|s)(\d+)i[hs]\.htm', n).groups() for n in texts} == {(r['congress'], r['type'], r['number']) for r in h})
    ok('texts that set up an Office of Men\'s Health in the department', sum(bool(has(r"shall establish within the Department of Health and Human Services an (office to be known as the )?Office of Men's Health")(t)) for t in full), 17)
    ok('the quotation of 2000', "There is a silent health crisis affecting the health and well-being of America's men." in plain('health_bills/BILLS-106hr4653ih.htm'))
    ok('2012: spikes, no golf shoes', 'sports footwear for men (other than ski-boots, cross-country ski footwear, snowboard boots and golf shoes), with spikes' in plain('BILLS-112s2402is.htm'))
    ok('1994: the week', "June 12 through 19, 1994, is designated as National Men's Health Week" in plain('BILLS-103sjres179enr.htm'))
    p = open(f'{ROOT}/sources/passages_mens_footwear_laws_of_2006_and_2010.txt', encoding='utf-8').read(); a, b = p.split('=== Public Law 111-227')
    ok("2006: men's lines at Free, and all men's lines", [len(re.findall(r"Men's footwear\s+Free", a)), len(re.findall(r"^``\s+9902\S+\s+Men's footwear", a, re.M))], [2, 4]); ok("2010: entries for men's footwear", len(re.findall(r"\(\d+\) Certain men's footwear", b)), 5)
    q = RESOLUTIONS["men's health"]; ok('resolutions: all, for a week, for a month', [len(q), sum('Week' in r['title'] for r in q), sum('Month' in r['title'] for r in q)], [28, 25, 2])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
