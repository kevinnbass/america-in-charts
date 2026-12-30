"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(s):
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u2013', '-')
    return re.sub(r'\s+', ' ', s).replace('misleading con tent', 'misleading content')


def pages(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
        return [norm(x) for x in s.split('\f')[:-1]]
    return [norm(html.unescape(re.sub(r'<[^>]+>', '', p.read_text(encoding='utf-8', errors='replace'))))]


def check(args):
    Q, N, C = [draw_card.table(n) for n in ('quotations', 'words_counted', 'no_ads_list')]
    need(len(Q) == 29 and len(N) == 24 and [r['row'] for r in C] == [str(i) for i in range(1, 13)], 'the tables')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The world\'s largest ad buyer on Breitbart: "we hated their ideology"\n\n![') and len(alt) < 1100, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q if r['in the post'] != 'no'), 'a quotation is missing on the page')
    need(all(f"| {r['word']} | " in page and f"| {r['times']} | {r['what the places are']} |" in page for r in N), 'a count is missing on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    need(len(S) == 8, 'sources.tsv')
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['file']: pages(args.papers/r['file']) for r in S if not r['address'].startswith('tables/')}
        for r in Q:
            t, w, at = T[r['saved file']], norm(r['exact words']), re.match(r'\d+', r['page or place'])
            text = t[int(at[0])-1] if at else t[0]
            need(w in text and w+'zz' not in text, 'not on its page: '+r['exact words'][:60])
        doc = {r['document']: r['saved file'] for r in Q}
        for r in N:
            t = T[doc[r['document']]]
            hits = [i+1 for i, x in enumerate(t) for _ in re.finditer(r'(?i)(?<![A-Za-z])'+re.escape(r['word']), x)]
            need((len(t), sum(len(x.split()) < 15 for x in t), len(hits)) == tuple(int(r[k]) for k in ('pages', 'pages with fewer than 15 readable words', 'times')), 'counted again: '+r['word'])
            need(r['on pages'] in ('many', '-', ', '.join(map(str, sorted(set(hits))))), 'pages: '+r['word'])
        need(all(int(r['times']) > 100 for r in N if r['word'] == 'brand'), 'the control')
        print(len(Q), 'quotations found on their pages,', len(N), 'counts made again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
