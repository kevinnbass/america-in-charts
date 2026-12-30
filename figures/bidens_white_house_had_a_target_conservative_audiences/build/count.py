"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document."""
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
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2013', '-')


def check(args):
    Q, C, N, G = [draw_card.table(n) for n in ('quotations', 'care_ad_rounds', 'youtubes_nine_commentators', 'political_groups_in_the_appendix')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Biden\'s White House had a target: "conservative audiences"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(len(Q) == 15 and all(r['exact words'] in page for r in Q), 'the quotations on the page')
    need([len(r['states'].split(', ')) for r in C] == [14, 12, 12] and len(N) == 9, 'states or names')
    need(all(r[k] in page for r in C for k in ('states', 'people reached', 'free ads from Facebook', 'faces')), 'the rounds on the page')
    n = [sum(r['side'] == s and r['named as'] == k for r in G) for s in ('right', 'left') for k in ('people to reach', 'voices to work with')]
    need(len(G) == 20 and n == [5, 0, 0, 2], 'who is named as what')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], 'changed: '+r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], 'changed: '+r['file'])
    if args.papers:
        T = {k: clean((args.papers/k).read_text(encoding='utf-8')) for k in ('pages_read_by_eye.txt', 'appendix_text_pages.txt', 'care_july.txt', 'care_faith.txt', 'care_veterans.txt')}
        for r in Q:
            s = clean(r['exact words'])
            need(s in T[r['saved file']] and s+'zz' not in T[r['saved file']], r['exact words'][:60])
        for r in C:
            k = 'care_july.txt' if r['round'] == 'summer round' else 'care_veterans.txt'
            need(clean(r["who the ads were for, in CARE's words"]) in T[k], r['round'])
        for x in ('seven decorated Veterans', 'launched September 2 and ran through October 4, 2021', 'November 1 - 23, 2021'):
            need(x in T['care_veterans.txt'], x)
        need('(ID, MT, ND, SD, KY, MO, WV, AR, TN, OK, LA, MS, AL, GA)' in T['care_july.txt'], 'the 14 states')
        need(all(x in T['care_veterans.txt'] for r in C[1:] for x in r['states'].split(', ')), 'the 12 states')
        need(all(r['name on the list'] in T['pages_read_by_eye.txt'] for r in N), 'the nine names')
        for r in G:
            if r['text or picture page'] == 'text':
                need(clean(r['words']) in T['appendix_text_pages.txt'], r['words'])
        print(len(Q), 'quotations found in their documents.')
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
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
