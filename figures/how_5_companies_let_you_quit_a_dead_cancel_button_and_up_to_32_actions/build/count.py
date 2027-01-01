#!/usr/bin/env python3
"""The ways out of five subscriptions: makes the tables from sources/passages.tsv (Python 3 alone).
  python3 build/count.py                          writes tables/*.tsv
  python3 build/count.py --check                  makes them again and compares tables, page and card numbers; exit 1 on any difference
  python3 build/count.py --check --papers FOLDER  also looks up every passage on its page in the papers you saved
                                                  under the names in sources.tsv (needs pdftotext)"""
import csv, hashlib, html, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen'.split())}
def read(name):
    with open(f'{ROOT}/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Q = {r['id']: r for r in read('sources/passages.tsv')}
def num(key, pattern):
    """one number out of one passage; the passage is the only place where it stands"""
    m = re.search(pattern, Q[key]['words']); assert m, (key, pattern)
    return WORDS[m[1].lower()] if m[1].lower() in WORDS else float(m[1]) if '.' in m[1] else int(m[1].replace(',', ''))
TAPS = len([Q['u_box'], Q['u_in']])                        # check the box, press "Start saving"
STEPS = [('Join at checkout: check the box, press "Start saving"', TAPS, 'u_box, u_in'), ('Quit, the normal way, at least', num('u_twelve', r'at least (\d+) different'), 'u_twelve'),
         ('Quit by the Help page in the last 48 hours, at least, then a wait', num('u_short', r'at least (\d+) actions'), 'u_short'), ('Quit in the last 48 hours through the app and then the Help page, as many as, then a wait', num('u_thirtytwo', r'as many as (\d+) actions'), 'u_thirtytwo')]
PAGES = num('e_three', r'just (\w+) pages')
MONTHLY, MONTH_TO_MONTH, SAVED = 29, 49, num('s_fee', r'months of \$(\d+)'); HALF = num('s_newfee', r'charged (\d+)%')
def fees():
    """old fee: $20 for each month so far; new fee: half of what is left; staying: all that is left"""
    return [(m, SAVED * m, MONTHLY * (12 - m), round(HALF / 100 * MONTHLY * (12 - m), 2)) for m in range(1, 12)]
def dollars(x): return f'{x:.2f}'.replace('.00', '')
WAYS = [('Equinox gyms', 'February 2021 to March 2023', f'{PAGES} pages online', '"Cancel Membership" in the app did not cancel. Front desk, mail or email, or a chat behind "Something Else"', "New York Attorney General's finding, settled May 2025 without admitting it", 'Online exit for New York members since July 28, 2024'),
        ('Shutterstock', 'April 2019 to June 2023', 'Free trial online', 'Turning off auto-renewal stopped only the second year. From about March 2020 a second link, "Cancel plan early", ended the trial', "New York Attorney General's finding, settled December 2026 without admitting it", 'One "Cancel plan" button since June 2023, no free trials after March 2024'),
        ('SiriusXM', 'as decided in November 2024', 'Online, without an agent', f'An agent, and as many as {num("x_seven", r"as many as (\w+) retention")} offers in a call', "Court's ruling: broke the federal law on simple canceling; no fraud; affirmed November 2025", 'Online exit for New Yorkers who joined online, since November 27, 2024'),
        ('Uber One', 'complaint of December 2025', f'{TAPS} taps at checkout', f'At least {STEPS[1][1]} actions, as many as {STEPS[3][1]} in the last 48 hours, then a wait', 'Allegation of the FTC, 21 states and the District of Columbia; Uber disputes it; open in December 2026', 'Uber in April 2025: now 20 seconds or less for most people'),
        ('Amazon Prime', 'earlier FTC lawsuit', 'not counted in these papers', f'{num("a_four", r"a (\w+)-page")} pages, {num("a_four", r"(\w+)-click")} clicks, {num("a_four", r"(\w+)-option")} options', 'Allegation of the FTC, settled September 2025; Amazon says it always followed the law', 'Must make canceling as simple as joining')]
def tables():
    T = {'1_the_way_out_by_company.tsv': [['company', 'when', 'way_in', 'way_out', 'who_says_so', 'later']] + [list(r) for r in WAYS],
         '2_uber_one_actions.tsv': [['path', 'actions', 'passages']] + [list(r) for r in STEPS],
         '3_shutterstock_quit_or_stay.tsv': [['month_of_the_year_contract', 'fee_to_quit_feb_2021_to_may_2024_dollars', 'rest_of_the_year_dollars', 'fee_to_quit_since_may_2024_dollars', 'old_fee_more_than_staying']] + [[m, a, b, dollars(c), 'yes' if a > b else 'no'] for m, a, b, c in fees()],
         '4_what_the_papers_say.tsv': [['passage', 'paper', 'page', 'place', 'what_it_is', 'words']] + [[k, r['source'], '' if r['page'] == '0' else r['page'], r['place'], r['status'], r['words']] for k, r in Q.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return [f'| {a} | {c} | {d} | {e} |' for a, _, c, d, e, _ in WAYS] + [f'| {a} | {b} |' for a, b, _ in STEPS] + [f'| {m} | ${a} | ${b} | ${dollars(c)} |' for m, a, b, c in fees()]
def flat(s): return re.sub(r'\s+', ' ', s).strip()
def paper(path, page):
    if path.endswith('.html'):
        with open(path, encoding='utf-8', errors='replace') as f: return flat(html.unescape(re.sub(r'<[^>]+>', ' ', f.read())))
    t = subprocess.run(['pdftotext', '-layout', '-f', page, '-l', page, path, '-'], capture_output=True, text=True, check=True).stdout
    return flat(re.sub(r'(?m)^\s*\d{1,2}(?=\s|$)', ' ', t))
def check(folder):
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: lines = f.read().splitlines()
    for r in page_rows(): ok('on the page: ' + r[:70], r in lines)
    ok('Uber actions 2, 12, 14, 32', [s[1] for s in STEPS] == [2, 12, 14, 32]); ok('Equinox: 3 pages to join', PAGES == 3)
    f = {m: (a, b, c) for m, a, b, c in fees()}
    ok('Shutterstock, month 8: $160 to quit, $116 to stay, $58 by the new rule', f[8] == (160, 116, 58)); ok('month 2: $40, then $145', (f[2][0], f[2][2]) == (40, 145)); ok('staying was cheaper from month 8 on', [m for m in f if f[m][0] > f[m][1]] == [8, 9, 10, 11]); ok('$49 less $29 is $20', MONTH_TO_MONTH - MONTHLY == SAVED)
    ok('at least 32 on one page of the complaint, as many as 32 on another', num('u_atleast', r'at least (\d+) actions') == num('u_thirtytwo', r'as many as (\d+) actions'))
    if folder:
        src = {r['key']: r for r in read('sources.tsv')}
        for k, r in src.items():
            with open(f'{folder}/{r["file"]}', 'rb') as h: ok('the same file: ' + k, hashlib.sha256(h.read()).hexdigest() == r['sha256'])
        for k, r in Q.items(): ok(f'{k} stands in {r["source"]}, page {r["page"]}', flat(r['words']) in paper(f'{folder}/{src[r["source"]]["file"]}', r['page']))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(sys.argv[sys.argv.index('--papers') + 1] if '--papers' in sys.argv else None))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
