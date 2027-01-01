#!/usr/bin/env python3
"""Facebook's words to the White House in 2021: makes the two tables from sources/ and tests days, counts and words.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
  python3 build/count.py --check house=FILE.pdf meta=FILE.html   also looks up the passages in the originals that you saved (pdftotext needed for the PDF)
Pages 225 and 226 of the report are pictures without text; compare those passages with the pictures in sources/.
Python 3, standard library only."""
import csv, hashlib, html, os, re, subprocess, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS, KIND = tsv('sources/passages.tsv'), tsv('sources/kinds_of_posts.tsv')
SRC = {r['key']: r for r in tsv('sources.tsv')}
def words(n): return next(p['exact_words'] for p in PAS if p['order'] == str(n))
def day(n): return date.fromisoformat(next(p['date'] for p in PAS if p['order'] == str(n)))
def held(): return [k for k in KIND if "don't recommend" in k['exact_words_on_what_to_do']]
def text(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    a = [['date', 'who', 'to_whom', 'kind_of_paper', 'exact_words', 'printed_page', 'address']]
    a += [[p['date'], p['who'], p['to_whom'], p['kind_of_paper'], p['exact_words'], p['printed_page'] or 'web page', SRC[p['source_key']]['address']] for p in PAS]
    b = [['order', 'kind_of_post', 'what_the_notes_say_to_do', 'says_dont_recommend', 'printed_page']]
    b += [[k['order'], k['kind'], k['exact_words_on_what_to_do'], 'yes' if k in held() else 'no', '162'] for k in KIND]
    b += [['total', f'{len(KIND)} kinds', '', f'{len(held())} yes', '162']]
    return {'1_who_said_what.tsv': text(a), '2_eight_kinds_of_posts.tsv': text(b)}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('kinds of posts', len(KIND), 8); ok("kinds with the words don't recommend", len(held()), 3)
    ok('true stories are one of them', 'True but shocking stories' in [k['kind'] for k in held()], True)
    ok('days from the meeting to the e-mail', (day(5) - day(1)).days, 9); ok('days from the e-mail to the answer', (day(7) - day(5)).days, 1)
    ok('day of the meeting in July', day(10).isoformat(), '2021-07-16'); ok('day of the statement of Meta', day(13).isoformat(), '2025-01-07')
    ok('the phrase of March 12', 'doctor dies 3 days after getting COVID vaccine – may be a barrier, is true, but still problematic' in words(1), True)
    ok('the phrase of March 21', words(5).startswith('This is often-true content, which we allow at the post level'), True)
    ok('the phrase of July 16', 'demoted borderline COVID information, even if it is not false' in words(10), True)
    for k, p in files:
        with open(p, 'rb') as f: raw = f.read()
        print('   ', k, 'is the same file as in sources.tsv:', hashlib.sha256(raw).hexdigest() == SRC[k]['sha256_of_the_original'])
        for q in PAS:
            if q['source_key'] != k: continue
            if k == 'house':
                n = int(q['printed_page'])
                if n in (225, 226): print('    passage', q['order'], 'page', n, 'is a picture: compare it with the picture in sources/'); continue
                t = subprocess.run(['pdftotext', '-layout', '-f', str(n + 1), '-l', str(n + 1), p, '-'], capture_output=True, text=True, check=True).stdout
                t = '\n'.join(l for l in t.splitlines() if not re.fullmatch(r'\s*[A-Z]{1,2}\s*', l))   # single letters of the watermark
            else: t = re.sub(r'<[^>]+>', '', html.unescape(raw.decode('utf-8')))
            t = plain(re.sub(r'\s+JC$', '', t, flags=re.M)); v = plain(q['exact_words']).split(' ')
            # the watermark can push one printed line out of order in the text of the PDF: then both halves must be there
            there = ' '.join(v) in t or any(' '.join(v[:i]) in t and ' '.join(v[i:]) in t for i in range(4, len(v) - 3))
            ok(f'{k}: passage {q["order"]} is in the original', there, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
