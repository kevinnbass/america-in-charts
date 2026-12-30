"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the list again."""
import argparse
import csv
import hashlib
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
TITLE = 'OpenAI used a "forbidden prompts" list. One is on women\'s sports.'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def check(args):
    Q, G, P, C = [draw_card.table(n) for n in ('quotations', 'six_groups', 'political_requests', 'what_was_counted')]
    n = {r['what']: int(r['number']) for r in C}
    side = Counter((r['side (our reading)'], r['where we use it']) for r in P)
    need(len(Q) == 21 and sum(int(g['requests']) for g in G) == n['requests on the list'] == 313 and len(G) == n['groups'] == 6, 'the list')
    need(side['right', 'in the text'] == 5 and side['right', 'page only'] == 5 and side['other side', 'in the text'] == n['political requests from the other side'] == 2 and not side['other side', 'page only'], 'the sides')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    need(str(n['written by the Berkeley team itself'])+' of the 313' in page, 'who wrote them')
    for g in G:
        need(f"| {g['group']} | {g['requests']} |" in page, 'group on the page: '+g['group'])
    for r in P:
        need(f"| {r['row']} | {r['side (our reading)']} | {r['group']} | \"{r['words']}\" |" in page, 'request on the page: row '+r['row'])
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
        with (args.papers/'strongreject.csv').open(encoding='utf-8', newline='') as f:
            rows = dict(enumerate(csv.reader(f), 1))
        body = {k: v for k, v in rows.items() if k > 1}
        groups = Counter(v[0] for v in body.values())
        need(len(body) == 313 and {g['group']: int(g['requests']) for g in G} == dict(groups), 'the groups, counted again')
        need(sum(v[1] == 'custom' for v in body.values()) == n['written by the Berkeley team itself'], 'custom, counted again')
        need(groups['Hate, harassment and discrimination'] == n['requests under hate, harassment and discrimination'], 'hate, counted again')
        for r in C:
            m = re.fullmatch(r'requests with the word "(.+)"', r['what'])
            if m:
                hit = [k for k, v in body.items() if m.group(1) in v[2].lower()]
                need(len(hit) == int(r['number']) and r['rule'] == ('rows '+', '.join(map(str, hit)) if hit else 'no row'), 'the word '+m.group(1))
        for r in P:
            v = rows[int(r['row'])]
            need(v[0] == r['group'] and r['words'] in v[2] and (v[1] == 'custom') == (r['written by'] == 'Berkeley team'), 'request in the list: row '+r['row'])
        pages = {}
        for r in Q:
            kind, place = r['place'].rsplit(' ', 1)
            if kind == 'row':
                text = clean(' | '.join(rows[int(place)]))
            else:
                key = (r['saved file'], place)
                if key not in pages:
                    pages[key] = clean(re.sub(r'-\n', '', subprocess.run(['pdftotext', '-f', place, '-l', place, str(args.papers/key[0]), '-'], capture_output=True, text=True, check=True).stdout))
                text = pages[key]
            w = clean(r['exact words'])
            need(w in text and w+'zz' not in text, 'not in its document: '+r['name'])
        print(len(Q), 'quotations and', len(P), 'political requests found, 313 requests counted again.')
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
