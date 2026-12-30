"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and makes the counts again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# Popeyes counted on critics of Chick-fil-A\'s "conservative stances" and won gold\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def body(s):
    s = s[s.index('From the '):]
    s = s[s.index(' Objectives ')+12:]
    return s[:s.index(' Media Video for Popeyes')].strip()


def counted(s, what):
    if what == 'all words of the entry':
        return len(s.split())
    if what == 'words of the sentence on the stances':
        return len(re.search(r'[^.]*we also knew Chick[^.]*\.', s)[0].split())
    return s.lower().count(what.lower())


def papers(folder, Q, E, V, N):
    T = {f: text(folder/f) for f in {r['saved file'] for r in Q+E}}
    for r in Q:
        need(r['exact words'] in T[r['saved file']], 'quotation: '+r['exact words'][:60])
    for r in E:
        s, c = T[r['saved file']], r['category']
        prize = {'Winner': f'Winner in {c}', 'Gold': f'Gold Honor in {c}', 'Gold and Audience Honor': f'Gold Honor in {c} Audience Honor in {c}'}[r['prize']]
        need(f"{r['work']} {prize} " in s and 'Organization Name '+r['entered by'] in s, 'the entry '+r['key'])
        need(f"From the {r['awards'].split()[0]} Annual" in s, 'the season of '+r['key'])
        for n in N:
            need(counted(body(s), n['what is counted']) == int(n[c]), 'counted again: '+n['what is counted']+' in '+c)
    print(len(Q), 'quotations and', len(E), 'entries found in their documents; the words counted again.')


def check(args):
    Q, E, V, N = [draw_card.table(n) for n in ('quotations', 'entries', 'visits', 'words_in_the_three_entries')]
    words = {r['key']: r['exact words'] for r in Q}
    for r in V:
        n = int(r['change in visits, percent'])
        say = {'Popeyes': f'to Popeyes increased by {n} percent', 'Chick-fil-A': f'Chick-fil-A increased by just {n} percent', 'Wendy’s': f'Wendy’s fell by about {-n} percent'}[r['chain']]
        need(say in words[r['key of the quotation']], 'the visits: '+r['chain'])
    need(len(V) == 3, 'three chains')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    need(all(f'| "{r["exact words"]}" | {r["day"]} |' in page for r in Q), 'the quotations on the page')
    need(all(f"| {r['entered by']} | {r['awards']} | {r['prize']} | {r['category']} |" in page for r in E), 'the entries on the page')
    need(all('| '+' | '.join(r.values())+' |' in page for r in N) and all(f"| {r['chain']} | {r['change in visits, percent']} |" in page for r in V), 'the counts and visits on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, E, V, N)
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
