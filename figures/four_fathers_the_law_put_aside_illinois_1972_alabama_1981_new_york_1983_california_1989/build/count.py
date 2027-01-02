#!/usr/bin/env python3
"""Four rulings on fathers: makes tables/*.tsv from sources/*.tsv and tests every number of the post, the cards and the README.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when something has changed
  python3 build/count.py --check new_york=FILE california=FILE illinois=FILE alabama=FILE article=FILE law_2025=FILE
                                    also looks up each passage in the text of a ruling that you saved yourself (PDFs: pdftotext)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROW, VOTE, PAS, DAY, ST = tsv('sources/four_rulings'), tsv('sources/justices'), tsv('sources/passages'), {r['what']: date.fromisoformat(r['day']) for r in tsv('sources/days')}, tsv('sources/states_1981')
def votes(k):
    v = [r['side'] for r in VOTE if r['case'] == k]; return v.count('majority'), v.count('dissent'), v.count('no part')
def age(born, on): return on.year - born.year - ((on.month, on.day) < (born.month, born.day))
def tables():
    a = [['decided', 'state', 'what_the_father_had_done', 'what_the_law_said', 'vote', 'what_the_court_did']]
    for r in sorted(ROW, key=lambda r: r['decided']): y, n, _ = votes(r['case']); a.append([r['decided'], r['state'], r['father'], r['law'], f'{y} to {n}', r['result']])
    b = [['case', 'judge', 'side']] + [[r['case'], r['judge'], r['side']] for r in VOTE]
    d = [['day', 'what', 'days_before_the_adoption']] + [[str(v), k, str((DAY['the judge signs the adoption'] - v).days)] for k, v in sorted(DAY.items(), key=lambda x: x[1]) if k.startswith('the ')]
    c = [['source', 'page', 'exact_words']] + [[p['source'], p['page'], p['exact_words']] for p in PAS]
    return {'1_four_rulings': a, '2_votes': b, '3_new_york_day_by_day': d, '4_passages': c}
def text(a): return '\n'.join('\t'.join(r) for r in a) + '\n'
def plain(s):
    s = s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2014': '-', '\u2013': '-', '\xad': ''}))
    return re.sub(r'\s+', '', re.sub(r'-\s*\n\s*', '', s)).replace('-', '')
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, a in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == text(a), True)
    for k, w in (('new_york', (6, 3, 0)), ('california', (5, 4, 0)), ('illinois', (5, 2, 2)), ('alabama', (7, 1, 1))): ok(f'votes {k}', votes(k), w)
    s = DAY['the judge signs the adoption']
    ok('whole weeks from his petition to the adoption', (s - DAY['the man files his petition']).days // 7, 5)
    ok('days from his learning of it to the adoption', (s - DAY['the man learns of the adoption case']).days, 4)
    ok('his lawyer calls on the day of the adoption', DAY['the lawyer of the man calls the judge'] == s, True)
    ok("the judge had put the man's case on hold before", DAY['the judge learns of it and halts the case of the man'] < s, True)
    v = DAY['Alabama: divorce']; ok('ages of the two boys', (age(DAY['Alabama: first son born'], v), age(DAY['Alabama: second son born'], v)), (7, 4))
    ok('states with the rule in 1981, Alabama among them', (len(ST), any(r['state'] == 'Alabama' for r in ST)), (22, True))
    ok('blood test, rounded down', int(float(next(re.search(r'[\d.]+', p['exact_words']).group() for p in PAS if '98.07%' in p['exact_words']))), 98)
    ok('passages', len(PAS), 30)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(re.sub(r'<[^>]+>', ' ', f.read()))
        for q in PAS:
            if q['source'] == k: ok(f'{k}, page {q["page"]}: "{q["exact_words"][:40]}..."', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
