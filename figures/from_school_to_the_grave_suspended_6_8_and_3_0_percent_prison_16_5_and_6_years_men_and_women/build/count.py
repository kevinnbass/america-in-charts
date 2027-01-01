#!/usr/bin/env python3
"""Men and women at four points of a life: makes the tables from sources/ (Python 3 alone).
  python3 -B build/count.py           writes tables/*.tsv
  python3 -B build/count.py --check   counts again and compares with the tables and the page; exit 1 on any difference"""
import csv, hashlib, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p):
    with open(f'{ROOT}/{p}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {r['key']: r for r in read('sources/rows.tsv')}
WORDS = {r['key']: r['words'] for r in read('sources/passages.tsv')}
def pair(k): r = ROWS[k]; return float(r['boys_or_men']), float(r['girls_or_women'])
def miss65(): return tuple(100 - x for x in pair('reach65'))
def score(k):
    """the United Nations' health score, 0 to 1: (life expectancy - lowest) / (highest - lowest), each sex on its own scale"""
    return tuple((a - lo) / (hi - lo) for a, lo, hi in zip(pair(k), pair('goalpost_low'), pair('goalpost_high')))
# key, label on the card, men, women, printed men, printed women, year
def four():
    f = lambda k, label, p, d, u, y: (k, label, *p, *((f'{x:.{d}f}' if u == '%' else f'{x:.{d}f}'.removesuffix('.0')) + u for x in p), y)
    return [f('suspended', 'Suspended from public school', pair('suspended'), 1, '%', '2017-18'),
            f('lockup', 'Reported sexual misconduct by staff in juvenile lockups', pair('lockup'), 1, '%', '2018'),
            f('prison', 'Average prison sentence for killing a spouse', pair('prison'), 1, ' years', '1988'),
            f('miss65', 'Of 100 born, how many miss 65', miss65(), 0, '', '2024')]
def tables():
    T = {'1_four_numbers_on_the_card.tsv': [['what', 'year', 'boys_or_men', 'girls_or_women', 'as_printed_men', 'as_printed_women', 'men_for_each_1_of_women']] + [[l, y, f'{a:.2f}', f'{b:.2f}', pa, pb, f'{a / b:.2f}'] for _, l, a, b, pa, pb, y in four()],
         '2_the_other_numbers_of_the_post.tsv': [['what', 'year', 'boys_or_men', 'girls_or_women', 'unit']] + [[ROWS[k][c] for c in ('what', 'year', 'boys_or_men', 'girls_or_women', 'unit')] for k in ('suspended_number', 'prison_unprovoked', 'record', 'life', 'life_iceland')],
         '3_the_united_nations_score.tsv': [['country', 'life_men', 'life_women', 'gap_years', 'score_men', 'score_women']] + [[c, ROWS[k]['boys_or_men'], ROWS[k]['girls_or_women'], f'{pair(k)[1] - pair(k)[0]:.1f}', *(f'{s:.4f}' for s in score(k))] for c, k in (('United States', 'life'), ('Iceland', 'life_iceland'))]}
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    return ([f'| {l} | {y} | {pa} | {pb} |' for _, l, _, _, pa, pb, y in four()]
            + [f"| {r['what']} | {r['year']} | {float(r['boys_or_men']):,g} | {float(r['girls_or_women']):,g} |" if k != 'suspended_number' else f"| {r['what']} | {r['year']} | {int(r['boys_or_men']):,} | {int(r['girls_or_women']):,} |" for k, r in ((k, ROWS[k]) for k in ('suspended_number', 'prison_unprovoked', 'record', 'life', 'life_iceland'))]
            + [f"| {c}, the UN's score for health | 2023 | {score(k)[0]:.4f} | {score(k)[1]:.4f} |" for c, k in (('United States', 'life'), ('Iceland', 'life_iceland'))])
def check():
    bad = []
    def ok(what, got, want=True):
        print('OK ' if got == want else 'BAD', what, '' if got == want else f'got {got}, wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/MANIFEST.sha256', encoding='utf-8') as f: pins = {l[66:].rstrip('\n'): l[:64] for l in f}
    here = {os.path.relpath(os.path.join(d, x), ROOT) for d, _, fs in os.walk(ROOT) if '__pycache__' not in d for x in fs} - {'MANIFEST.sha256'}
    ok('the manifest names every file', set(pins) == here)
    for p in sorted(here & set(pins)):
        with open(f'{ROOT}/{p}', 'rb') as f: hashlib.sha256(f.read()).hexdigest() == pins[p] or ok('unchanged: ' + p, False)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    got = [l for l in page.splitlines() if l.startswith('| ') and any(c.isdigit() for c in l)]
    ok('every row of numbers on the page', got == page_rows())
    ok('the four pairs as printed', [x[4:6] for x in four()], [('6.8%', '3.0%'), ('6.1%', '2.9%'), ('16.5 years', '6 years'), ('19', '12')])
    ok('1 in 16 and 1 in 34', tuple(int(100 / x) for x in pair('lockup')), (16, 34))
    ok('about 1.8 million and about 740,000', (round(pair('suspended_number')[0], -5), round(pair('suspended_number')[1], -4)), (1800000, 740000))
    ok('ten years where the dead one had not attacked', pair('prison_unprovoked')[0] - pair('prison_unprovoked')[1], 10)
    ok('life expectancy as said, 76.9 and 81.8', tuple(f'{x:.1f}' for x in pair('life')), ('76.9', '81.8'))
    ok('Iceland, three and a half years', f"{pair('life_iceland')[1] - pair('life_iceland')[0]:.1f}", '3.5')
    ok("even on the United Nations' score, to three digits", tuple(f'{s:.3f}' for s in score('life')), ('0.913', '0.913'))
    for k in ('form', 'custody', 'support', 'biology', 'heading'): ok('quoted on the page: ' + k, WORDS[k].rstrip('.') in page)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if sys.argv[1:] == ['--check']: sys.exit(check())
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
