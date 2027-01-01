#!/usr/bin/env python3
"""Reads the numbers out of the words of the laws in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   reads them again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: S = {r['id']: r for r in csv.DictReader(f, delimiter='\t')}
WORD = {'uno': 1, 'tres': 3, 'seis': 6, 'two': 2, 'four': 4, 'five': 5, 'six': 6, 'one': 1, 'twenty': 20, 'one-half': .5, 'einem': 1, 'zwei': 2, 'fünf': 5, 'acht': 8}
def get(i, pattern):
    """the numbers that stand at the places of the pattern in the words of passage i"""
    m = re.search(pattern, S[i]['words']); assert m, (i, pattern)
    return [WORD[g] if g in WORD else int(g) for g in m.groups()]
def numbers():
    n = {}
    n['cow'] = get('cow', r'sanción de (\w+) a (\w+) años de privación de libertad o multa')
    n['cow_share'] = get('cow_rule', r'el (\w+) por ciento \((\d+) %\) del total de las vacas.* (\d+) kg')
    n['late_minutes'] = get('late', r'more than (\w+) minutes')
    n['late'] = get('absent', r'up to (\w+) months .* up to (\d+) per cent')
    n['quit'] = get('quit', r'from (\w+) to (\w+) months')
    n['car'] = get('car', r'from (\w+) to (\w+) years')
    n['children'] = get('children', r'extent of (\w+) per cent .* children, (\w+) per cent if they have one child and ([\w-]+) per cent if they have two')
    n['insult'] = get('insult_president', r'la sanción es de privación de libertad de (\w+) a (\w+) años')
    n['leave'] = get('leave_basic', r'bis zu (\w+) Jahren')
    n['serious'] = get('leave_serious', r'von (\w+) Jahr bis zu (\w+) Jahren')
    n['silent'] = get('leave_silent', r'bis zu (\w+) Jahren')
    return n
def rows():
    n = numbers(); pc = lambda x: f'{x:g}%'
    return [
     ['Slaughtered your own cow without permission', 'Cuba, penal code of 2022', f'{n["cow"][0]} to {n["cow"][1]} years in prison', 'a fine instead of prison, or both', 'in force; slaughter with permission made easier from October 2026', 'cow'],
     [f'Came more than {n["late_minutes"][0]} minutes late without a good reason', 'Soviet Union, 1940 and 1941', f'up to {n["late"][0]} months of labor at your own job, up to {n["late"][1]}% of your pay withheld', 'no prison camp; served at the workplace', 'from July 1951 court only for repeated or long absence; ended April 1956', 'late, absent'],
     ['Quit your job without permission', 'Soviet Union, 1940', f'{n["quit"][0]} to {n["quit"][1]} months in prison', 'permission was due in cases of illness or study', 'ended April 1956', 'quit'],
     ['Lived off your car, your home or a piece of land instead of a job', 'Soviet Russia, 1961', f'{n["car"][0]} to {n["car"][1]} years of banishment', 'only after a warning that changed nothing', 'the paper does not say', 'car'],
     ['Had no children', 'Soviet Union, 1944', f'a tax of {pc(n["children"][0])} of your income', f'one child {pc(n["children"][1])}, two children {pc(n["children"][2])}; ages 20 to 50 for men, 20 to 45 for women, with exemptions', 'Russia stopped collecting it January 1, 1992', 'children'],
     ['Insulted the president, in words, in writing or by a gesture', 'Cuba, penal code of 2022', f'{n["insult"][0]} to {n["insult"][1]} years in prison', "it has to be about the president's office; for lower officials a fine is possible", 'in force', 'insult, insult_president'],
     ['Looked for a reborn living Buddha without approval', 'China, since 2007', 'an official penalty', 'criminal prosecution only if it amounts to a crime', "listed as valid on the City of Beijing's site", 'reborn, reborn_search'],
     ['Left without permission', 'East Germany, 1979', f'up to {n["leave"][0]} years in prison, in serious cases {n["serious"][0]} to {n["serious"][1]} years', 'in ordinary cases probation or a fine was possible', 'repealed in 1990', 'leave_basic, leave_serious'],
     ['Knew of a serious case of leaving and told nobody', 'East Germany, 1979', f'up to {n["silent"][0]} years in prison', 'probation, a fine or a reprimand possible; close relatives could be spared', 'dropped in June 1990', 'leave_silent'],
    ]
HEAD = ['what_you_did', 'where_and_when', 'what_it_could_bring', 'what_else', 'until_when', 'passages']
def table(): return '\n'.join('\t'.join(r) for r in [HEAD] + rows()) + '\n'
def page_rows(): return ['| ' + ' | '.join(r[:5]) + ' |' for r in rows()]
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    with open(f'{ROOT}/tables/1_nine_laws_on_ordinary_life.tsv', encoding='utf-8') as f: ok('the table', f.read() == table())
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in page_rows(): ok('row on the page: ' + r[2:50], r in page)
    ok('numbers in the words of the laws', numbers() == {'cow': [1, 3], 'cow_share': [6, 6, 345], 'late_minutes': [20], 'late': [6, 25], 'quit': [2, 4], 'car': [2, 5], 'children': [6, 1, .5], 'insult': [1, 3], 'leave': [2], 'serious': [1, 8], 'silent': [5]})
    for i in ('leave_1949', 'program', 'cow_rule', 'late_1951', 'late_1956', 'children_end', 'romance', 'insult_president'): ok('quoted on the page: ' + i, (S[i]['english'] or S[i]['words']).strip() in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    with open(f'{ROOT}/tables/1_nine_laws_on_ordinary_life.tsv', 'w', encoding='utf-8') as f: f.write(table())
