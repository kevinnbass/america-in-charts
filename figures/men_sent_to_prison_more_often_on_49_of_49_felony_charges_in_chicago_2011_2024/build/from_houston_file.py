#!/usr/bin/env python3
"""Makes sources/houston_groups.tsv from the Harris County District Clerk's criminal files, 1990 to 2025 (Python 3 alone).
  python3 build/from_houston_file.py FILE.csv
FILE.csv: the clerk's text files "Historical_Criminal" put together, comma separated, with their own column names.
A person is a def_spn. Only the first day a person stands on file counts, felonies and misdemeanors alike."""
import collections, csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LEVEL = {'F C': 0, 'F 1': 1, 'F 2': 2, 'F 3': 3, 'F S': 4}
BARS = re.compile(r'TDC|HCJ|STATE JAIL|CONFINEMENT|LIFE|DEATH')
def outcome(r):
    """P: probation or a deferred verdict; J: jail, state jail or prison; X: dismissed or acquitted; ?: open or unclear"""
    d, s = r['disposition'], r['sentence']
    if d.startswith('DISM') or 'NO BILL' in d or 'ACQ' in d or 'DISCHARGED' in d: return 'X'
    if re.search('DEFERRED|DEF ADJ|DEFR|DADJ|PROBATION', d) or 'PROBATION' in s: return 'P'
    return 'J' if BARS.search(s) or d in ('COMMITTED TO TDC', 'STATE JAIL') else '?'
def decide(rows):
    o = {outcome(r) for r in rows}; first = next((k for k in 'PJX' if k in o), '?')
    return first, 'J' if 'J' in o or any('REVOKED' in r['disposition'] and BARS.search(r['sentence']) for r in rows) else first
def charge(r, w='curr'): return re.sub(r'[^A-Z0-9$%<>/.]+', ' ', r[w + '_off_lit'].upper()).strip()
def main(path):
    first, keep, need = {}, {}, ('def_spn', 'cas', 'fda', 'curr_off_lit', 'curr_l_d', 'com_off_lit', 'com_l_d', 'def_sex', 'def_dob', 'disposition', 'sentence')
    with open(path, newline='', encoding='utf-8') as f:
        R = csv.reader(f); h = next(R); I = [h.index(c) for c in need]; a, b = h.index('def_spn'), h.index('fda')
        for r in R:
            s = r[a].strip()
            if not s.strip('0'): continue
            d = r[b]; e = first.get(s)
            if e is None or d < e: first[s] = d; keep[s] = [[r[i].strip() for i in I]]
            elif d == e: keep[s].append([r[i].strip() for i in I])
    T = collections.defaultdict(lambda: [0, 0])
    def add(way, c, l, sex, o):
        if o in 'PJ': t = T[way, c, l, sex]; t[0] += 1; t[1] += o == 'J'
    for s, d in first.items():
        if not '20050101' <= d < '20250101': continue
        by = collections.defaultdict(list)
        for r in keep[s]: r = dict(zip(need, r)); by[r['cas']].append(r)
        lead = {w: min(((LEVEL[q[0][w + '_l_d']], c) for c, q in by.items() if q[0][w + '_l_d'] in LEVEL), default=None) for w in ('curr', 'com')}
        q = by[lead['curr'][1]] if lead['curr'] else next(iter(by.values())); r = q[0]; sex = r['def_sex']
        if sex not in ('M', 'F') or not sex: continue
        young = '19730101' <= r['def_dob'] < '20100101'; age = (int(d) - int(r['def_dob'])) // 10000 if r['def_dob'].isdigit() and len(r['def_dob']) == 8 else 0
        if lead['com'] and young and len(by) == 1: add('charge_as_first_filed', charge(by[lead['com'][1]][0], 'com'), by[lead['com'][1]][0]['com_l_d'], sex, decide(by[lead['com'][1]])[0])
        if not lead['curr']:
            if young and len(by) == 1: add('misdemeanors', charge(r), r['curr_l_d'], sex, decide(q)[0])
            continue
        c, l = charge(r), r['curr_l_d']
        if young: both = [decide(x)[0] for x in by.values()]; add('several_cases_that_day_too', c, l, sex, 'J' if 'J' in both else decide(q)[0])
        if len(by) > 1: continue
        o, later = decide(q); add('all_ages', c, l, sex, o)
        if 17 <= age <= 20: add('aged_17_to_20', c, l, sex, o)
        if not young: continue
        add('main', c, l, sex, o); add('later_revocations_too', c, l, sex, later)
        if d >= '2015': add('filed_2015_to_2024', c, l, sex, o)
        if not re.search('HCJ', ' '.join(x['sentence'] for x in q)): add('without_county_jail_terms', c, l, sex, o)
    with open(f'{ROOT}/sources/houston_groups.tsv', 'w', encoding='utf-8') as f:
        f.write('way\tcharge\tlevel\tsex\tpeople\tbehind_bars\n')
        for k, t in sorted(T.items()): f.write('\t'.join(map(str, (*k, *t))) + '\n')
if __name__ == '__main__': main(sys.argv[1])
