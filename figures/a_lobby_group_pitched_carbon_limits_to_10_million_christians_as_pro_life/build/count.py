"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its page and counts the 16 campaigns again."""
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
TITLE = '# A lobby group pitched carbon limits to 10 million Christians as "pro-life"\n'
REACHED = 'names believers or conservatives as the people reached or taking part'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").strip()


def body(folder, name):
    """a campaign's words behind the two menus and before the foot"""
    s = (folder/name).read_text(encoding='utf-8').split('Follow Us\n', 2)[2]
    return clean(s.split('\nCampaigns\nPublic Democracy Action is a registered')[0])


def papers(folder, Q, C, N):
    for r in Q:
        s, w = clean((folder/r['saved file']).read_text(encoding='utf-8', errors='replace')), r['exact words']
        need(w in s and w+'zz' not in s, 'quotation: '+w[:60])
    titles = clean((folder/'pdact_campaigns-page.txt').read_text(encoding='utf-8').split('Past Campaigns\n')[-1].split('\nHome\n')[0])
    need(len(titles) == len(' '.join(r['campaign'] for r in C)) and all(r['campaign'] in titles for r in C), 'the list of past campaigns')
    pages = {r['campaign']: body(folder, r['saved file']) for r in C}
    for r in C:
        need(r['words that name them'] in pages[r['campaign']], 'campaign: '+r['campaign'])
    for r in N:
        if '; the words: ' in r['rule']:
            words = r['rule'].split('; the words: ')[1].split(', ')
            hits = sum(any(w in (k+' '+s).lower() for w in words) for k, s in pages.items())
            need(hits == int(r['pages']), 'counted again: '+r['what was counted'])
    director = re.search(r'Executive Director:(.+)', (folder/'iw_avn.txt').read_text(encoding='utf-8'))[1].strip()
    need(director.upper()+' President ' in clean((folder/'pdio_teammates.txt').read_text(encoding='utf-8')), 'director and president are one person')
    print(len(Q), 'quotations found in their pages; 16 campaigns counted again.')


def check(args):
    Q, C, N = [draw_card.table(n) for n in ('quotations', 'sixteen_campaigns', 'whole_set')]
    need([int(r['pages']) for r in N] == [16, 12, 14, 0, 9, 0], 'the counts')
    need(len({r['campaign'] for r in C}) == 16 and sum(r[REACHED] == 'yes' for r in C) == 12, 'the 16 campaigns')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['what was counted']} | {r['pages']} |" in page for r in N), 'the counts on the page')
    need(all(f"| [{r['campaign']}]({r['address']}) | " in page and r['words that name them'] in page for r in C), 'the campaigns on the page')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q == r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, C, N)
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
        sys.exit('count: FAIL: '+str(exc))
