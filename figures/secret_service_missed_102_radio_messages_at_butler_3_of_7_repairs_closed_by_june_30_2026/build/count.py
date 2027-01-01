#!/usr/bin/env python3
"""Butler, July 13, 2024: takes every number out of the passages in sources/passages.tsv and makes the tables (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(name):
    with open(f'{ROOT}/{name}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
Q = {r['key']: r for r in rows('sources/passages.tsv')}
WORD = dict(zip('one two three four five six seven eight nine ten fourteen thirty-five forty-two'.split(), (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 35, 42)))
def num(key, pattern):
    m = re.search(pattern, Q[key]['words']); assert m, (key, pattern); x = m[1].lower(); return WORD[x] if x in WORD else int(x)
def clock(key, pattern):
    """minutes after noon"""
    m = re.search(pattern, Q[key]['words']); assert m, (key, pattern); return int(m[1]) % 12 * 60 + int(m[2])
def show(t): return f'{t // 60 or 12}:{t % 60:02d}'
MISSED, CALLS, TEXTS = num('missed', r'receive (\d+) radio'), num('received', r'only (\w+) phone calls'), num('received', r'and (\w+) text')
YARDS, GUN = num('apart', r'(\d+) yards'), num('long_gun', r'received (\w+) trans')
PICTURE, SEARCH, SHOTS = clock('picture', r'^(\d\d)(\d\d):'), clock('search_from', r'(\d+):(\d\d)'), clock('shots', r'(\d+):(\d\d)')
SENT, ROOF = clock('text_545', r'^(\d+):(\d\d)'), clock('roof_call', r'at (\d+):(\d\d)')
STAGE = 6 * 60 + 3      # the entry for 6:03 PM in the panel's list of minutes, page 47
UP, DOWN, CABLE, RUNNING = clock('drone', r'from (\d+):(\d\d)'), clock('drone', r'to (\d+):(\d\d)'), clock('cable', r'(\d+):(\d\d)'), clock('running', r'(\d+):(\d\d)')
LESSON, SECONDS = num('lesson', r'(\d+) minutes'), num('seconds', r'(\d+) seconds')
SIX, LEAST, MOST = num('six', r'^(\w+) ind'), num('suspensions', r'a (\w+)-day'), num('suspensions', r'to ([\w-]+)-day')
def repairs():
    m = re.search(r'recommendations ([\d, and]+) resolved and closed and recommendations ([\d, and]+) resolved and open', Q['repairs']['words'])
    s = {int(n): w for w, g in (('closed', m[1]), ('open', m[2])) for n in re.findall(r'\d', g)}; return [(n, s[n]) for n in sorted(s)]
CLOSED, OPEN = (sum(w == x for _, w in repairs()) for x in ('closed', 'open'))
def src(key): return f"{Q[key]['source']}, {Q[key]['pdf_page']}"
def numbers():
    return [('Radio messages about the search that the Secret Service did not receive', MISSED, src('missed')),
            ('Phone calls that it did receive', CALLS, src('received')), ('Text messages that it did receive', TEXTS, src('received')),
            ('Messages that the man on the roof had a long gun, not received', GUN, src('long_gun')),
            ('Yards between the two rooms', YARDS, src('apart')),
            ('Minutes from the picture to the first shot, about', SHOTS - PICTURE, f"{src('picture')}; {src('shots')}"),
            ('Minutes from the first radio message of the search to the first shot, about', SHOTS - SEARCH, src('search_from')),
            ('Minutes from the text to a Secret Service sniper to the speech', STAGE - SENT, src('text_545')),
            ('Minutes of the lesson on setting up the drone detector, by the one who gave it', LESSON, src('lesson')),
            ('Seconds from the radio call that the man was armed to the first shot, about', SECONDS, src('seconds')),
            ('People suspended without pay', SIX, src('six')), ('Shortest suspension, days', LEAST, src('suspensions')), ('Longest suspension, days', MOST, src('suspensions')),
            ('Repairs asked for by the inspectors', CLOSED + OPEN, src('repairs')), ('Closed on June 30, 2026', CLOSED, src('repairs')), ('Open on June 30, 2026', OPEN, src('repairs'))]
def minutes():
    return sorted([(UP, 'The man starts his drone. The detector is down', src('drone')), (DOWN, 'The drone flight ends', src('drone')), (CABLE, 'The company finds the broken cable (about)', src('cable')),
            (RUNNING, 'The detector runs', src('running')), (PICTURE, 'A local police sniper takes pictures of the man', src('picture')), (SEARCH, 'First radio message of the search', src('search_from')),
            (SENT, 'A Secret Service sniper is sent the pictures by text', src('text_545')), (STAGE, 'Trump takes the stage', src('stage')), (ROOF, "The police phone the Secret Service's room: a man on the roof", src('roof_call')),
            (SHOTS, 'The first shots (about)', src('shots'))])
def tables():
    T = {'1_the_numbers.tsv': [('what', 'number', 'source_and_pdf_page')] + numbers(),
         '2_the_afternoon.tsv': [('time_pm', 'what', 'source_and_pdf_page')] + [(show(t), w, s) for t, w, s in minutes()],
         '3_seven_repairs.tsv': [('recommendation', 'on_june_30_2026', 'words_of_the_report', 'source_and_pdf_page')] + [(n, w, Q[f'repair_{n}']['words'], src(f'repair_{n}')) for n, w in repairs()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {a} | {b} | {c} |' for a, b, c in numbers()] + [f'| {show(t)} | {a} | {b} |' for t, a, b in minutes()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: pin = dict(reversed(l.split()) for l in f if l.strip())
    def sha(n):
        with open(f'{ROOT}/{n}', 'rb') as f: return hashlib.sha256(f.read()).hexdigest()
    ok('every file is the one in MANIFEST.sha256', [n for n in pin if sha(n) != pin[n]], [])
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('every row of the two tables on the page', [r for r in page_rows() if r not in page], [])
    low = {v: k for k, v in WORD.items()}
    ok('the finding on the page', all(x in page[2] for x in (f'{MISSED} radio messages', f'{low[CALLS]} phone calls and {low[TEXTS]} text messages', f'{low[CLOSED]} of the {low[CLOSED + OPEN]} repairs', f'{low[OPEN]} were open')))
    ok('messages missed, calls, texts, gun messages, yards', (MISSED, CALLS, TEXTS, GUN, YARDS), (102, 5, 3, 3, 257))
    ok('minutes: picture, search, text to stage, lesson', (SHOTS - PICTURE, SHOTS - SEARCH, STAGE - SENT, LESSON), (57, 29, 18, 20))
    ok('drone flight and cable, minutes', (DOWN - UP, CABLE - DOWN), (9, 20)); ok('seconds from the armed call to the first shot', SECONDS, 22)
    ok('suspended, shortest, longest', (SIX, LEAST, MOST), (6, 10, 42)); ok('repairs closed and open', (CLOSED, OPEN), (3, 4))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
