#!/usr/bin/env python3
"""Reads sources/ and writes tables/. With --check it counts again and stops on any changed digit. Python alone."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n): return list(csv.DictReader(open(f'{ROOT}/sources/{n}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
W = {r['key']: r['words'] for r in rows('passages.tsv')}
def nums(key, pat):
    m = re.search(pat, W[key]); assert m, key
    return [float(x.replace(',', '')) for x in m.groups()]
N = r'([\d,]+(?:\.\d+)?)'
camp, without = nums('camp_pay', N + ' ' + N + '$')
school, school0 = nums('camp_school', N + ' ' + N + '$')
more, = nums('academy_pay', r'\$' + N); base, said = reversed(nums('academy_base', N + r' percent.*\$' + N))
corps, = nums('corps_result', N + '% higher')
m1, m0 = nums('academy_marriage_table', N + ' ' + N + '$'); c1, c0 = nums('academy_children_table', N + ' ' + N + '$')
yes, no = nums('corps_vote', N + ' to ' + N)
camp_gain, academy_gain = 100 * (camp - without) / without, 100 * more / base
assert round(camp_gain) == 20 == nums('camp_pay_words', r'\(' + N)[0] and round(academy_gain) == 17 == said
assert [round(m0), round(m1)] == [int(x) for x in nums('academy_marriage', N + ' percent.*to ' + N)]
LIST = len(rows('program_list_january_2027.tsv'))
def tables():
    return {
     '1_extra_pay_and_what_became_of_it.tsv': [['what', 'who_is_compared', 'pay_with_it', 'pay_without_it', 'extra_percent', 'extra_percent_rounded', 'what_became_of_it'],
      ['Civilian Conservation Corps', 'one more year in camp against one year less, no lottery', '', '', f'{corps}', round(corps), f'House voted {yes:.0f} to {no:.0f} on June 5, 1942 against more money'],
      ['Career academies', 'young men who won a place by lottery against those who lost, dollars of 2006 a month', f'{base + more:.0f}', f'{base:.0f}', f'{academy_gain:.1f}', round(academy_gain), 'still open; over 350 funded in California'],
      ['National Guard camps', 'young people who won a place by lottery against those who lost, dollars in the year before the survey', f'{camp:.0f}', f'{without:.0f}', f'{camp_gain:.1f}', round(camp_gain), 'Florida ended its camp in 2026']],
     '2_career_academies_family_percent.tsv': [['young_men_eight_years_after_high_school', 'won_a_place', 'lost_the_lottery'], ['married and living together', m1, m0], ['custodial parent', c1, c0]],
     '3_other_numbers.tsv': [['what', 'number'], ['guard camps, diploma or GED after three years, won a place, percent', school], ['guard camps, diploma or GED after three years, lost, percent', school0],
      ['margin of the House vote of June 5, 1942', f'{yes - no:.0f}'], ["camps on the program's own list, January 1, 2027", LIST],
      ["Florida on that list", sum(', FL ' in r['address as listed'] for r in rows('program_list_january_2027.tsv'))], ["Indiana on that list", sum(', IN ' in r['address as listed'] for r in rows('program_list_january_2027.tsv'))]]}
if __name__ == '__main__':
    bad = 0
    for n, t in tables().items():
        s = ''.join('\t'.join(map(str, r)) + '\n' for r in t); f = f'{ROOT}/tables/{n}'
        if '--check' in sys.argv:
            if open(f, encoding='utf-8').read() != s: bad = 1; print('CHANGED', n)
        else: open(f, 'w', encoding='utf-8').write(s)
    print('FAILED' if bad else 'OK'); sys.exit(bad)
