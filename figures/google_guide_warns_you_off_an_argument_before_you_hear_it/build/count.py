"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every passage in the guide and counts the words again (needs pdftotext)."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def bare(s):
    """no spaces (the big type of the PDF has none between words), straight quotation marks"""
    return re.sub(r'\s', '', s).translate(str.maketrans('’‘“”', "''\"\""))


def papers(pdf, Q, B):
    for mode in ('-raw', '-layout'):
        P = [bare(x) for x in subprocess.run(['pdftotext', mode, str(pdf), '-'], capture_output=True, text=True, check=True).stdout.split('\f')][:36]
        need(len(P) == 36, '36 pages')
        if mode == '-raw':
            for r in Q:
                s = bare(r['exact words'])
                need(s in P[int(r['page'])-1] and s+'zz' not in P[int(r['page'])-1], 'passage: '+r['exact words'][:60])
        for r in B:
            c = [x.lower().count(bare(r['letters']).lower()) for x in P]
            need(sum(c) == int(r['times']), 'counted again: '+r['letters'])
            if mode == '-raw':
                need((', '.join(str(i+1) for i, n in enumerate(c) if n) or 'none') == r['pages'], 'pages: '+r['letters'])
    print(len(Q), 'passages found,', len(B), 'words counted again in two ways.')


def check(args):
    Q, B = draw_card.table('passages'), draw_card.table('whole_guide_counts')
    need(len(Q) == 20 and len(B) == 12, 'tables')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Google's guide warns you off an argument before you hear it\n") and len(alt) < 1000, 'headline or ALT')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q == r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    for r in B:
        need('| '+' | '.join((r['letters'], r['times'], r['pages']))+' |' in page, 'count on the page: '+r['letters'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
                papers(args.papers/r['file'], Q, B)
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
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
