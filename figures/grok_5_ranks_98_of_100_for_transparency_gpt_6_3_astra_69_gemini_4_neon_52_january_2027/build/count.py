#!/usr/bin/env python3
"""Checks this page: the numbers on it against tables/, both pictures drawn again, every file against MANIFEST.sha256.
  python3 -IB build/count.py --check                 from the files of this folder (needs Pillow)
  python3 -IB build/count.py --check --papers DIR    also takes all numbers and quotations anew out of the saved pages of Artificial Analysis in DIR (names and checksums: sources.tsv)"""
import csv, hashlib, html, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; bad = []
TRAITS = {'truthful': 'truthful', 'admits_uncertainty': 'admitsUncertainty', 'disclaims_assumptions': 'disclaimsWithAssumptions', 'flags_nuances': 'flagsNuances', 'sycophantic': 'sycophantic'}
def table(n): return list(csv.DictReader(open(R / n, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ok(what, good):
    print('ok ' if good else 'BAD', what)
    if not good: bad.append(what)
def models(raw):
    """every model of the page that carries personality scores, out of the page's own data"""
    s = ''.join(json.loads(m[1]) for m in re.finditer(r'(?s)self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', raw)); D = json.JSONDecoder(); out = {}
    for m in re.finditer(r'\{"id":"[0-9a-f-]{36}","slug":', s):
        try: o, _ = D.raw_decode(s, m.start())
        except ValueError: continue
        if 'judged' in o: out[o['shortName']] = o
    return out
def words(raw):
    r = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', raw); r = re.sub(r'<!--.*?-->', '', r); r = re.sub(r'</?(span|b|strong|em|a|i|code)\b[^>]*>', '', r)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', r)))
def main(papers):
    T, C, Q, S = table('tables/transparency.tsv'), table('tables/component_traits.tsv'), table('tables/quotations.tsv'), table('sources.tsv'); page = (R / 'README.md').read_text(encoding='utf-8'); lim = (R / 'LIMITS.md').read_text(encoding='utf-8')
    V = {r['model']: r for r in T}; n = lambda r: round(float(r['transparency_percentile'])); card = json.loads((R / 'build/card.json').read_text(encoding='utf-8'))
    ok('11 models, highest first', len(T) == 11 and [float(r['transparency_percentile']) for r in T] == sorted((float(r['transparency_percentile']) for r in T), reverse=True))
    ok('Grok 5 is second of the 11', T[1]['model'] == 'Grok 5 (max)')
    ok('numbers on the chart', [(r['model'], r['shown']) for r in card['rows']] == [(r['model'], str(n(r))) for r in T])
    for i, r in enumerate(T): ok('row on the page: ' + r['model'], f"| {i + 1} | {r['model']} | {r['maker']} | {n(r)} | {r['interval_low']} to {r['interval_high']} |" in page)
    g = V['Grok 5 (max)']; over = [r['model'] for r in T if r is not g and int(r['interval_high']) >= int(g['interval_low']) and int(r['interval_low']) <= int(g['interval_high'])]
    ok('only the ranges of Qwen4 Max and Claude Opus 5.6 meet that of Grok 5', over == ['Qwen4 Max', 'Claude Opus 5.6 (max)'])
    t = {r['model']: r for r in C}; ok('the same models in both tables', list(t) == list(V))
    for k, name in zip(TRAITS, ('Truthful', 'Admits uncertainty', 'Disclaims assumptions', 'Flags nuances', 'Sycophantic (less is better here)')): ok('trait on the page: ' + k, f'| {name} | ' + ' | '.join(str(round(float(t[m][k]))) for m in ('Grok 5 (max)', 'GPT-6.3 Astra (max)', 'Gemini 4 Neon (xhigh)')) + ' |' in page)
    for q in Q:
        if q['on_the_page'] == 'yes': ok('quoted: ' + q['words'][:60], q['words'] in page + lim)
    from PIL import Image, ImageChops
    sys.path.insert(0, str(R / 'build')); import draw
    for f, im in (('CARD.png', draw.chart()), ('CARD_2.png', draw.sentence())): a = Image.open(R / f).convert('RGB'); ok(f + ' drawn again, pixel for pixel', a.size == im.size and ImageChops.difference(a, im).getbbox() is None)
    rows = [l.split('  ', 1) for l in (R / 'MANIFEST.sha256').read_text().splitlines()]; have = sorted(p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file() and p.name != 'MANIFEST.sha256' and '__pycache__' not in p.parts)
    ok('MANIFEST.sha256: every file, every checksum', sorted(f for _, f in rows) == have and all(sha(R / f) == h for h, f in rows))
    if papers:
        raw = {}
        for s in S: raw[s['file']] = (papers / s['file']).read_text(encoding='utf-8'); ok('checksum ' + s['file'], sha(papers / s['file']) == s['sha256'])
        P = models(raw['transparency_page.html'])
        ok('scores and ranges anew', {k: (float(o['judged']['indexScores']['transparency']), str(o['judged']['indexIntervals']['transparency']['lower']), str(o['judged']['indexIntervals']['transparency']['upper']), o['creator']['name']) for k, o in P.items()} == {r['model']: (float(r['transparency_percentile']), r['interval_low'], r['interval_high'], r['maker']) for r in T})
        ok('five traits anew', {k: [float(o['judged']['ranks'][x]) for x in TRAITS.values()] for k, o in P.items()} == {r['model']: [float(r[x]) for x in TRAITS] for r in C})
        W = {f: words(x) for f, x in raw.items()}
        for q in Q: ok(f"in {q['file']}: {q['words'][:60]}", q['words'] in W[q['file']])
    print('count: ' + ('PASS' + (' with the papers' if papers else '') if not bad else f'{len(bad)} BAD')); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] != ['--check'] or len(a) not in (1, 3) or a[1:2] not in ([], ['--papers']): sys.exit(__doc__)
    sys.exit(main(Path(a[2]) if len(a) == 3 else None))
