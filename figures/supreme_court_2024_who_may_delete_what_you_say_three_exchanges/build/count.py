#!/usr/bin/env python3
"""Three exchanges before the Supreme Court: holds every caption of the films against the saved lines of the Court's transcripts and counts.
  python3 build/count.py           writes tables/numbers.tsv, then tests
  python3 build/count.py --check   writes nothing; exit 1 on one changed word, row or number
  python3 build/count.py --check moody=FILE murthy=FILE   also holds the saved lines against a transcript that you turned into text yourself (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LINES, TWICE, CUTS, RULING = tsv('sources/transcript_lines'), tsv('sources/said_twice'), tsv('tables/cuts'), tsv('sources/opinion_sentences')
WORDS = {n: tsv(f'tables/words_{n}') for n in '123'}
ROWS = {'1': 94, '2': 110, '3': 62}
LABEL = re.compile(r"((?:CHIEF JUSTICE|JUSTICE|GENERAL|MR\.) [A-Z]+):")
plain = lambda s: ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-'})).split())
def toks(s):                       # words with their commas and full stops; dashes and capitals don't count
    return [w for w in re.sub(r'(?<!\w)-+(?!\w)|--+', ' ', plain(s)).lower().split() if w]
bare = lambda w: w.strip('.,?')
sec = lambda t: sum(float(x) * k for x, k in zip(reversed(t.split(':')), (1, 60, 3600)))
key = lambda p: tuple(int(x) for x in p.split(':'))
def record(case, a, b):            # the words of the transcript from page:line a to b: (speaker, page:line where the turn begins, word)
    o = []; who = at = None
    for r in LINES:
        if r['case'] != case or not key(a) <= (int(r['page']), int(r['line'])) <= key(b): continue
        t = r['text']; m = LABEL.match(t); here = f"{r['page']}:{r['line']}"
        if m: who, at, t = m[1].title(), here, t[m.end():]
        elif who is None: who, at = r['speaker'], here
        o += [(who, at, w) for w in toks(t)]
    return o
def hold(film):                    # the captions, word by word, against the record
    bad = []; drop = [r for r in TWICE if r['film'] == film]; caps = list(WORDS[film]); said = 0
    for c in (x for x in CUTS if x['film'] == film):
        rec = record(c['case'], c['transcript_from'], c['transcript_to']); i = 0; lo, hi = sec(c['recording_from']), sec(c['recording_to'])
        mine = [w for w in caps if lo - .01 <= sec(w['place_in_the_recording']) < hi]; caps = [w for w in caps if w not in mine]
        for w in mine:
            if abs(sec(w['place_in_the_recording']) - lo - float(w['from_second']) + float(c['film_from_second'])) > .035: bad.append(f"time of {w['caption']!r}")
            for k in toks(w['caption']):
                while drop and rec[i:] and rec[i][1] == drop[0]['page_line']:     # a word said twice: the first one isn't in the caption
                    d = [bare(x) for x in toks(drop[0]['words'])]; n = len(d)
                    if [bare(x[2]) for x in rec[i:i + 2 * n]] != d + d: break
                    i += n; drop.pop(0)
                if i >= len(rec) or rec[i] != (w['speaker'], w['page_line'], k): return [f"{w['page_line']} {w['speaker']}: caption has {k!r}, the transcript has {rec[i] if i < len(rec) else 'nothing'}"] + bad, said
                i += 1; said += 1
        if [x[2] for x in rec[i:]] != toks(c['words_left_out_at_the_end']): bad.append(f"end of part {c['part']}: {rec[i:]}")
    if caps: bad.append(f'{len(caps)} captions outside the cuts')
    if drop: bad.append(f'{len(drop)} repeats not met: {drop[0]}')
    return bad, said
def numbers():
    o = [['film', 'what', 'number']]
    for n in '123':
        w = WORDS[n]; o += [[n, 'captions', len(w)], [n, 'words in the captions', sum(len(toks(x['caption'])) for x in w)], [n, 'repeats shown once', sum(r['film'] == n for r in TWICE)], [n, 'cuts inside', sum(c['film'] == n for c in CUTS) - 1], [n, 'seconds of the recording', f"{sum(sec(c['recording_to']) - sec(c['recording_from']) for c in CUTS if c['film'] == n):.1f}"]]
        for s in sorted({x['speaker'] for x in w}): o.append([n, f'words of {s}', sum(len(toks(x['caption'])) for x in w if x['speaker'] == s)])
    return '\n'.join('\t'.join(map(str, r)) for r in o) + '\n'
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, '' if got is True else got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n in '123':
        ok(f'rows of words_{n}.tsv', len(WORDS[n]), ROWS[n]); b, said = hold(n); ok(f'film {n}: every caption word for word in the transcript', b, [])
    with open(f'{ROOT}/tables/numbers.tsv', encoding='utf-8') as f: ok('tables/numbers.tsv', f.read() == numbers())
    spoken = {c: ' '.join(toks(' '.join(LABEL.sub(' ', r['text']) for r in LINES if r['case'] == c))) for c in ('moody', 'murthy')}; law = ' | '.join(' '.join(toks(r['words'])) for r in RULING)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for label, what in (('Of it from the recording, seconds', 'seconds of the recording'), ('Cuts inside', 'cuts inside'), ('Captions', 'captions'), ('Words in the captions', 'words in the captions'), ('Words said twice, shown once', 'repeats shown once')):
        ok(f'README table: {label}', f"| {label} | " + ' | '.join(l.split('\t')[2] for l in numbers().split('\n') if l.split('\t')[1:2] == [what]) + ' |\n' in page)
    q = [x for x in re.findall(r'"([^"]+)"', page) if len(x.split()) >= 3]
    for x in q:
        z = ' '.join(toks(x)).rstrip('.,?'); ok(f'README quotes: {x[:60]}', z in spoken['moody'] or z in spoken['murthy'] or z in law)
    for k, p in files:
        with open(p, encoding='utf-8') as f: pages = f.read().split('\f')
        have = {}
        for p_ in pages:
            m = re.search(r'^\s*Official\s+(\d+)\s*$', p_, re.M)
            if m: have.update({(m[1], a): ' '.join(toks(t)) for a, t in re.findall(r'^ ?(\d{1,2})[ ]+(\S.*)$', p_, re.M)})
        ok(f'{k}: saved lines that differ from your file', [f"{r['page']}:{r['line']}" for r in LINES if r['case'] == k and have.get((r['page'], r['line'])) != ' '.join(toks(r['text']))], [])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        with open(f'{ROOT}/tables/numbers.tsv', 'w', encoding='utf-8') as f: f.write(numbers())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
