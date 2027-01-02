#!/usr/bin/env python3
"""Restaurant aid of 2021: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py                      writes tables/*.tsv
  python3 build/count.py --check              counts again, compares with the tables and the numbers in words; exit 1 on any difference
  python3 build/count.py --official FILE.csv  compares sources/grants.tsv.gz with the official file, row by row"""
import csv, gzip, os, sys
from decimal import Decimal as D
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAST, KEYS = '2021-05-26', ('women', 'veteran', 'disadvantaged')
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
with gzip.open(f'{ROOT}/sources/grants.tsv.gz', 'rt', encoding='utf-8') as f: GRANTS = list(csv.DictReader(f, delimiter='\t'))
def none(r): return all(r[k] == 'N' for k in KEYS)
def total(rows): return len(rows), sum((D(r['amount']) for r in rows), D(0))
BEFORE = [r for r in GRANTS if r['approved'] <= LAST]
def tables():
    days = [['approved', 'grants', 'dollars', 'grants_no_box', 'dollars_no_box', 'grants_so_far', 'grants_no_box_so_far', 'dollars_so_far']]; a = b = 0; c = D(0); by = {}
    for r in GRANTS: by.setdefault(r['approved'], []).append(r)
    for d in sorted(by):
        n, s = total(by[d]); m, t = total([r for r in by[d] if none(r)]); a += n; b += m; c += s; days.append([d, n, f'{s:.2f}', m, f'{t:.2f}', a, b, f'{c:.2f}'])
    box = [['boxes_checked', 'grants', 'dollars']]; seen = {}
    for r in GRANTS: seen.setdefault(' + '.join(k for k in KEYS if r[k] == 'Y') or 'none', []).append(r)
    for k in sorted(seen, key=lambda k: -len(seen[k])): n, s = total(seen[k]); box.append([k, n, f'{s:.2f}'])
    for k in KEYS: n, s = total([r for r in GRANTS if r[k] == 'Y']); box.append([f'{k}, alone or with others', n, f'{s:.2f}'])
    f = lambda t: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
    return {'1_grants_by_day.tsv': f(days), '2_grants_by_box.tsv': f(box)}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('all grants', total(GRANTS), (100828, D('28613037362.99'))); ok('every box is Y or N', {r[k] for r in GRANTS for k in KEYS}, {'Y', 'N'})
    ok('grants May 7 to May 26, 2021', (total(BEFORE), min(r['approved'] for r in BEFORE), max(r['approved'] for r in BEFORE)), ((70657, D('17361053807.02')), '2021-05-07', LAST))
    one = [r for r in BEFORE if none(r)]; ok('of these, no box checked', [(r['approved'], D(r['amount'])) for r in one], [('2021-05-25', D('104590.20'))])
    ok('grants of exactly that amount in the whole file', sum(D(r['amount']) == D('104590.20') for r in GRANTS), 1)
    ok('the same amount in the court\'s opinion', any('$104,590.20' in q['words'] for q in tsv('passages.tsv')))
    ok('no box checked, May 27, 2021', total([r for r in GRANTS if r['approved'] == '2021-05-27' and none(r)])[0], 451)
    ok('no box checked, all', total([r for r in GRANTS if none(r)]), (28612, D('10702418397.38')))
    ok('women, alone or with others', total([r for r in GRANTS if r['women'] == 'Y']), (43978, D('10149293196.73')))
    ok('disadvantaged, alone or with others', total([r for r in GRANTS if r['disadvantaged'] == 'Y']), (34659, D('8997965301.77')))
    ok('veteran, alone or with others', total([r for r in GRANTS if r['veteran'] == 'Y']), (5741, D('1625092038.29')))
    ok('first grants without the women box', sum(r['women'] == 'N' for r in BEFORE), 27611)
    ok('approved by June 30, 2021', sum(r['approved'] <= '2021-06-30' for r in GRANTS), 100651); ok('about 177,000 without a grant', 278000 - 101000, 177000)
    v = {(q['chamber'], q['vote']): int(q['members']) for q in tsv('votes.tsv') if q['party'] == 'all'}; ok('votes', (v['Senate', 'yes'], v['Senate', 'no'], v['House', 'yes'], v['House', 'no']), (50, 49, 220, 211))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
def official(p):
    with open(p, encoding='latin-1', newline='') as f: R = [('-'.join([r['ApprovalDate'][6:], r['ApprovalDate'][:2], r['ApprovalDate'][3:5]]), r['GrantAmount'], r['WomenOwnedIndicator'], r['VeteranIndicator'], r['SocioeconmicIndicator']) for r in csv.DictReader(f)]
    same = R == [tuple(r.values()) for r in GRANTS]; print('SAME' if same else 'DIFFERENT', len(R), 'rows'); return not same
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    if '--official' in sys.argv: sys.exit(official(sys.argv[sys.argv.index('--official') + 1]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
