#!/usr/bin/env python3
"""Carnegie Medals, a lot of 400 award texts: makes the tables from sources/lot_400.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the numbers on the page; exit 1 on any difference"""
import csv, math, os, random, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERAS = [(1904, 1929), (1930, 1959), (1960, 1989), (1990, 2026)]
def rows():
    with open(f'{ROOT}/sources/lot_400.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def margin(k, n):
    """95 percent interval of Wilson, percent"""
    z = 1.96; p = k / n; c = (p + z * z / (2 * n)) / (1 + z * z / n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n); return 100 * (c - h), 100 * (c + h)
def line(what, k, n): a, b = margin(k, n); return [what, k, n, f'{100 * k / n:.1f}', f'{a:.1f}', f'{b:.1f}']
def parts(R=None):
    R = R or rows(); M = [r for r in R if r['rescuer'] == 'male']; F = [r for r in R if r['rescuer'] == 'female']
    G = {k: [r for r in v if r['in_danger'] not in ('not in this text', 'number of people unknown')] for k, v in (('m', M), ('f', F))}
    return R, M, F, G
def has(r, k): return k in r['in_danger'].split(', ')
def tables():
    R, M, F, G = parts(); H = ['what', 'count', 'of', 'percent', 'low_95', 'high_95']
    t1 = [H, line('medals to men and boys', len(M), len(R)), line('medals to women and girls', len(F), len(R))] + [line(f'men and boys, deeds of {a} to {b}', sum(a <= int(r['year']) <= b for r in M), sum(a <= int(r['year']) <= b for r in R)) for a, b in ERAS]
    t2 = [H, line('died, all', sum(r['died'] == 'yes' for r in R), len(R)), line('died, men and boys', sum(r['died'] == 'yes' for r in M), len(M)), line('died, women and girls', sum(r['died'] == 'yes' for r in F), len(F))]
    t3 = [H]
    for k, l in (('m', 'men and boys'), ('f', 'women and girls')):
        g = G[k]; t3 += [line(f'{l} went in for {w}', sum(has(r, x) for r in g), len(g)) for x, w in (('child', 'a child under 18'), ('woman', 'a woman'), ('man', 'a man'))] + [line(f'{l} went in for a child or a woman', sum(has(r, 'child') or has(r, 'woman') for r in g), len(g))]
    acts = sorted({r['danger'] for r in R}, key=lambda a: (-sum(r['danger'] == a for r in R), a)); t4 = [['danger', 'medals', 'to_men_and_boys', 'to_women_and_girls']] + [[a, sum(r['danger'] == a for r in R), sum(r['danger'] == a for r in M), sum(r['danger'] == a for r in F)] for a in acts]
    T = {'1_medals_by_sex.tsv': t1, '2_died.tsv': t2, '3_who_was_in_danger.tsv': t3, '4_kinds_of_danger.tsv': t4}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def numbers():
    R, M, F, G = parts(); g = G['m']
    return {'n': len(R), 'men': len(M), 'women': len(F), 'men_percent': 100 * len(M) / len(R), 'died_of_100': round(100 * sum(r['died'] == 'yes' for r in R) / len(R)), 'men_with_ages': len(g),
            'saved': {k: round(100 * sum(has(r, k) for r in g) / len(g)) for k in ('child', 'woman', 'man')}, 'child_or_woman': round(100 * sum(has(r, 'child') or has(r, 'woman') for r in g) / len(g))}
def page_rows():
    """the rows of the tables on the page, made from the counts"""
    o = []
    for n in ('1_medals_by_sex.tsv', '2_died.tsv', '3_who_was_in_danger.tsv'): o += ['| ' + ' | '.join([c[0][0].upper() + c[0][1:], c[1], c[2], f'{float(c[3]):.0f}%', f'{float(c[4]):.0f}% to {float(c[5]):.0f}%']) + ' |' for c in (l.split('\t') for l in tables()[n].splitlines()[1:])]
    return o
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if got is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the tables on the page', [l for l in page if l.startswith('| ') and l.endswith('% |')] == page_rows())
    R = rows(); ok('pages drawn, all different', [len(R), len({r['address'] for r in R})], [400, 400]); ok('numbers of the lot', [int(r['lot']) for r in R] == list(range(1, 401)))
    with open(f'{ROOT}/sources/page_list.txt', encoding='utf-8') as f: names = f.read().split()
    ok('different names on the page list', len(names), 10469); ok('the lot drawn again is the same', random.Random(20270102).sample(names, 400) == [r['address'].rstrip('/').split('/')[-1] for r in R])
    N = numbers(); ok('the numbers of the cards and the post', [N['men'], N['women'], N['died_of_100'], N['saved'], N['child_or_woman']], WANT)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
WANT = [369, 31, 20, {'child': 41, 'woman': 27, 'man': 43}, 63]
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
