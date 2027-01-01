#!/usr/bin/env python3
"""Counts what one serving of spray oil holds and what the 20 percent rule lets pass, out of the words of the rule.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check rule=FILE   also looks up each 2026 passage in a copy of the rule (XML) that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
from fractions import Fraction as F
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('sources/passages.tsv')}; USDA = {r['what']: F(r['amount']) for r in tsv('sources/usda_spray.tsv')}
def words(k): return PAS[k]['exact_words']
def num(k, pattern): return F(re.search(pattern, words(k)).group(1))
SERVING = num('serving_spray', r'([\d.]+) g'); KCAL = num('factors', r'and (\d+) calories per gram')
ZERO_KCAL = num('zero_calories', r'less than (\d+) calories'); ZERO_FAT = num('zero_fat', r'less than ([\d.]+) gram')
PACKS = num('sample', r'composite of (\d+) '); EXCESS = num('twenty', r'than (\d+) percent')
SECONDS = F(next(k for k in USDA if 'second' in k).split('about ')[1].split(' ')[0])
def show(x): return f'{float(x):.2f}'.rstrip('0').rstrip('.')
def sprays():
    a = [['seconds_of_spray', 'servings', 'grams_of_oil', 'calories_pure_oil', 'grams_of_fat', 'calories_by_usda_weights', 'label_per_serving_calories', 'label_per_serving_fat_g']]
    for s in (SECONDS, F(1), F(2), F(3), F(5)):
        n = s / SECONDS; g = n * SERVING
        a.append(['1/3' if s == F(1, 3) else show(s), show(n), show(g), show(g * KCAL), show(g), show(n * USDA['one spray, about 1/3 second'] * USDA['energy in 100 grams'] / 100),
                  '0' if SERVING * KCAL < ZERO_KCAL else 'not 0', '0' if SERVING < ZERO_FAT else 'not 0'])
    return a
def limits(): return [['calories_on_the_label', 'highest_average_of_the_sample_that_passes', 'packages_in_the_sample']] + [[str(c), show(c * (100 + EXCESS) / 100), str(PACKS)] for c in (50, 100, 150, 200, 250, 300, 400, 500)]
TABLES = {'1_spray_oil_arithmetic': sprays, '2_what_passes_at_20_percent': limits}
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in TABLES.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok('table ' + n, h.read() == text(f()), True)
    ok('serving, grams', show(SERVING), '0.25'); ok('calories in a gram of fat', show(KCAL), '9'); ok('calories in a serving', show(SERVING * KCAL), '2.25')
    ok('calories printed as zero below', show(ZERO_KCAL), '5'); ok('fat printed as zero below', show(ZERO_FAT), '0.5')
    ok('three seconds, pure oil', sprays()[4][3], '20.25'); ok('three seconds, USDA weights', sprays()[4][5], '21.38')
    ok('packages', show(PACKS), '12'); ok('100 on the label passes up to', limits()[2][1], '120'); ok('1973, percent', show(num('twenty_1973', r'than (\d+) percent')), '20')
    ok('fat in the USDA spray', show(USDA['total fat in 100 grams']), '78.69')
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = re.sub(r'\W+', '', re.sub('<[^>]+>', ' ', f.read()))
        for q in PAS.values():
            if '2026' in q['paper']: ok(f'{k}: {q["key"]} is in the saved rule', re.sub(r'\W+', '', q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in TABLES.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(text(f()))
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
