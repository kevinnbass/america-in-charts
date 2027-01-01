#!/usr/bin/env python3
"""Four federal rules that ask for your sex: makes tables/four_rules.tsv from sources/passages.tsv and tests it.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one letter or digit has changed
Python 3, standard library only."""
import csv, hashlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('sources/passages')}; SRC = {r['key']: r for r in tsv('sources')}; SUR = {r['sex']: r for r in tsv('sources/survey_prison_rows_by_sex')}
def words(k): return PAS[k]['exact_words']
RULES = [  # since, what, passage, words that carry it, what the other sex has
    ('1920', "Who may run the Labor Department's Women's Bureau", 'bureau_law', 'a director, a woman,', 'No man may hold the post'),
    ('2010', 'Whose sterilization most health plans must pay for in full', 'plans_footnote', 'sterilization surgery for men', 'For women it is the first item on the list of what must be free'),
    ('2012', 'Who may not be patted down by guards of the other sex', 'prison_rule', 'female inmates', 'In adult prisons and jails the ban leaves men out'),
    ('1986', 'Who must promise money in writing before a child born abroad out of wedlock is a citizen through them', 'child_father_money', 'the father', 'Paragraph (c), on the mother, has no such promise')]
def table():
    a = [['since', 'rule', 'exact_words', 'words_that_carry_it', 'the_other_sex', 'source', 'address']]
    for y, w, k, m, o in RULES: s = SRC[PAS[k]['source_key']]; a.append([y, w, words(k), m, o, s['what_it_is'], s['address']])
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/tables/four_rules.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    for k, r in PAS.items(): ok(f'passage {k} unchanged', hashlib.sha256(r['exact_words'].encode()).hexdigest() == r['sha256'], True)
    for _, _, k, m, _ in RULES: ok(f'{k}: the marked words stand in it', m in words(k), True)
    ok('the promise of money names the mother', 'mother' in words('child_father_money'), False)
    ok('the paragraph on the mother names a promise or money', bool(re.search('agree|support|writing|father', words('child_mother'))), False)
    ok('the proposal of 2026 still names female inmates only', words('prison_proposal_2026').replace('cross-sex', 'cross-gender') == words('prison_rule'), True)
    ok('sexual victimization by staff in prison, 2023-24, percent of men and of women', (SUR['Male']['by_staff_percent_2023_24'], SUR['Female']['by_staff_percent_2023_24']), ('2.2', '2.3'))
    with open(f'{ROOT}/sources/survey_prison_rows_by_sex.tsv', 'rb') as f: ok('survey rows unchanged', hashlib.sha256(f.read()).hexdigest(), 'df83987eaa5f13c9bca1b7eec0bf5ab0be1b5b14d122d058ffd058633e6983a1')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        with open(f'{ROOT}/tables/four_rules.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check())
