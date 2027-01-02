#!/usr/bin/env python3
"""Title IX and the count: makes tables/ from sources/ and tests every number of the cards and the page.
  python3 build/count.py                      writes the tables, then tests
  python3 build/count.py --check              writes nothing; exit 1 when something has changed
  python3 build/count.py --check KEY=FILE ... also looks up each quotation in a text or web page that you saved yourself (keys: sources.tsv)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
TEAMS, SHARES, QUO, SRC = tsv('sources/teams'), tsv('sources/shares'), tsv('sources/quotations'), {r['key']: r for r in tsv('sources')}
def teams(side, state=None): return [r['team'] for r in TEAMS if r['side'] == side and state in (None, r['on_july_1_2007'])]
def words(n): return next(q['exact_words'] for q in QUO if q['order'] == str(n))
def pct(r):
    w, m = float(r['women']), float(r['men']); return round(100 * m / (w + m), 1)
def men(what): return next(pct(r) for r in SHARES if r['what'] == what)
def tables():
    t = {'james_madison_teams': [['', 'men', 'women']] + [[n, str(len(teams('men', s))), str(len(teams('women', s)))] for n, s in (('teams before', None), ('ended on July 1, 2007', 'ended'), ('teams after', 'kept'))] + [['names of the ended teams', ', '.join(teams('men', 'ended')), ', '.join(teams('women', 'ended'))]]}
    t['mens_share'] = [['what', 'women', 'men', 'unit', "men's share in percent", 'address']] + [[r['what'], r['women'], r['men'], r['unit'], str(pct(r)), SRC[r['source_key']]['address']] for r in SHARES]
    t['the_sentences'] = [['date', 'who', 'exact_words', 'place', 'address']] + [[q['date'], q['who'], q['exact_words'], q['place'], SRC[q['key']]['address']] for q in QUO]
    return {k: '\n'.join('\t'.join(r) for r in v) + '\n' for k, v in t.items()}
def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2014': '-', '\u2013': '-'}))
    return re.sub(r'[^a-z0-9%]+', '', s.lower())  # letters and digits only, so broken lines and marks of the scan don't matter
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 90 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    ok("men's teams before, ended, after", [len(teams('men', s)) for s in (None, 'ended', 'kept')], [13, 7, 6]); ok("women's teams before, ended, after", [len(teams('women', s)) for s in (None, 'ended', 'kept')], [15, 3, 12])
    ok('men among James Madison students', men('James Madison University, students, fall 2006'), 39.0); ok('men among its athletes', men('James Madison University, athletes, fall 2006'), 49.3)
    ok('men among undergraduates, fall 2024', men('All undergraduates in America, fall 2024, provisional'), 43.0); ok('fall 2023', men('All undergraduates in America, fall 2023'), 43.0); ok('fall 2006', men('All undergraduates in America, fall 2006'), 42.9)
    ok('the sentence of the law', 'to grant preferential or disparate treatment to the members of one sex on account of an imbalance' in words(11), True); ok('its proviso is on the page', 'statistical evidence' in words(11), True)
    ok('the vote', 'yeas 88, nays 0' in words(9), True); ok('quotations', len(QUO), 19)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for s in ('| Teams before | 13 | 15 |', '| Ended on July 1, 2007 | 7 | 3 |', '| Teams after | 6 | 12 |', '| Students, fall 2006 | 39% | 61% |', '| Athletes, fall 2006 | 49.3% | 50.7% |', '7,040,237', '16,385,717', '88 to 0'): ok('page: ' + s, s in page, True)
    for r in SHARES:
        if r['source_key'] == 'nces': ok('page has ' + r['what'], f"| {int(r['men']):,} | {int(r['men']) + int(r['women']):,} | {pct(r)}% |" in page, True)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for q in QUO:
            if q['key'] == k: ok(f'{k}: quotation {q["order"]} is in the saved text', plain(q['exact_words']) in t, True)
        if k == 'nces': [ok('nces: ' + n, plain(n) in t, True) for r in SHARES if r['source_key'] == 'nces' for n in (f"{int(r['women']):,}", f"{int(r['men']):,}")]
        if k == 'jmu': [ok('jmu: ' + n, plain(n) in t, True) for n in ('female61%male39%', 'female50.7%male49.3%', "men'sarcherycrosscountrygymnasticsindoortrackoutdoortrackswimmingwrestlingwomen'sarcheryfencinggymnastics", '144studentathletes')]
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
