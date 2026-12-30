"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the whole list again and looks up every quotation."""
import argparse
import csv
import gzip
import hashlib
import html
import io
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
LIST, POL = 'data_marketplace_public_segments_pricing_05212021.csv', 'Lifestyle > Political > '


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def clean(s):
    s = html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)))
    s = re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r' ([,.;])', r'\1', s)


def paper(folder, name):
    p = folder/name
    if name == LIST and not p.is_file():
        return gzip.decompress((folder/'xandr_651463_segments.csv.gz').read_bytes())
    return p.read_bytes()


def check(args):
    N, M, C, Q = [draw_card.table(n) for n in ('politics_shelf_43_names', 'political_media_names', 'words_counted_in_the_whole_list', 'quotations')]
    need(len(N) == 43 and sum(int(r['rows']) for r in N) == 89, '43 names, 89 rows')
    n = {r['words']: int(r['names that have them, whole file']) for r in C}
    need((n['all names in the file'], n['radical left'], n['left wing radical'], n['liberals & conspiracies']) == (651463, 2, 0, 0), 'the words')
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# An ad list on a Microsoft website had "Right Wing Radicals"\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['name on the shelf'] in page for r in N) and all(r['name on the media shelf'] in page for r in M), 'names on the page')
    for r in C:
        need(f"| {r['words']} | {int(r['names that have them, whole file']):,} | {int(r['of these by Dstillery']):,} | {r['of these on its politics shelf']} |" in page, 'count on the page: '+r['words'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest((ROOT/r['address']).read_bytes()) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(paper(args.papers, r['file'])) == r['sha256'], r['file'])
    if args.papers:
        R = list(csv.reader(io.StringIO(paper(args.papers, LIST).decode('utf-8'), newline='')))[1:]
        by = {r[2]: r for r in R}
        need(len(R) == len(by) == 651463 and len({r[0] for r in R}) == 93, 'the list')
        D = [r for r in R if r[0] == 'Dstillery']
        shelf = {}
        for r in D:
            if r[3].startswith(POL):
                shelf.setdefault(re.sub(r'( - Extreme Confidence| - Extended Scale)? \(Dstillery\)$', '', r[3][len(POL):]), set()).add(r[2])
        need(shelf == {r['name on the shelf']: set(r['segment ids, with the add-ons Extreme Confidence and Extended Scale'].split(', ')) for r in N}, 'the shelf, counted again')
        for r in M:
            need(by[r['segment id']][3] == r['full name in the file'], r['name on the media shelf'])
        low = [x[3].lower() for x in R]
        joined = [s.replace(' ', '').replace('-', '').replace('_', '') for s in low]
        for r in C[:-1]:
            # second way: one word is looked for in the name as it is, several words in the name without spaces, hyphens and underscores
            z = r['words'].replace(' ', '')
            k = sum(z in s and not (z == 'liberal' and 'liberale' in s) for s in (joined if ' ' in r['words'] else low))
            need(k == int(r['names that have them, whole file']), 'counted again: '+r['words'])
        docs = {}
        for r in Q:
            if r['saved file'] == LIST:
                i = r['document and place'].split()[-1]
                need(by[i][3] == r['exact words'] and by[i][0] == r['who says it'], r['exact words'])
            else:
                f = r['saved file']
                docs[f] = docs.get(f) or clean(paper(args.papers, f).decode('utf-8', 'replace'))
                need(clean(r['exact words']) in docs[f] and clean(r['exact words'])+'zz' not in docs[f], 'not in its document: '+r['exact words'])
        print(f'{len(R):,} names counted again,', len(Q), 'quotations found.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest((ROOT/k).read_bytes()) == a, k)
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
