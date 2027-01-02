#!/usr/bin/env python3
"""Reads years and numbers out of the words in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   reads them again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: S = {r['id']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
NOW = 2026
def get(i, pattern):
    m = re.search(pattern, S[i]['words']); assert m, (i, pattern); return int(m.group(1))
def bars():
    """name, first year, last year: what the first card draws"""
    return [
     ('Kansas: off the ballot', get('kansas_history', r'L\. (\d{4})'), NOW),
     ('Joe McCarthy', get('mccarthy_known', r'February (\d{4})'), get('mccarthy_died', r'died in (\d{4})')),
     ('Congress: Communist Control Act', int(S['control_act']['year']), NOW),
     ('Congress: Civil Rights Act', int(S['civil_rights']['year']), NOW),
     ('Louisiana: register', get('louisiana_history', r'Acts (\d{4})'), NOW)]
def t1(): return [['what', 'from', 'to', 'years']] + [[n, str(a), str(b), str(b - a)] for n, a, b in bars()]
def t2():
    fine, years = get('oklahoma_penalty', r'\$(\d+),000'), get('oklahoma_penalty', r'\((\d\d)\) years')
    m = re.search(r'(\d+)-(\d+) vote', S['california_vote']['words']); n = get('texas_number', r'than (\d+) students')
    return [['where', 'since', 'what_the_law_says', 'where_it_stands'],
     ['Kansas', '1941', 'No party tied to the Communist Party on the ballot', "the State's own page of 2026"],
     ['United States', '1954', 'Communist Control Act: knowing members fall under the penalties of an older law', 'U.S. Code, never repealed'],
     ['Oklahoma', '1955', f'The party is illegal; for a knowing member up to {years} years in prison, a fine of up to ${fine},000, or both', 'code file of December 2019'],
     ['United States', '1964', 'Civil Rights Act: what an employer does to a member is not job discrimination under it', 'U.S. Code'],
     ['Louisiana', '1965', 'Whoever a court finds to be a Communist registers within 5 days and every January, with fingerprints', "the State's own page of 2026"],
     ['California', 'page says 1953', f'Knowing membership is enough to fire a public employee; a bill to delete it passed the Assembly {m[1]} to {m[2]} in 2017 and was dropped', 'code page of December 28, 2026'],
     ['Texas', 'in this place since 2012', f'No member of the Communist Party may get a tuition waiver for up to {n} students from the Americas a year', 'code file of March 26, 2026'],
     ['Arkansas', 'quoted in 1994', "No new party on the ballot without an oath on the Communist Party; held against Ross Perot's supporters", 'opinion of June 9, 1994; not shown for a later year'],
     ['United States', 'form of 2026', 'Citizenship form: ever associated with any Communist or totalitarian party anywhere in the world', 'edition of January 30, 2026'],
     ['Nebraska', 'repealed 2015', "Exception for members in the State's job law", 'repealed'],
     ['Washington State', 'repealed 2023', 'Membership in a subversive organization a felony', 'repealed']]
T = {'1_mccarthy_and_four_laws.tsv': t1, '2_laws_and_papers.tsv': t2}
text = lambda rows: '\n'.join('\t'.join(r) for r in rows) + '\n'
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    page = open(f'{ROOT}/README.md', encoding='utf-8').read()
    for n, f in T.items():
        ok(n, open(f'{ROOT}/tables/{n}', encoding='utf-8').read() == text(f()))
        for r in f()[1:]: ok('row on the page: ' + r[0] + ' ' + r[1], '| ' + ' | '.join(r) + ' |' in page)
    ok('years', [(a, b) for _, a, b in bars()] == [(1941, 2026), (1950, 1957), (1954, 2026), (1964, 2026), (1965, 2026)])
    for i in ('kansas', 'civil_rights', 'louisiana', 'california', 'texas', 'citizenship_excuse', 'pride', 'order'): ok('quoted on the page: ' + i, S[i]['words'] in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, f in T.items(): open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8').write(text(f()))
