#!/usr/bin/env python3
"""Takes every number out of the word-for-word passages in sources/passages.tsv and writes the tables.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check testimony=FILE senate=FILE   also looks up each passage in the text of a document that
      you saved yourself (pdftotext DOCUMENT.pdf FILE, without -layout); the keys are those of sources.tsv
Python 3, standard library only."""
PASSAGES_SHA256 = 'caf49b41243b2af2d0e03578918a5cacb39cd674613c17a5d8dedfc983f79f49'
import csv, hashlib, html, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return {r['key']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
P, S = tsv('sources/passages'), tsv('sources')
WORD = {'one': 1, 'three': 3, 'four': 4, 'nine': 9}
def words(k): return P[k]['exact_words']
def pick(k, pattern):
    m = re.search(pattern, words(k))
    if not m: sys.exit(f'STOP: passage {k} no longer says {pattern}')
    return m[1]
def whole(k, pattern): return int(pick(k, pattern).replace(',', ''))
AIR, NAVY, ARMY = (whole('bases_plea', p) for p in (r'(\d+) U\.S\. Air Force', r'(\d+) U\.S\. Navy', r'(\d+) U\.S\. Army'))
BEFORE, AFTER, STATES = AIR + NAVY + ARMY, whole('bases_after', r'at (\d+) Army'), whole('bases_after', r'in (\d+) states')
HOMES, PEOPLE = whole('bases_after', r'more than ([\d,]+) military'), whole('bases_after', r'approximately ([\d,]+) residents')
FINE, BACK, CIVIL = pick('sentence', r'\$([\d.]+) million in criminal'), pick('sentence', r'\$([\d.]+) million in restitution'), pick('civil', r'\$([\d.]+) million')
ORDERED, PAID = pick('ordered', r'\$([\d.]+) million'), pick('paid', r'US\$([\d.]+)m')
PROBATION, MONITOR = WORD[pick('sentence', r'serve (\w+) years')], WORD[pick('sentence', r'period of (\w+) years')]
SCORE, SCORE_ALL, TOP = pick('score', r'Gordon—([\d.]+)'), pick('score_all', r'score of ([\d.]+)\.$'), whole('scale', r'1 to (\d+)')
ASKED, FAMILIES, PROJECTS = WORD[pick('four', r'(\w+) separate')], WORD[pick('few', r'These (\w+) military')], whole('projects', r'operates (\d+) US')
ORDERS = whole('errors', r'more than ([\d,]+) resident')
def days(): return (date.fromisoformat(S['testimony']['date']) - date.fromisoformat(S['release']['date'])).days
def src(k): r = S[P[k]['report']]; n = P[k]['printed_page']; return [r['date'], P[k]['report'] + (f', p. {n}' if n else '')]
def tables():
    case = [['what', 'value', 'document_date', 'source'],
        ['period of the false fee requests', f"{pick('years', r'around (2013)')} to {pick('years', r'to around (2019)')}, around", *src('years')],
        ['criminal fines', f'over ${FINE} million', *src('sentence')], ['restitution to the military', f'over ${BACK} million', *src('sentence')],
        ['both together, as the Senate staff gives it', f'${ORDERED} million', *src('ordered')], ['both together, as the parent company gives it', f'${PAID} million', *src('paid')],
        ['civil settlement, credited against the criminal amounts, not on top of them', f'${CIVIL} million', *src('civil')],
        ['probation', f'{PROBATION} years', *src('sentence')], ['outside monitor, as ordered', f'{MONITOR} years', *src('sentence')], ['paid in full', 'January 2022', *src('paid_when')]]
    homes = [['what', 'number', 'document_date', 'source'],
        ['Air Force bases', AIR, *src('bases_plea')], ['Navy bases', NAVY, *src('bases_plea')], ['Army bases', ARMY, *src('bases_plea')], ['all three, in the release on the plea', BEFORE, *src('bases_plea')],
        ['bases in the testimony, jointly with the military', AFTER, *src('bases_after')], ['states', STATES, *src('bases_after')], ['military homes, more than', HOMES, *src('bases_after')], ['residents, approximately', PEOPLE, *src('bases_after')],
        ['days from the plea to the testimony', days(), S['testimony']['date'], 'our arithmetic'], ['U.S. military housing projects; one project can cover several bases', PROJECTS, *src('projects')]]
    fam = [['what', 'value', 'document_date', 'source'],
        [f'average work order score of Fort Gordon, 1 to {TOP}, January 1, 2021 to April 25, 2022', SCORE, *src('score')], ['average service score of all housing, 2021', SCORE_ALL, *src('score_all')],
        ['repair requests of one Fort Gordon family, October 2021 to February 2022', ASKED, *src('four')], ['of them logged as mold', 0, *src('logged')], ['families described in the Senate staff report', FAMILIES, *src('few')],
        ['homes at Fort Gordon, approximately', whole('homes_gordon', r'approximately ([\d,]+)'), *src('homes_gordon')], ['resident work orders a year in all housing, more than', ORDERS, *src('errors')]]
    quo = [['passage', 'exact_words', 'document_date', 'source']] + [[k, words(k), *src(k)] for k in P]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_the_case', case), ('2_bases_and_homes', homes), ('3_one_family_and_the_score', fam), ('4_passages_with_dates', quo))}
def plain(s): return re.sub(r'\s+', ' ', html.unescape(s).translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\xa0': ' '}))).strip()
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources/passages.tsv', 'rb') as f: ok('the passages are unchanged', hashlib.sha256(f.read()).hexdigest() == PASSAGES_SHA256, True)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('bases on the day of the plea and in the testimony', (BEFORE, AFTER), (55, 55)); ok('homes and residents', (HOMES, PEOPLE), (43000, 150000)); ok('days between', days(), 125)
    ok('fine and restitution add up to the total of the Senate staff and of the parent company', (f'{float(FINE) + float(BACK):.1f}', PAID), (ORDERED, '65.4'))
    ok('score, requests, families, projects', (SCORE, ASKED, FAMILIES, PROJECTS), ('4.62', 4, 9, 21))
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for r in P.values():
            if r['report'] == k: ok(f"{k}: {r['key']} is there", all(plain(x) in t for x in r['exact_words'].split('[...]')), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
