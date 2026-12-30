"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the words again in the 51 pages and looks up every quotation."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
RIGHT = r'conservatives?(?: republicans?)?|republicans?|gop|right[- ]wing|right[- ]of[- ]center'
LEFT = r'democrats?|democratic|liberals?|progressives?|left[- ]wing|leftists?|left[- ]of[- ]center'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = '\n'.join(k for k in s.splitlines() if k.strip() not in ('O', 'E', 'H', 'C'))
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'")


def check(args):
    P, Q, N = [draw_card.table(n) for n in ('the_51_pages', 'quotations', 'words_counted')]
    need(sorted(int(r['printed page']) for r in P) == list(range(126, 177)), '51 pages')
    named = {int(r['printed page']) for r in P if r['places that name conservatives or Republicans'] == '1'}
    need(named == {134, 138, 140, 154} and not any(int(r['places that name Democrats, liberals or progressives']) for r in P), 'the four places')
    need([int(r['places']) for r in N] == [4, 0, 0, 0, 0, 113], 'the words')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Facebook to the government, 2021: "Conservative Republicans – how to reach them"\n') and len(alt) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q), 'the quotations on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        s = subprocess.run(['pdftotext', '-f', '127', '-l', '177', '-layout', str(args.papers/'cic_app.pdf'), '-'], check=True, capture_output=True, text=True, encoding='utf-8').stdout
        T = {126+i: clean(k) for i, k in enumerate(s.split('\f')[:51])}
        eye = {int(r['printed page']) for r in P if r['how it was read'].startswith('picture')}
        need({p for p, k in T.items() if len(k) < 20} == eye and len(eye) == 8, 'the eight pictures')
        right, left = [{p: len(re.findall(r'\b(?:'+w+r')\b', k, re.I)) for p, k in T.items()} for w in (RIGHT, LEFT)]
        need({p: n for p, n in right.items() if n} == dict.fromkeys(named, 1), 'right, counted again')
        need(not sum(left.values()), 'left, counted again')
        need(sum(len(re.findall('vaccin', k, re.I)) for k in T.values()) == 113, 'the control word')
        by_eye = 0
        for r in Q:
            p = int(r['printed page'])
            if p in eye:
                need(r['how it was read'].startswith('picture'), 'how it was read')
                by_eye += 1
                continue
            need(r['exact words'] in T[p] and r['exact words']+'zz' not in T[p], 'not on page '+str(p)+': '+r['exact words'][:60])
        print('51 pages counted again,', len(Q)-by_eye, 'quotations found by the program;', by_eye, 'stand on picture pages and were read by eye.')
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
