#!/usr/bin/env python3
"""Makes the two tables from sources/passages.tsv and sources/counts.tsv and tests the numbers and words of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check sat=FILE psat89=FILE ...   also looks up each passage and count of that source in a text that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = tsv('sources/passages'); CNT = tsv('sources/counts')
JURY = 'Each party expressly waives any right to a jury trial in any lawsuit arising from or related to these Rules.'
TESTS = [('psat89', 'PSAT 8/9'), ('psat10', 'PSAT 10'), ('psatnm', 'PSAT/NMSQT'), ('sat', 'SAT, weekend'), ('satday', 'SAT School Day'), ('act', 'ACT')]
def words(k, w): return next(p['exact_words'] for p in PAS if p['source_key'] == k and p['what'] == w)
def count(k): return int(next(c['number'] for c in CNT if c['key'] == k))
def cap(k): return int(float(re.search(r'\$([0-9.]+)', words(k, 'cap')).group(1)))
def table1():
    r = [['test', 'rules_revised', 'jury_sentence_same_as_in_the_SAT_rules', 'gives_up_judge_and_jury_by_arbitration', 'cap_in_dollars_or_the_fee_if_that_is_more']]
    for k, n in TESTS: r.append([n, words(k, 'revised'), 'yes' if any(p['source_key'] == k and p['exact_words'] == JURY for p in PAS) else 'no, own wording', 'yes' if 'judge or jury' in words(k, 'arbitration') else 'no', str(cap(k))])
    return '\n'.join('\t'.join(x) for x in r) + '\n'
def table2(): return 'what\tstudents\tperiod\n' + ''.join(f"{c['what']}\t{c['number']}\t{c['period']}\n" for c in CNT)
TAB = {'1_what_the_rules_say': table1, '2_students': table2}
def plain(s): return re.sub(r'\s+', ' ', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})))
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}')
        if got != want: bad.append(what)
    for n, f in TAB.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok(f'table {n}', h.read() == f(), True)
    for k, n in TESTS[:5]: ok(f'{n}: the jury sentence', words(k, 'jury'), JURY); ok(f'{n}: cap', cap(k), 100)
    ok('ACT: cap', cap('act'), 250)
    ok('states that give the SAT to all 11th graders', len(words('report', 'the nine').split(', ')), 9)
    ok('SAT, class of 2026', count('sat'), 1954833); ok('eighth graders, PSAT 8/9', count('psat89_8'), 428684)
    ok('PSAT 8/9: the grades add up', count('psat89_8') + count('psat89_9') + count('psat89_none'), count('psat89')); ok('PSAT 8/9', count('psat89'), 1088444)
    ok('March 2025: students whose test was handed in early', count('mar25_abroad') + count('mar25_us'), 10086)
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['source_key'] == k: ok(f"{k}: {q['what']} is in the saved text", plain(q['exact_words']) in t, True)
        for c in CNT:
            if c['source_key'] == k: ok(f"{k}: {c['what']} is in the saved text", f"{int(c['number']):,}" in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in TAB.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
