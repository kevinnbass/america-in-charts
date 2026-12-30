"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, counts again and cuts the crops again."""
import argparse
import csv
import hashlib
import re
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


def clean(s):
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+', ' ', s)


def same(a, b):
    return a.size == b.size and ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox() is None


def check(args):
    Q, N, LOSE, CAL, C = [draw_card.table(n) for n in ('quotations', 'counted', 'what_a_book_loses', 'calendar', 'crops')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Amazon had a "do not promote" class called "Transgender Youth"\n\n![') and len(alt) < 1000, 'headline or ALT')
    n = {r['what']: int(r['number']) for r in N}
    need(list(n.values()) == [69, 7, 0, 0, 3, 9, 43, 4], 'the counts')
    for k, v in n.items():
        need(f'| {k} | {v} |' in page, 'count on the page: '+k)
    items = next(r['exact words'] for r in Q if r['exact words'].startswith('This measure'))
    need(len(LOSE) == 9 and all(r['words of the notes'] in items for r in LOSE), 'what a book loses')
    three = [r['exact words'] for r in Q if 'Transgender Youth' in r['exact words']]
    need(len(three) == 1 and len(re.search(r'\((.*?)\)', three[0])[1].split(', ')) == 3, 'three classes')
    need([r['when'] for r in CAL] == ['June 2020', 'February 2021', 'March 8, 2021', 'March 11, 2021'], 'the calendar')
    need(all(r['exact words'] in page for r in Q), 'a quotation is missing on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {k: clean((args.papers/k).read_text(encoding='utf-8')) for k in {r['file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in T[r['file']] and r['exact words']+'zz' not in T[r['file']], 'quotation: '+r['exact words'][:60])
        P = [clean(p).lower() for p in (args.papers/'house_report_text.txt').read_text(encoding='utf-8').split('\f')[:91]]
        again = [sum(any(w in p for w in ws) for p in P) for ws in (('vaccin', 'anti-vax'), ('do not promote',), ('transgender',), ('racially sensitive',))]
        need(again == list(n.values())[:4], 'counted again: '+str(again))
        for r in C:
            with Image.open(args.papers/r['page']) as z, Image.open(ROOT/'build/crops'/r['crop']) as c:
                need(same(z.convert('RGB').crop([int(r[k]) for k in ('left', 'top', 'right', 'bottom')]), c), 'crop '+r['crop'])
        print(len(Q), 'quotations found, 91 pages counted again,', len(C), 'crops cut again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(same(saved, im), 'Image differs: '+name)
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
    except (ValueError, KeyError, OSError, StopIteration) as exc:
        sys.exit('count: FAIL: '+str(exc))
