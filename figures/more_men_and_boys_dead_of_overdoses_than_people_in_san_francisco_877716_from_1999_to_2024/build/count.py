#!/usr/bin/env python3
"""Overdose deaths by sex, 1999 to 2024, and the words of the drug treatment grant law.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares; exit 1 on any difference
Needs Python 3 and nothing else."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
D = {int(r['year']): tuple(int(r[k]) for k in ('men_and_boys', 'women_and_girls', 'all')) for r in tsv('overdose_deaths_by_sex.tsv')}
MEN, WOMEN, ALL = ({y: v[i] for y, v in D.items()} for i in range(3))
SF = {int(r['year']): int(r['people']) for r in tsv('san_francisco.tsv')}
LAW = tsv('law_sections_300x_21_to_35.tsv')
WORDS = ('woman', 'women', 'man', 'men', 'male', 'males', 'father', 'fathers', 'boy', 'boys')
def hits(w, sec=None): return sum(len(re.findall(rf'(?i)\b{w}\b', r['text'])) for r in LAW if sec in (None, r['section']))
SECS = list(dict.fromkeys(r['section'] for r in LAW))
def tables():
    run, rows = 0, [['year', 'men_and_boys', 'women_and_girls', 'all', 'men_and_boys_since_1999']]
    for y in sorted(D): run += MEN[y]; rows.append([y, MEN[y], WOMEN[y], ALL[y], run])
    rows.append(['1999-2024', sum(MEN.values()), sum(WOMEN.values()), sum(ALL.values()), run])
    law = [['section', *WORDS]] + [[s] + [hits(w, s) for w in WORDS] for s in SECS] + [['all'] + [hits(w) for w in WORDS]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for n, v in (('1_overdose_deaths_by_year.tsv', rows), ('2_words_in_the_law.tsv', law))}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('every year', sorted(D) == list(range(1999, 2025))); ok('men and women add up to all, every year', all(m + w == a for m, w, a in D.values()))
    ok('men, women, all', [sum(d.values()) for d in (MEN, WOMEN, ALL)], [877716, 453679, 1331395])
    ok('men to 2023', sum(v for y, v in MEN.items() if y < 2024), 822640)
    ok('share of men, percent', f'{100 * sum(MEN.values()) / sum(ALL.values()):.1f}', '65.9')
    ok('worst year', max((v, y) for y, v in MEN.items()), (75814, 2022)); ok('minutes for one death, 2022', f'{365 * 1440 / MEN[2022]:.2f}', '6.93')
    ok('San Francisco', SF[2025], 826079); ok('more than San Francisco in any year of the file', sum(MEN.values()) > max(SF.values()))
    ok('woman and women', hits('woman') + hits('women'), 25); ok('man, men, male, males, father, fathers, boy, boys', sum(hits(w) for w in WORDS[2:]), 0)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
