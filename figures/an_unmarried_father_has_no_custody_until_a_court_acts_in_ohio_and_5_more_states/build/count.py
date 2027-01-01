#!/usr/bin/env python3
"""Custody of a child of unmarried parents in ten States' laws: makes tables/*.tsv from sources/ and tests them.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one letter or digit has changed
Python 3, standard library only."""
import csv, hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('sources/passages')}; SRC = {r['key']: r for r in tsv('sources')}; BIR = {r['key']: r for r in tsv('sources/births')}
def words(k): return PAS[k]['exact_words']
LAWS = [  # State, passage, words that carry it, does her custody last until a court acts although he has signed the form
    ('Ohio', 'ohio_law', 'is the sole residential parent and legal custodian of the child until a court', 'yes'),
    ('Massachusetts', 'massachusetts', 'shall continue to have custody', 'yes'),
    ('Michigan', 'michigan', 'the mother has initial custody', 'yes'),
    ('Minnesota', 'minnesota', 'the mother has sole custody', 'yes'),
    ('South Carolina', 'south_carolina', 'is solely in the natural mother', 'yes'),
    ('Wisconsin', 'wisconsin', 'the mother shall have sole legal custody of the child until the court orders otherwise', 'yes'),
    ('South Dakota', 'south_dakota', 'is entitled to its custody', 'the section has no word on a signed form'),
    ('Arizona', 'arizona', 'for the purposes of this section', 'the sentence holds for the crime of custodial interference only'),
    ('Florida', 'florida', 'If a father has not established paternity', 'no, once paternity is established both are natural guardians'),
    ('Iowa', 'iowa', 'whose paternity has not been acknowledged', 'the sentence covers a child not yet acknowledged')]
ACT = [('The mother has sole custody until a court acts', 'ohio_law', 'act_mother', 'stays'),
       ('How the judge is to see the two parents', 'ohio_equal', 'act_no_preference', 'new words'),
       ('Time with each parent', '', 'act_equal', 'new'), ('The first filing fee', 'hancock_fee', 'act_fee', 'goes, once he is the legal father'),
       ('The first hearing', '', 'act_30_days', 'new')]
def tables():
    a = [['state', 'section', 'exact_words', 'words_that_carry_it', 'mother_has_custody_until_a_court_acts_even_after_he_signs', 'address']]
    for st, k, m, v in LAWS: s = SRC[PAS[k]['source_key']]; a.append([st, s['what_it_is'], words(k), m, v, s['address']])
    b = [['what', 'law_in_force_on_january_1_2027', 'act_of_december_2026', 'change']]
    for w, o, n, c in ACT: b.append([w, words(o) if o else '', words(n), c])
    c = [['place', 'year', 'what', 'value', 'give_or_take', 'address']]
    for r in BIR.values(): c.append([r['place'], r['year'], r['what'], r['value'], r['give_or_take'], SRC[r['source_key']]['address']])
    j = lambda t: '\n'.join('\t'.join(r) for r in t) + '\n'
    return {'1_ten_state_laws': j(a), '2_ohio_law_now_and_the_act_of_2026': j(b), '3_births': j(c)}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    for k, r in PAS.items(): ok(f'passage {k} unchanged', hashlib.sha256(r['exact_words'].encode()).hexdigest() == r['sha256'], True)
    for st, k, m, _ in LAWS: ok(f'{st}: the carrying words stand in the passage', m in words(k), True)
    yes = [l[0] for l in LAWS if l[3] == 'yes']
    ok('laws read, yes, not counted', (len(LAWS), len(yes), len(LAWS) - len(yes)), (10, 6, 4))
    ok('the act of 2026 keeps the rule', 'sole designated parent and legal custodian of the child until a court' in words('act_mother'), True)
    o = {k: float(r['value']) for k, r in BIR.items()}
    ok('Ohio: unmarried over all, percent', round(100 * o['ohio_women'] / o['ohio_all'], 1), o['ohio_share'])
    with open(f'{ROOT}/sources/births.tsv', 'rb') as f: ok('births unchanged', hashlib.sha256(f.read()).hexdigest(), '0ac0b55149f71498c4b963f1f82760693925ccadf95fcf51c3ac081dbaa35076')
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
