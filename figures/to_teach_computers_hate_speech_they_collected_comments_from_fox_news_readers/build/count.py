"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and reads the table of tweets again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'To teach computers hate speech, they collected Fox News readers'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub(r'\s+', ' ', s.replace('_', ' '))
    return s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')


def pdf(path, *options):
    return subprocess.run(['pdftotext', *options, str(path), '-'], capture_output=True, text=True, check=True).stdout


def check(args):
    Q, F, S, O, C = [draw_card.table(n) for n in ('quotations', 'four_collections', 'searches_for_tweets', 'whole_catalogue', 'what_was_counted')]
    n = {r['what']: int(r['number']) for r in C}
    opened = [r for r in O if r['document opened'] == 'yes']
    side = Counter(r['names a political side'] for r in opened)
    took = Counter(r['political site or forum it took from'] for r in opened)
    need(len(Q) == 17 and len(F) == 4 and len(S) == 13, 'the size of the tables')
    need(len(O) == n['entries in the catalogue'] == 123 and len(opened) == n['entries whose document was opened'], 'the catalogue')
    for k, v in (('entries that name only the right', 'only right'), ('entries that name only the left', 'only left'), ('entries that name both sides', 'both'), ('entries that name no side', 'none')):
        need(side[v] == n[k], k)
    need(sum(v for k, v in took.items() if k.startswith(('Fox News', 'The_Donald'))) == n['entries that took from Fox News or The_Donald'], 'Fox News and The_Donald')
    need(took['Breitbart; The New Yorker tried and dropped'] == n['entries that tried both sides and dropped the left one'] and took['a white supremacist forum'] == n['entries from a white supremacist forum'], 'both sides')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    for r in F:
        need(f"| {r['year']} | {r['where they went']} | {r['how much']} | {r['marked as hateful']} |" in page, 'collection on the page: '+r['number'])
    for r in S:
        need(f"| {r['search']} | {r['offensive %']}% | {r['part']} |" in page, 'search on the page: '+r['search'])
    for r in C:
        need(f"| {r['what']} | {r['number']} |" in page, 'count on the page: '+r['what'])
    known = {clean(r['exact words']) for r in Q}
    for block in re.findall(r'^> (.+)$', page, re.M):
        need(clean(block) in known, 'a passage without its row: '+block[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        pages = {}
        for r in Q:
            key = (r['saved file'], r['place'])
            if key not in pages:
                p = args.papers/key[0]
                if p.suffix == '.html':
                    pages[key] = clean(html.unescape(re.sub('<[^>]+>', ' ', p.read_text(encoding='utf-8'))))
                else:
                    # pdftotext drops a hyphen at the end of a line, in "far-right" too; its -raw mode keeps it
                    k = key[1].split()[-1]
                    pages[key] = clean(pdf(p, '-f', k, '-l', k).replace('-\n', ''))+' || '+clean(pdf(p, '-raw', '-f', k, '-l', k).replace('-\n', '-'))
            w = clean(r['exact words'])
            need(w in pages[key] and w+'zz' not in pages[key], 'not in its document: '+r['name'])
        raw = pdf(args.papers/'olid_N19-1144.pdf', '-raw', '-f', '3', '-l', '3')
        again = re.findall(r'^(.+?) (\d+\.\d)$', raw[raw.index('Keyword Offensive %'):raw.index('Table 2:')], re.M)
        need(again == [(r['search'], r['offensive %']) for r in S], 'the table of tweets, read again')
        cat = html.unescape(re.sub('<[^>]+>', '\n', (args.papers/'hatespeechdata.html').read_text(encoding='utf-8')))
        need(len(re.findall(r'^Link to publication', cat, re.M))-1 == len(O), 'the catalogue, counted again without its empty form')
        flat = clean(cat)
        for r in O:
            need(clean(r['collection'])[:40] in flat, 'not in the catalogue: '+r['collection'])
        print(len(Q), 'quotations,', len(S), 'searches and', len(O), 'entries of the catalogue found again.')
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
        sys.exit('count: FAIL — '+str(exc))
