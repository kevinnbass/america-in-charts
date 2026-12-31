#!/usr/bin/env python3
"""32 known cases in which a government tried to stop a text that was already written.
  python3 build/count.py --check          tests tables, README.md, LIMITS.md, ALT.txt and card.json against each other
  python3 build/count.py --papers FOLDER  looks up the numbers of the three stories and of the AI part in the saved papers (PDFs as .txt)
The last line is count: PASS or count: FAIL. Only the standard library."""
import collections, csv, hashlib, html, json, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
table = lambda n: list(csv.DictReader(open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8', newline=''), delimiter='\t'))
bad = 0


def ok(what, a, b=True):
    global bad
    bad += a != b
    print('OK  ' if a == b else 'BAD ', what, '' if a == b else f'{a} wanted {b}')


def flat(p):
    t = read(p)
    if p.endswith('.html'):
        t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t)))
    return re.sub(r'\s+', ' ', t.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'"))


def papers(d):
    for f, q in (
        ('echr_sunday_times2.html', 'around 715,000 copies were printed and nearly all were sold by October 1987'),
        ('echr_sunday_times2.html', 'which had been advised that proceedings to restrain publication in the United States would not succeed'),
        ('echr_sunday_times2.html', 'No steps to prevent such imports were taken by the British Government'),
        ('echr_sunday_times2.html', 'The appeal was dismissed on 2 June 1988'),
        ('litrev.html', "Wright's publishers had hoped for sales of twenty thousand"),
        ('olg_koeln_6U146_20.txt', 'einstweiligen Verf\u00fcgung vom 13.03.2019 entfernte der Beklagte die Zusammenfassung'),
        ('olg_koeln_6U146_20.txt', '05.06.2019 waren bereits mehr als 43.000 Antr\u00e4ge gestellt und vom Kl\u00e4ger positiv verbeschieden worden'),
        ('olg_koeln_6U146_20.txt', 'von jedermann frei genutzt werden kann'),
        ('bfr_bgh_en.txt', 'is deemed final'),
        ('eff_mbta_opposition_to_cross_motion_8-14-08.txt', 'Saturday 8/9/2008 at 2:00 PM'),
        ('eff_granickdeclaration081208.txt', "through the MBTA's unsealed filings in this case"),
        ('eff_tro_2008-08-09.txt', 'at 1:30 pm this 9th day of August'),
        ('dmlp_tro_hearing_2008-08-09.txt', 'the order enters as of 1:30 today'),
        ('lords_cavendish_1989.html', 'I would accordingly dismiss the appeal'),
        ('thetech_mbta.html', 'On Aug. 19, a federal judge dissolved the gag order'),
        ('ntia.txt', 'once model weights have been widely released, it is difficult to "un-release" them.'),
        ('ntia.txt', 'should not restrict the wide availability of model weights for dual-use foundation models at this time'),
        ('fas_index.html', 'At the end of fiscal year 2026, there were 6,653 secrecy orders in effect.'),
        ('xai_grok_os.html', 'We are releasing the weights and the architecture under the Apache 2.0 license.')):
        ok(f'{f}: {q[:80]}', q in flat(f'{d}/{f}'))
    n = {r['what'].split()[0]: r['number'] for r in table('three_stories_and_ai')}
    ok('downloads of gpt-oss-20b', str(json.loads(read(f'{d}/hf_gptoss20_x55.json'))['downloadsAllTime']), n['Downloads'])
    for r in table('sources'):
        ok('sum of '+r['file'], hashlib.sha256(open(f"{d}/{r['file']}", 'rb').read()).hexdigest(), r['sha256'])


def check():
    M, L, A, C = read(f'{ROOT}/README.md'), read(f'{ROOT}/LIMITS.md'), read(f'{ROOT}/ALT.txt'), read(f'{ROOT}/build/card.json')
    R = table('all_32_cases')
    K = ('FOR', 'AGAINST', 'UNCLEAR', 'OUTSIDE')
    n = lambda k, q=lambda r: True: [sum(r[k] == m and q(r) for r in R) for m in K]
    chance, both = (lambda r: r['found_by_chance'] == 'yes'), (lambda r: r['first_reader'] == r['second_reader'])
    ok('32 cases, numbered', [r['no'] for r in R], [str(i) for i in range(1, 33)])
    a, b, e = n('first_reader'), n('second_reader'), n('first_reader', both)
    ok('first reader', a, [17, 5, 10, 0]); ok('second reader', b, [12, 3, 15, 2]); ok('both the same', e, [11, 3, 8, 0])
    ok('column both_the_same', [r['both_the_same'] for r in R], ['yes' if both(r) else 'no' for r in R])
    for m, x, y, z in zip(K, a, b, e):
        ok(f'README, line {m}', re.search(rf'^\| {m} \| {x} \| {y} \| (\*\*)?{z}(\*\*)? \|', M, re.M) is not None)
    ok('by chance, first', n('first_reader', chance), [5, 2, 3, 0]); ok('by chance, second', n('second_reader', chance), [5, 1, 3, 1])
    ok('without chance, second', n('second_reader', lambda r: not chance(r)), [7, 2, 12, 1])
    G = table('found_after_the_count')
    ok('found after the count', [r['speaks'] for r in G], ['AGAINST']*4+['FOR'])
    for r in G:
        ok('README, '+r['case'], f"| {r['case']} |" in M)
    ok('one sentence', [r['no'] for r in R if r['opened'] == 'one sentence'], ['13'])
    ok('secondary pages', sum(r['opened'] == 'secondary page' for r in R), 16)
    for s in ('agree on 22 of the 32', '17 for, 5 against and 10 unclear', '12 for, 3 against, 15 unclear and 2 outside', '11 for, 3 against and 8 unclear', '10 of the 32', '16 of the 32'):
        ok('README or LIMITS says '+s, s in M+L)
    for r in R:
        ok(f"README, case {r['no']}", f"| {r['no']} | {r['case']} |" in M and re.search(rf"^\| {r['no']} \|.*\| {r['first_reader']} \| {r['second_reader']} \|$", M, re.M) is not None)
    for w, s in (('Copies of Spycatcher printed', '715,000'), ('Copies of Spycatcher its', '20,000'), ('Requests', '43,000'), ('Secrecy', '6,653'), ('Downloads', '117,255,308')):
        v = [r['number'] for r in table('three_stories_and_ai') if r['what'].startswith(w)][0]
        ok(f'{w}: {s} in README', [f'{int(v):,}', s in M], [s, True])
    b = {r['label']: r['value'] for r in json.loads(C)['bars']['rows']}
    ok('card', b, {'20,000': 20000, 'about 715,000': 715000}); ok('ALT.txt', '20,000' in A and 'about 715,000' in A)
    if os.path.exists(f'{ROOT}/MANIFEST.sha256'):
        for l in read(f'{ROOT}/MANIFEST.sha256').splitlines():
            h, p = l.split('  ', 1)
            ok('file '+p, hashlib.sha256(open(f'{ROOT}/{p}', 'rb').read()).hexdigest() == h)


if '--papers' in sys.argv:
    papers(sys.argv[sys.argv.index('--papers')+1])
check()
print('count: FAIL' if bad else 'count: PASS')
sys.exit(bool(bad))
