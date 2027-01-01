#!/usr/bin/env python3
"""The FDA's lines for insects in food, in household amounts: makes the tables from the passages in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUNCE, POUND = 28.349523125, 453.59237
def rows(name):
    with open(f'{ROOT}/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
S = {r['key']: r['passage'] for r in rows('sources/passages.tsv')}; G = {r['food']: float(r['grams']) / float(r['amount']) for r in rows('sources/usda_weights.tsv')}
def line(key):
    """(count, grams) out of the FDA's own sentence"""
    m = re.match(r'Average (?:of |is )?(?:more than )?([\d,]+)(?: or more)?(?: [a-z/]+)*? per (\d+) grams?\b', S[key]); assert m, key; return int(m[1].replace(',', '')), int(m[2])
CHART = [('Ground pepper', 'ground_pepper_insects', 'pieces of insect'), ('Ground cinnamon', 'ground_cinnamon_insects', 'pieces of insect'), ('Wheat flour', 'wheat_flour_insects', 'pieces of insect'), ('Macaroni and noodles', 'macaroni_insects', 'pieces of insect'), ('Chocolate', 'chocolate_insects', 'pieces of insect'), ('Frozen broccoli', 'frozen_broccoli_insects', 'whole aphids, thrips and mites'), ('Peanut butter', 'peanut_butter_insects', 'pieces of insect'), ('Pizza sauce', 'pizza_sauce_eggs', 'fly eggs')]
MORE = [('Hops', 'hops_aphids', 'aphids'), ('Ground oregano', 'ground_oregano_insects', 'pieces of insect'), ('Ground marjoram', 'ground_marjoram_insects', 'pieces of insect'), ('Ground thyme', 'ground_thyme_insects', 'pieces of insect')]
def ounce(key): n, g = line(key); return n / g * OUNCE
def home():
    """what stands in a kitchen: (food, amount, grams, counted, at the line, exact)"""
    o = []
    for food, amount, grams, key, what in (('Ground cinnamon', 'a teaspoon', G['ground cinnamon'], 'ground_cinnamon_insects', 'pieces of insect'), ('Wheat flour', 'a five-pound bag', 5 * POUND, 'wheat_flour_insects', 'pieces of insect'), ('Macaroni', 'a one-pound box', POUND, 'macaroni_insects', 'pieces of insect'), ('Peanut butter', 'a 16-ounce jar', POUND, 'peanut_butter_insects', 'pieces of insect'), ('Peanut butter', 'a 16-ounce jar', POUND, 'peanut_butter_hairs', 'rodent hairs'), ('Chocolate', 'a bar of 100 grams', 100.0, 'chocolate_insects', 'pieces of insect'), ('Pizza sauce', 'half a cup', G['pizza sauce'] / 2, 'pizza_sauce_eggs', 'fly eggs')):
        n, g = line(key); o.append([food, amount, f'{grams:.1f}', what, f'{n} in {g} grams', f'{n / g * grams:.1f}'])
    return o
def tables():
    T = {'1_lines_in_one_ounce.tsv': [['food', 'counted', 'line_count', 'line_grams', 'in_one_ounce', 'on_the_card']] + [[f, w, *line(k), f'{ounce(k):.1f}', 'yes' if (f, k, w) in CHART else 'no'] for f, k, w in CHART + MORE],
         '2_at_home.tsv': [['food', 'amount', 'grams', 'counted', 'line', 'at_the_line']] + home()}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {f} | {w} | {line(k)[0]:,} in {line(k)[1]} grams | {ounce(k):,.1f} |' for f, k, w in CHART + MORE] + ['| ' + ' | '.join((r[0], r[1], r[3], r[4], f'{float(r[5]):,.1f}')) + ' |' for r in home()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the two tables on the page', [l for l in page if l.startswith('| ') and re.search(r'\| [\d,]+\.\d \|$', l)] == page_rows())
    ok('the lines, count and grams', [line(k) for _, k, _ in CHART + MORE], [(475, 50), (400, 50), (75, 50), (225, 225), (60, 100), (60, 100), (30, 100), (30, 100), (2500, 10), (1250, 10), (1175, 10), (925, 10)])
    ok('in one ounce', [round(ounce(k), 1) for _, k, _ in CHART + MORE], [269.3, 226.8, 42.5, 28.3, 17.0, 17.0, 8.5, 8.5, 7087.4, 3543.7, 3331.1, 2622.3])
    ok('at home', [float(r[5]) for r in home()], [20.8, 3401.9, 453.6, 136.1, 4.5, 60.0, 37.8])
    ok('four hairs in a 16-ounce jar of peanut butter are under the line, five over', 4 / POUND * 100 < line('peanut_butter_hairs')[0] <= 5 / POUND * 100)
    ok('100 grams of pizza sauce are less than half a cup', 100 < G['pizza sauce'] / 2)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
