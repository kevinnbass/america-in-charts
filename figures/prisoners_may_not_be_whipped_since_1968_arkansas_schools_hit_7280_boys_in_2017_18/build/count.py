#!/usr/bin/env python3
"""Pupils hit at American public schools, by State and sex: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the post and the cards; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SCHOOLS, PUPILS = rows('corporal_punishment_by_school_2017_18.tsv'), {r['state']: r for r in rows('pupils_by_state_2017_18.tsv')}
WORDS = {r['key']: r['words'] for r in rows('court_and_law_passages.tsv')}
K12 = ('tot_discwodis_corp_', 'tot_discwdis_corp_idea_', 'sch_discwdis_corp_504_')
def states():
    """state -> boys, girls (kindergarten to 12th grade), preschool boys, preschool girls, times"""
    o = {}
    for r in SCHOOLS:
        for s in (r['lea_state'], 'US'):
            a = o.setdefault(s, [0] * 5)
            for i, x in enumerate('mf'): a[i] += sum(int(r[k + x]) for k in K12); a[2 + i] += int(r['tot_psdisc_corp_' + x])
            a[4] += int(r['sch_corpinstances_wodis']) + int(r['sch_corpinstances_wdis'])
    return o
S = states(); TOP = sorted((s for s in S if s != 'US'), key=lambda s: (-S[s][0], s))
NAMES = dict(MS='Mississippi', TX='Texas', AL='Alabama', AR='Arkansas', OK='Oklahoma', TN='Tennessee', GA='Georgia', MO='Missouri')
def pupils(s, sex): return sum(int(r[sex]) for r in PUPILS.values()) if s == 'US' else int(PUPILS[s][sex])
def one_in(s, i): return pupils(s, ('boys', 'girls')[i]) / S[s][i] if S[s][i] else None
def cells(what, sex): return sum(int(v) for r in rows('florida_brief_2023_24_cells.tsv') if (r['what'], r['sex']) == (what, sex) for k, v in r.items() if k not in ('what', 'sex', 'group'))
def tables():
    f = lambda x: '' if x is None else f'{x:.1f}'
    T = {'1_pupils_hit_by_state_2017_18.tsv': [['state', 'boys_hit', 'girls_hit', 'boys_enrolled', 'girls_enrolled', 'one_boy_in', 'one_girl_in', 'preschool_boys_hit', 'preschool_girls_hit', 'times_k_to_12']] + [[s, *S[s][:2], pupils(s, 'boys'), pupils(s, 'girls'), f(one_in(s, 0)), f(one_in(s, 1)), *S[s][2:]] for s in ['US'] + TOP],
         '2_boys_and_girls_2023_24.tsv': [['what', 'boys', 'girls']] + [[w, cells(w, 'boys'), cells(w, 'girls')] for w in ('corporal punishment', 'seclusion')],
         '3_minutes_a_week.tsv': [['who', 'what', 'minutes']] + [['federal prisoner in special housing', 'exercise, at least', 300], ['Florida kindergartner', 'recess, at least', 100], ['Florida kindergartner', 'physical education', 150]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {NAMES[s]} | {S[s][0]:,} | {S[s][1]:,} | one in {one_in(s, 0):.0f} | one in {one_in(s, 1):.0f} |' for s in TOP[:8]]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the State table on the page', [l for l in page.splitlines() if l.startswith('| ') and '| one in' in l] == page_rows())
    ok('schools that reported a pupil hit, each once', (len(SCHOOLS), len({r['combokey'] for r in SCHOOLS})), (3577 + 46, 3577 + 46))
    u = S['US']; ok('the published table 233.27: male, female', (u[0] + u[2], u[1] + u[3]), (57014, 13334))
    ok('boys, percent of all', round(100 * 57014 / 70348), 81)
    ok('Arkansas, boys and girls', S['AR'][:2], [7280, 1652]); ok('Mississippi, one boy in', round(one_in('MS', 0)), 16)
    ok('preschool, boys and girls', u[2:4], [691, 165]); ok('the eight States of the card', TOP[:8], ['MS', 'TX', 'AL', 'AR', 'OK', 'TN', 'GA', 'MO'])
    ok('2023-24 hit, boys and girls', (cells('corporal punishment', 'boys'), cells('corporal punishment', 'girls')), (16144, 3707))
    ok('2023-24 seclusion, boys and girls, as in table 5 of the brief', (cells('seclusion', 'boys'), cells('seclusion', 'girls')), (25042, 7218))
    ok('minutes', (5 * 60, 100 + 150, 5 * 60 - 250), (300, 250, 50))
    for k in ('need', 'decency', 'open', 'holding'): ok('words on the page: ' + k, WORDS[k] in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
