#!/usr/bin/env python3
"""Counts every number of this page from sources/ and writes tables/. With --check it counts again and stops on any difference, in the tables and in README.md. Python alone."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(p): return list(csv.DictReader(open(os.path.join(ROOT, 'sources', p), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE))
MAYO = []
for r in rows('mayo_schedule_h.tsv'):
    bad, aid = int(r['line_2_bad_debt']), int(r['line_3_of_it_likely_eligible_for_aid'])
    assert f'${aid:,}' in r['explanation_of_line_3'], 'the number of line 3 must stand in its own explanation'
    MAYO.append((int(r['tax_year']), bad, aid))
TOT = ('2023 to 2025', sum(m[1] for m in MAYO), sum(m[2] for m in MAYO))
P = {r['id']: r['passage'] for r in rows('passages.tsv')}
def num(key, pat): return int(re.search(pat, P[key]).group(1).replace(',', ''))
LINE = num('hhs_four', r'\$([\d,]+)')
LIMITS = [  # group, percent of the poverty line for free care, for lower prices, whom it is for
    ('Northwestern Medicine', num('nm_table', r'\$(82,500)') * 100 // LINE, num('nm_table', r'\$(198,000)') * 100 // LINE, 'Illinois residents; free care also with insurance, without copays'),
    ('Cleveland Clinic', num('cc_free', r'up to (\d+)%'), num('cc_lower', r'and (\d+)%'), 'Ohio residents without insurance (Nevada residents at its Nevada offices)'),
    ('Mayo Clinic', num('mayo_free', r'^(\d+)\.'), num('mayo_free', r'(\d+)\.\d+$'), 'tax return for 2025'),
    ('Kaiser, Southern California', num('kp_free', r'- (\d+)%'), num('kp_lower', r'- (\d+)%'), 'policy in effect January 1, 2025'),
    ('Mass General Brigham', num('mgb_table', r'to (\d+)%'), num('mgb_300', r'equal to (\d+)%'), 'Massachusetts and New Hampshire residents; not for insurance copays and deductibles')]
DOLLARS = [(g, f, l, LINE * f // 100, LINE * l // 100, w) for g, f, l, w in LIMITS]
DAYS = (num('irs_days', r'a (\d+)-day “notification'), num('irs_days', r'a (\d+)-day “application'))
BIG = [
    ('Kaiser, Northern California', num('kp_form', r'than (\d+)% of your'), 'a year of your own costs for care, dental care and medication', 'can qualify for aid'),
    ('Mass General Brigham', num('mgb_40', r'exceeding (\d+)%'), 'a year of medical costs, income over six times the poverty line (30% from three to six times)', '60% or 70% off'),
    ('Mayo Clinic', num('mayo_25', r'EXCEEDS (\d+)%'), 'the balance', 'cut at least to what insured patients\' plans pay'),
    ('Cleveland Clinic', num('cc_25', r'than (\d+)%'), 'the balance of one episode of care', 'asked case by case; if approved, those charges are covered'),
    ('Northwestern Medicine', num('nm_cap', r'(\d+)% of the'), 'what you pay in twelve months, income up to six times the poverty line', 'you pay no more than that')]
def tables():
    pc = lambda a, b: f'{100 * a / b:.1f}%'
    return {
     '1_mayo_bad_debt_and_aid.tsv': [('tax_year', 'bad_debt_dollars', 'of_it_might_have_qualified_for_aid_dollars', 'share')] + [(y, b, a, pc(a, b)) for y, b, a in MAYO + [TOT]],
     '2_income_limits_family_of_four_2026.tsv': [('hospital_group', 'free_care_up_to_percent_of_poverty_line', 'lower_prices_up_to_percent', 'free_care_up_to_dollars', 'lower_prices_up_to_dollars', 'for_whom')] + DOLLARS,
     '3_the_way_in_through_a_big_bill.tsv': [('hospital_group', 'percent_of_income', 'what_is_counted', 'what_you_can_get')] + BIG,
     '4_the_days.tsv': [('day', 'what')] + [(DAYS[0], 'before this day after the first bill a nonprofit hospital may not sue, seize, report to credit bureaus (IRS rule)'), (DAYS[1], 'until this day after the first bill a nonprofit hospital must accept an application (IRS rule)')]}
def text(t): return ''.join('\t'.join(map(str, r)) + '\n' for r in t)
def readme_numbers():
    n = [f'{b:,}' for _, b, _ in MAYO + [TOT]] + [f'{a:,}' for _, _, a in MAYO + [TOT]] + [f'{100 * a / b:.1f}%' for _, b, a in MAYO + [TOT]]
    for g, f, l, fd, ld, _ in DOLLARS: n.append(f'| {g} | {f}% | ${fd:,} | {l}% | ${ld:,} |')
    for g, p, _, _ in BIG: n.append(f'| {g} | {p}% |')
    return n + [f'{DAYS[0]} days', f'{DAYS[1]} days', f'${round(TOT[2] / 1e6)} million', f'${LINE:,}']
if __name__ == '__main__':
    bad = 0
    for name, t in tables().items():
        p = os.path.join(ROOT, 'tables', name)
        if '--check' in sys.argv:
            ok = open(p, encoding='utf8').read() == text(t); bad += not ok; print('ok' if ok else 'DIFFERENT', name)
        else: open(p, 'w', encoding='utf8').write(text(t)); print('written', name)
    if '--check' in sys.argv:
        s = open(os.path.join(ROOT, 'README.md'), encoding='utf8').read()
        for n in readme_numbers():
            if n not in s: bad += 1; print('NOT IN README', n)
        print('ALL OK' if not bad else f'{bad} FAULTS'); sys.exit(bool(bad))
