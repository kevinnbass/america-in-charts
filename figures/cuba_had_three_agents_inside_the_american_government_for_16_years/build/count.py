#!/usr/bin/env python3
"""Three agents of Cuba inside the American government: takes the dates out of sources/passages.tsv and works out the years (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: Q = {r['key']: r['word_for_word'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
def when(key, pat):
    """the date that the passage prints at the pattern: (first possible day, last possible day, as printed)"""
    s = re.search(pat, Q[key]).group(1); m = re.fullmatch(r'(?:([A-Z][a-z]{2})[a-z]*\.? )?(?:(\d{1,2}), )?(\d{4})', s); y = int(m[3]); mo = MON[m[1]] if m[1] else None
    if m[2]: d = date(y, mo, int(m[2])); return d, d, s
    if mo: return date(y, mo, 1), (date(y + mo // 12, mo % 12 + 1, 1) - date.resolution), s
    return date(y, 1, 1), date(y, 12, 31), s
# name: agent of Cuba from, to; in the government as an agent from, to
WHO = {'Victor Manuel Rocha': (when('rocha_agent', r'beginning in (\d{4})'), when('rocha_charged', r'In (\d{4})'), when('rocha_in_government', r'between (\d{4})'), when('rocha_in_government', r'and (\d{4})')),
       'Kendall Myers': (when('myers_recruited', r'In (\d{4})'), when('myers_arrested', r'on (June \d+, \d{4})'), when('myers_in_government_by', r'at least (\d{4})'), when('myers_retired', r'on (Oct\. \d+, \d{4})')),
       'Ana Montes': (when('montes_agent_from', r'in (December \d{4})'), when('montes_arrested', r'On (September \d+, \d{4})'), when('montes_agent_from', r'in (December \d{4})'), when('montes_arrested', r'On (September \d+, \d{4})'))}
def whole_years(a, b): return b.year - a.year - ((b.month, b.day) < (a.month, a.day))
def at_once():
    """the surest stretch: the last possible first day, the first possible last day"""
    a = max(w[2][1] for w in WHO.values()); b = min(w[3][0] for w in WHO.values()); return a, b, whole_years(a, b)
def at_least_one():
    a, b = min(w[2][1] for w in WHO.values()), max(w[3][0] for w in WHO.values()); return a.year, b.year
def tables():
    T = [['name', 'agent_of_cuba_from', 'to', 'in_the_government_as_an_agent_from', 'to']] + [[n] + [x[2] for x in w] for n, w in WHO.items()]
    a, b, y = at_once(); c, d = at_least_one()
    U = [['what', 'from', 'to', 'whole_years'], ['all three inside at the same time', a, b, y], ['at least one of the three inside', f'end of {c} at the latest', d, '']]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in {'1_three_agents.tsv': T, '2_all_three_at_once.tsv': U}.items()}
def page_rows(): return [f'| {n} | {w[0][2]} to {w[1][2]} | {w[2][2]} to {w[3][2]} |' for n, w in WHO.items()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in page_rows(): ok('row on the page: ' + r, r in page)
    ok('all three at once', at_once(), (date(1984, 12, 31), date(2001, 9, 21), 16))
    ok('at least one of them inside', at_least_one(), (1981, 2007))
    ok('the two papers on Ana Montes give the same days', 'September 1985' in Q['montes_dates_again'] and 'September 1985' in Q['montes_dia_job'] and 'Sept. 21, 2001' in Q['montes_dates_again'])
    ok('the medal', re.search(r'\d{4}', Q['montes_medal'])[0], '1989')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    print(at_once(), at_least_one())
