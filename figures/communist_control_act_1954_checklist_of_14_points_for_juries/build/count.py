#!/usr/bin/env python3
"""The checklist of the Communist Control Act: makes the tables from sources/ and tests the numbers of the post, the cards and the page.
  python3 build/count.py           writes tables/*.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check code=FILE killian=FILE   also looks up each point in a text that you saved yourself
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LAW = tsv('section_844'); LEAD = LAW[0]['exact_words']; POINTS = LAW[1:]; JURY = tsv('instruction_killian')
SIGNS = [r for r in POINTS if r['kind'] == 'sign']
def tables():
    a = [['number', 'sign_or_not', 'in_plain_words', 'exact_words_of_50_USC_844']] + [[r['number'], r['kind'], r['in_plain_words'], r['exact_words']] for r in POINTS]
    b = [['number', 'exact_words_368_US_248']] + [[r['number'], r['exact_words']] for r in JURY]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('the_14_points_of_section_844', a), ('the_12_signs_given_to_a_jury_killian', b))}
def page_rows(): return [f"| {r['number']} | {r['in_plain_words']} | {r['exact_words']} |" for r in POINTS]
def plain(s): return ' '.join(re.sub(r'<[^>]+>|\*\d+', ' ', html.unescape(s)).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: ok('points on the page', [l for l in f.read().splitlines() if re.match(r'\| \d+ \|', l)] == page_rows())
    ok('points in the law', len(POINTS), 14); ok('numbered 1 to 14', [r['number'] for r in POINTS] == [str(i) for i in range(1, 15)])
    ok('signs', len(SIGNS), 13); ok('points that are no sign', [r['number'] for r in POINTS if r['kind'] != 'sign'], ['14'])
    ok('signs given to the jury', len(JURY), 12); ok('"shall consider" opens the list', 'shall consider evidence, if presented' in LEAD)
    for r in POINTS: ok(f"card, point {r['number']}, word for word", bool(r['words_on_the_card']) and r['words_on_the_card'] in r['exact_words'])
    for n, w in ((2, 'dues'), (5, 'courier, messenger'), (8, 'signal, semaphore, sign'), (12, 'a willingness to carry out in any manner and to any degree'), (14, 'shall not limit the inquiry')): ok(f'post, point {n}', w in POINTS[n - 1]['exact_words'])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for r in {'code': LAW, 'killian': JURY}[k]: ok(f"{k}: point {r['number']} is in the saved text", plain(r['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
