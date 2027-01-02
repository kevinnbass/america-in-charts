#!/usr/bin/env python3
"""Which states had the "background circumstances" rule on June 4, 2025: makes tables/ from sources/ and counts.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one number has changed
  python3 build/count.py --check ames=FILE law=FILE   also looks up the quotations in a text of the ruling (pdftotext) or of the law that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
NOT_STATES = {'District of Columbia', 'Puerto Rico', 'Virgin Islands', 'District of the Canal Zone', 'Guam'}
RULE = {r['circuit']: r for r in tsv('circuits_with_the_rule_ames_note_1')}
PLACES = {p.strip(): r['circuit'] for r in tsv('circuits_28_usc_41') for p in r['composition'].split(',')}
STATES = {p: c for p, c in PLACES.items() if p not in NOT_STATES}
WITH = sorted(s for s, c in STATES.items() if c in RULE)
SAID = {r['key']: r for r in tsv('passages')}
START, END = date.fromisoformat(SAID['dc1981']['day']), date.fromisoformat(SAID['ames_room']['day'])
def years(): return END.year - START.year - ((END.month, END.day) < (START.month, START.day))
def tables():
    a = [['place', 'federal_appeals_court', 'rule_on_june_4_2025']] + [[p, PLACES[p], 'yes' if PLACES[p] in RULE else 'no'] for p in sorted(STATES | {'District of Columbia': 1})]
    b = [['federal_appeals_court', 'states', 'rule_on_june_4_2025', 'ruling_named_by_the_supreme_court', 'year']]
    for c in dict.fromkeys(PLACES.values()): r = RULE.get(c); b.append([c, str(sum(v == c for v in STATES.values())), 'yes' if r else 'no', r['ruling_named_by_the_supreme_court'] if r else '', r['year'] if r else ''])
    return {'1_states': a, '2_appeals_courts': b}
def text(t): return '\n'.join('\t'.join(r) for r in t) + '\n'
def plain(s): return re.sub(r'[\s-]+', '', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-', '\u00ad': None})))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == text(t), True)
    ok('states in the law', len(STATES), 50); ok('courts with the rule', len(RULE), 5); ok('courts without', len(set(PLACES.values())) - len(RULE), 7)
    ok('states with the rule', len(WITH), 20); ok('states without', len(STATES) - len(WITH), 30); ok('states by court', [sum(c == k for c in STATES.values()) for k in ('Sixth', 'Seventh', 'Eighth', 'Tenth', 'District of Columbia')], [4, 3, 7, 6, 0])
    ok('full years from the first ruling to the last', years(), 44); ok('Ohio, Pennsylvania', ['Ohio' in WITH, 'Pennsylvania' in WITH], [True, False])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(re.sub(r'<[^>]+>', '', f.read()))
        for q in SAID.values():
            if q['key'].split('_')[0] == k: ok(f'{q["key"]} is in the saved text', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
