#!/usr/bin/env python3
"""Serious falls that nursing homes left out of their own reports: makes the tables from sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the passages; exit 1 on any difference
  python3 build/count.py --check falls=FILE   also looks up the group rows in the text of the official report that you saved yourself (pdftotext -layout)"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS, PASS, SRC = tsv('sources/exhibits'), tsv('sources/passages'), {r['key']: r for r in tsv('sources')}
NAMES = {'public_fall_rate': 'Fall rate on Medicare\'s website', 'overall_stars': 'Overall stars', 'ownership': 'Owner', 'chain': 'Chain', 'beds': 'Beds', 'place': 'Place', 'length_of_stay': 'Length of stay'}
def num(s): return int(s.replace(',', ''))
def passage(key, has): return next(p['passage_word_for_word'] for p in PASS if p['source'] == key and has in p['passage_word_for_word'])
m = re.search(r'report ([\d,]+) \((\d+) percent\) of the ([\d,]+) falls', passage('falls', 'failed to report'))
LEFT, PRINTED, ALL = num(m[1]), int(m[2]), num(m[3])
m = re.search(r'had (\d+) falls .* reported (\d+) of', passage('falls', 'We identified one')); HOME = (int(m[1]), int(m[2]))
m = re.search(r'more than (\d+) percent to (\d+) percent', passage('diagnoses', 'dropping from')); DRUG = (int(m[1]), int(m[2]))
def group(k): return [(r['group'], num(r['falls']) if r['falls'] else None, int(r['left_out_percent'])) for r in ROWS if r['kind_of_group'] == k]
def tables():
    f = lambda rows: '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
    return {'1_left_out_by_public_fall_rate.tsv': f([['fall_rate_on_medicares_website', 'serious_falls_left_out_percent']] + [[g, p] for g, _, p in group('public_fall_rate')]),
            '2_left_out_by_every_other_group.tsv': f([['kind_of_group', 'group', 'serious_falls', 'left_out_percent']] + [[NAMES[k], g, n if n else 'not printed', p] for k in list(NAMES)[1:] for g, n, p in group(k)]),
            '3_the_whole_count.tsv': f([['what', 'number'], ['serious falls of residents in hospital records, July 2022 to June 2023', ALL], ['left out of the nursing homes\' reports', LEFT], ['in the nursing homes\' reports', ALL - LEFT], ['left out, percent', f'{100 * LEFT / ALL:.1f}'], ['one New York home with five stars: serious falls', HOME[0]], ['one New York home with five stars: in its reports', HOME[1]], ['falls in no star group', ALL - sum(n for _, n, _ in group('overall_stars'))]]),
            '4_what_the_papers_say.tsv': f([['source', 'printed_page', 'word_for_word', 'address']] + [[SRC[p['source']]['what_it_is'], p['printed_page'], p['passage_word_for_word'], SRC[p['source']]['address']] for p in PASS])}
def page_rows(): return [f'| {g} | {p}% |' for g, _, p in group('public_fall_rate')] + [f'| {NAMES[k]} | {g} | {f"{n:,}" if n else "not printed"} | {p}% |' for k in list(NAMES)[1:] for g, n, p in group(k)]
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the tables on the page', [l for l in page.splitlines() if l.startswith('| ') and l.endswith('% |')] == page_rows())
    ok('left out, of all, percent printed', (LEFT, ALL, PRINTED), (18369, 42236, 43)); ok('the printed percent is the quotient', round(100 * LEFT / ALL), PRINTED)
    ok('by public fall rate', [p for _, _, p in group('public_fall_rate')], [62, 45, 36, 29]); ok('by stars', [p for _, _, p in group('overall_stars')], [43, 43, 43, 44, 45])
    ok('falls in no star group', ALL - sum(n for _, n, _ in group('overall_stars')), 526); ok('chain and independent make all', sum(n for _, n, _ in group('chain')), ALL)
    for k in ('overall_stars', 'ownership', 'chain', 'beds', 'place'):
        g = group(k); ok(f'{k}: the groups average to the whole, within a point', abs(sum(n * p for _, n, p in g) / sum(n for _, n, _ in g) - 100 * LEFT / ALL) < 1)
    ok('the New York home', HOME, (13, 3)); ok("one home's drug number, more than / to", DRUG, (80, 5))
    for t in (f'{LEFT:,}', f'{ALL:,}', 'more than 80 percent to 5 percent', '13 of these falls and reported three'): ok('on the page: ' + t, t in page)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = ' '.join(f.read().split())
        for r in ROWS:
            if k == 'falls' and r['falls']: s = f'{num(r["falls"]):,} {r["left_out_percent"]}'; ok(f'in the saved report: {r["group"]} {s}', s in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
