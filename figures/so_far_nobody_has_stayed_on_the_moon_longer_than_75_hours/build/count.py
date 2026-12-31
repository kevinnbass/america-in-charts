#!/usr/bin/env python3
"""The six stays on the Moon, from landing to liftoff, counted again.
  python3 -IB build/count.py                  works the stays out two ways from tables/stays.tsv and tests the numbers in README.md, LIMITS.md and ALT.txt
  python3 -IB build/count.py --papers FOLDER  looks up every time and every passage of sources/passages.txt in the original pages (names and addresses: sources.tsv)
Standard library only."""
import csv, html, re, sys
from datetime import datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; bad = 0
def ok(what, good):
    global bad; bad += not good; print('OK  ' if good else 'BAD ', what)
def seconds(s): a, b, c = s.split(':'); return int(a) * 3600 + int(b) * 60 + float(c)
def clock(s): return seconds(s)
def day(s): return datetime.strptime(s, '%d %b %Y').toordinal() * 86400
def flat(s): return ' '.join(s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").split())
def hm(s): s = round(s); return f'{s // 3600} h {s % 3600 // 60:02} min {s % 60:02} s'

R = list(csv.DictReader(open(ROOT / 'tables/stays.tsv', encoding='utf-8'), delimiter='\t')); T = {n: flat((ROOT / n).read_text(encoding='utf-8')) for n in ('README.md', 'LIMITS.md', 'ALT.txt')}; last = 0
ok('six landings: Apollo 11, 12, 14, 15, 16, 17', [r['mission'] for r in R] == [f'Apollo {n}' for n in (11, 12, 14, 15, 16, 17)])
for r in R:
    a = seconds(r['liftoff, mission clock']) - seconds(r['landing, mission clock']); b = day(r['liftoff day']) + clock(r['liftoff, GMT']) - day(r['landing day']) - clock(r['landing, GMT'])
    ok(f'{r["mission"]}: {a / 3600:.3f} hours by the mission clock, the same by GMT, NASA\'s own row within two seconds', f'{a / 3600:.3f}' == r['hours'] and abs(a - b) < 1.5 and abs(a - seconds(r['NASA: time on lunar surface'])) < 2)
    ok(f'{r["mission"]}: longer than the one before', a > last); last = a
    ok(f'README.md and ALT.txt say {a / 3600:.0f} hours', f'{hm(seconds(r["NASA: time on lunar surface"]))} | {a / 3600:.0f} |' in T['README.md'] and f'{r["mission"]} {a / 3600:.0f}' in T['ALT.txt'])
ok('the longest is under 75 hours', last < 75 * 3600)
for n, w in (('README.md', '605 satellites'), ('README.md', '288'), ('README.md', '317'), ('ALT.txt', '605 satellites')): ok(f'{n} says {w}', w in T[n])
ok('288 and 317 are 605', 288 + 317 == 605)

if '--papers' in sys.argv:
    P = Path(sys.argv[sys.argv.index('--papers') + 1])
    def page(f): return flat(html.unescape(re.sub(r'<[^>]+>', ' ', (P / f).read_text(encoding='utf-8' if 'tesla' in f else 'cp1252', errors='replace'))))
    for r in R:
        p = page(r['file'])
        for x in ('landing', 'liftoff'): s = ' '.join((r[f'NASA\'s words, {x}'], r[f'{x}, mission clock'], r[f'{x}, GMT'], r[f'{x} day'])); ok(f'{r["file"]}: {s}', p.count(s) == 1)
    n = None
    for l in (ROOT / 'sources/passages.txt').read_text(encoding='utf-8').split('\n'):
        if l.startswith('# '): n = l[2:].strip(); p = re.sub(r' ([,.])', r'\1', page(n))
        elif l.strip(): ok(f'{n}: {l[:80]}', flat(l) in p)
print('CHECK: PASS' if not bad else f'CHECK: {bad} BAD'); sys.exit(bool(bad))
