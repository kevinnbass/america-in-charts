#!/usr/bin/env python3
"""Takes the numbers out of the passages in sources/passages.tsv and writes tables/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: PAS = {r['key']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def words(k): return PAS[k]['exact_words']
def num(k, pat): return int(re.search(pat, words(k)).group(1).replace(',', ''))
APPS = num('33', r'at least ([\d,]+) unique apps')
TOLD = {'two': 2}[re.search(r'notified users of (\w+) apps', words('32_two')).group(1)]
GROUPS = [('took the data of users\' friends in bulk during the phase-out', num('33_groups', r'([\d,]+) apps engaged in bulk')),
          ('kept access to friends\' data after the May 2015 cutoff', num('33_groups', r'([\d,]+) apps that retained')),
          ('collected data without a valid privacy policy', num('33_groups', r'([\d,]+) apps collecting')),
          ('investigators appeared to suspect them of misuse but did not act', num('33_groups', r'([\d,]+) additional apps'))]
def tables():
    a = [['what', 'number', 'place']] + [['apps tied to data misuse, at least', APPS, PAS['33']['place']], ['apps whose users were told', TOLD, PAS['32_two']['place']]]
    b = [['group', 'apps', 'place']] + [[g, n, PAS['33_groups']['place']] for g, n in GROUPS] + [['the four groups added up', sum(n for _, n in GROUPS), 'sum'], ['different apps in all, at least', APPS, PAS['33']['place']]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_apps_and_told', a), ('2_four_groups', b))}
def check():
    bad = 0
    for what, got, want in [('apps, at least', APPS, 2000), ('apps whose users were told', TOLD, 2), ('groups', [n for _, n in GROUPS], [234, 671, 358, 1549]), ('sum of the groups', sum(n for _, n in GROUPS), 2812)] + [(f'tables/{n}.tsv', open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8').read() == t, True) for n, t in tables().items()]:
        print('OK ' if got == want else 'BAD', what, got); bad += got != want
    print('ALL OK' if not bad else f'{bad} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
