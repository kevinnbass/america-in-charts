#!/usr/bin/env python3
"""Reads the official passages in sources/passages.tsv and makes the tables out of them (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   reads again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['id']: r for r in rows('sources/passages.tsv')}
def words(i): return P[i]['passage']
def nums(i, pattern):
    m = re.search(pattern, words(i)); assert m, (i, pattern); return [int(x.replace(',', '')) for x in m.groups()]
def rule():
    """inpatient days that are needed in a row; days that nights under observation add"""
    need, = nums('three_days', r'at least (\d+) days in a row'); assert "doesn't count" in words('observation_zero') and "even if you're there overnight" in words('observation_zero'); return need, 0
def cost():
    """first day, last day, dollars a day in 2026, in 2027; None: all costs"""
    a, b, p = nums('days_1_20', r'Days (\d+)\D(\d+): You pay \$(\d+) each day'); c, d, old, new = nums('days_21_100', r'Days (\d+)\D(\d+): You pay \$(\d+) each day \(\$(\d+) in 2027\)'); e, = nums('day_101', r'Days (\d+) and beyond: You pay all costs')
    return [(a, b, p, p), (c, d, old, new), (e, None, None, None)]
def deductible(): return nums('days_1_20', r'after you pay the \$([\d,]+)') + nums('deductible_2027', r'\$([\d,]+) in 2027')
def most(): c = cost()[1]; return (c[1] - c[0] + 1) * c[3]
def nights(): return [(t, *nums(f'nights_2012_{k}', r'.*?([\d,]+) (\d+)%$')) for k, t in (('0', '0 nights'), ('1', '1 night'), ('2', '2 nights'), ('3', '3 nights or more'), ('all', 'all observation stays'))]
def paid(): a, b = nums('paid_2012', r'or ([\d,]+), of the ([\d,]+) hospital'); c, = nums('paid_2012', r'For ([\d,]+) of these'); d, = nums('liable_2012', r'remaining ([\d,]+) hospital'); return b, a, c, d
def notice(): return nums('notice_24_36', r'more than (\d+) hours.*later than (\d+) hours')
def tables():
    need, zero = rule(); s = lambda v: 'all costs' if v is None else v; b, a, c, d = paid()
    T = {'1_what_counts.tsv': [['time_in_the_hospital', 'inpatient_days_counted', 'inpatient_days_needed'], ['5 nights under observation', zero, need], ['1 day under observation, then 2 inpatient days (the example of Medicare)', 2, need], ['3 inpatient days, day of leaving not counted', 3, need]],
         '2_what_you_pay_a_day_2026_2027.tsv': [['first_day', 'last_day', 'dollars_a_day_2026', 'dollars_a_day_2027']] + [[x, y or '', s(m), s(n)] for x, y, m, n in cost()] + [['deductible_once_per_benefit_period', ''] + deductible()],
         '3_observation_stays_by_nights_2012.tsv': [['length', 'stays', 'percent']] + [list(r) for r in nights()],
         '4_who_paid_the_nursing_home_2012.tsv': [['what', 'hospital_stays'], ['3 nights or more in the hospital with fewer than 3 inpatient nights', b], ['of these, skilled nursing home care within 30 days', a], ['Medicare paid, improperly by the rule', c], ['the patient was liable for all of it', d]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    o = [f'| Days {x} to {y} | ${m} | ${n} |' if y else f'| Day {x} and after | all costs | all costs |' for x, y, m, n in cost()] + ['| Deductible, once per benefit period | ' + ' | '.join(f'${v:,}' for v in deductible()) + ' |']
    return o + [f'| {t} | {n:,} | {p}% |' for t, n, p in nights()] + [f'| {v:,} |' for v in paid()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the tables on the page', [r for r in page_rows() if r not in page], [])
    ok('quotations on the page', [i for i in ('observation_zero', 'each_day', 'same_bed', 'day_101', 'form_warning') if words(i) not in page], [])
    ok('inpatient days needed, and what observation adds', rule(), (3, 0))
    ok('dollars a day', cost(), [(1, 20, 0, 0), (21, 100, 217, 222), (101, None, None, None)])
    ok('a second release says the same', nums('release_222', r'days (\d+) through (\d+) .*\$(\d+) in 2027 \(\$(\d+) in 2026'), [21, 100, 222, 217])
    ok('deductible, 2026 and 2027', deductible(), [1736, 1776])
    ok('80 days at $222', most(), 17760); ok('which the page names', f'${most():,}' in page)
    ok('the law: consecutive inpatient days', nums('law_three_days', r'not less than (\d+) consecutive days'), [3])
    ok('notice: more than, and by, hours', notice(), [24, 36])
    ok('observation stays 2012', [r[1:] for r in nights()], [(126264, 8), (833583, 55), (385830, 26), (166198, 11), (1511875, 100)])
    ok('their sum', sum(r[1] for r in nights()[:4]) == nights()[4][1]); ok('their shares', all(round(100 * r[1] / nights()[4][1]) == r[2] for r in nights()))
    ok('stays and who paid, 2012', paid(), (617702, 25245, 23148, 2097)); ok('paid and not paid make all', paid()[2] + paid()[3] == paid()[1]); ok('percent not paid', round(100 * paid()[3] / paid()[1], 1), 8.3)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
