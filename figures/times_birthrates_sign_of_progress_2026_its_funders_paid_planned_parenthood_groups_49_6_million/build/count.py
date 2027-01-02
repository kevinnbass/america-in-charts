#!/usr/bin/env python3
"""Counts the payments and the births from sources/ and writes tables/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit has changed
  python3 build/count.py --check --returns FOLDER   also reads the 20 tax returns (XML, saved by you) and compares every payment
Python 3, standard library only."""
import csv, glob, os, re, sys
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
FORD, HEW = 'Ford Foundation', 'William and Flora Hewlett Foundation'
ALL = tsv('payments_from_the_20_returns'); PAY = [r for r in ALL if r['receiver_printed_as'] == 'name']; PPFA = [r for r in ALL if r['receiver_printed_as'] == 'PPFA']
HEADWAY = tsv('headway_from_the_20_returns'); BIRTHS = {(r['what'], r['period']): float(r['value']) for r in tsv('births')}; CPI = {int(r['year']): float(r['index']) for r in tsv('price_index')}
YEARS = list(range(2016, 2026))
def total(rows, who=None, year=None, key=None): return sum(int(r['dollars']) for r in rows if (not who or r['foundation'] == who) and (not year or r['year'] == str(year)) and (not key or key in r['purpose_as_printed'].lower()))
B2007, B2026 = (int(BIRTHS['births', p]) for p in ('July 2006 to June 2007', 'July 2025 to June 2026'))
TWICE = [r for r in PAY if r['foundation'] == FORD and r['year'] == '2018' and 'matching' in r['purpose_as_printed'].lower()]
def tables():
    a = [['year', 'hewlett_dollars', 'hewlett_payments', 'ford_dollars', 'ford_payments', 'both_dollars', 'both_in_2024_dollars']]
    cnt = lambda w, y: sum(r['foundation'] == w and r['year'] == str(y) for r in PAY)
    for y in YEARS: a.append([y, total(PAY, HEW, y), cnt(HEW, y), total(PAY, FORD, y), cnt(FORD, y), total(PAY, None, y), round(total(PAY, None, y) * (CPI[2024] / CPI[y] if y in CPI else 1))])
    a.append(['2016 to 2025'] + [sum(r[i] for r in a[1:]) for i in range(1, 7)])
    b = [['foundation', 'year', 'receiver', 'city', 'dollars', 'purpose_as_printed', 'irs_file']] + [[r[k] for k in ('foundation', 'year', 'receiver', 'city', 'dollars', 'purpose_as_printed', 'irs_file')] for r in sorted(PAY, key=lambda r: (-int(r['dollars']), r['year'], r['foundation'], r['receiver'], r['irs_file']))]
    c = [['foundation', 'year', 'dollars_paid', 'purpose_as_printed']] + [[r['foundation'], r['year'], r['dollars'], r['purpose_as_printed']] for r in HEADWAY if r['list'] == 'paid']
    d = [['what', 'value'], ['births, July 2006 to June 2007', B2007], ['births, July 2025 to June 2026', B2026], ['fewer', B2007 - B2026], ['births per woman, 2007', BIRTHS['births per woman', '2007']], ['births per woman, 2024', BIRTHS['births per woman', '2024']], ['births per woman that replace the parents', BIRTHS['births per woman that replace the parents', '']]]
    return {'1_paid_to_planned_parenthood_groups_by_year': a, '2_the_123_payments': b, '3_paid_to_the_times_for_headway': c, '4_births': d}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def from_returns(folder):
    out = []
    for f in glob.glob(os.path.join(folder, '*.xml')):
        r = ET.parse(f).getroot(); m = re.search(r'\d{18}', os.path.basename(f))
        if not m or m.group() not in {x['irs_file'] for x in ALL}: continue
        n = 0
        for e in r.iter():
            if not e.tag.endswith('}GrantOrContributionPdDurYrGrp'): continue
            n += 1; v = {x.tag.split('}')[1]: (x.text or '').strip() for x in e.iter()}; name = ' '.join(v[k] for k in ('BusinessNameLine1Txt', 'BusinessNameLine2Txt', 'RecipientPersonNm') if v.get(k))
            if re.search(r'parenthood|^ppfa', name, re.I): out.append((m.group(), str(n), name, v['Amt']))
    return sorted(out)
def check(folder=None):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == text(t), True)
    ok('returns', len({r['irs_file'] for r in ALL}), 20); ok('payments', len(PAY), 123); ok('dollars, both', total(PAY), 49566910); ok('dollars, Hewlett', total(PAY, HEW), 34190200); ok('dollars, Ford', total(PAY, FORD), 15376710)
    ok('matching gifts of staff', (sum('match' in r['purpose_as_printed'].lower() for r in PAY), total(PAY, key='match')), (44, 191410))
    ok('gifts printed as PPFA, not in the sum', (len(PPFA), total(PPFA)), (53, 22802)); ok("Ford's matching gifts printed in 2017 and again in 2018", total(TWICE), 36030)
    ok('sum with PPFA and without the second printing', total(PAY) + total(PPFA) - total(TWICE), 49553682); ok('paid before 2020', sum(total(PAY, None, y) for y in range(2016, 2020)), 28550350)
    ok('for abortion work by the printed purpose', sum(int(r['dollars']) for r in PAY if 'abortion' in r['purpose_as_printed'].lower()), 3150000)
    ok('Headway, paid', tuple(sum(int(r['dollars']) for r in HEADWAY if r['list'] == 'paid' and r['foundation'] == w) for w in (FORD, HEW)), (2500000, 1000000)); ok('fewer births', B2007 - B2026, 722033)
    if folder: ok('every payment in the 20 returns', from_returns(folder) == sorted((r['irs_file'], r['line_in_the_list_of_grants_paid'], r['receiver'], r['dollars']) for r in ALL), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check(a[a.index('--returns') + 1] if '--returns' in a else None))
