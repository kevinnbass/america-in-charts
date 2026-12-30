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
TITLE = '# Paramount compared Republicans to the Klan and won two prizes for it\n'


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
    return s[:s.index(' Share this entry')].split(' Media Video for ')[0]


def papers(folder, Q, E, B, N):
    T = {f: text(folder/f) for f in {r['saved file'] for r in Q+E}}
    for r in Q:
        s, w = T[r['saved file']], r['exact words']
        need(w in s and w+'zz' not in s, 'quotation: '+w[:60])
    for r in E:
        s = T[r['saved file']]
        prize = {'Finalist': 'Finalist in ', 'Winner': 'Winner in '}.get(r['prize'], r['prize']+' Honor in ')
        need(f"{r['work']} {prize}{r['category']} " in s and 'Organization Name '+r['entered by'] in s, 'the entry '+r['key'])
        need('From the '+r['awards'].split()[2 if r['key'] == 'forum' else 0]+' Annual' in s, 'the season of '+r['key'])
        for n in N:
            need(body(s).lower().count(n['words'].lower()) == int(n[r['key']]), 'counted again: '+n['words']+' in '+r['key'])
    s, last = body(T[next(r['saved file'] for r in E if r['key'] == 'brand')]), ''
    want = 'Pieces of work:'
    for r in B:
        want += (' '+r['prize'] if r['prize'] != last else '')+f" {r['work']} – {r['category']}"
        last = r['prize']
    need(s.strip() == want, 'the list of the brand of the year')
    print(len(Q), 'quotations and', len(E), 'entries found in their documents; list and words counted again.')


def check(args):
    Q, E, B, N = [draw_card.table(n) for n in ('quotations', 'entries', 'works_of_the_brand_of_the_year', 'words_in_the_seven_entries')]
    keys = [r['key'] for r in E]
    need(len(keys) == 7 and all(sum(int(r[k]) for k in keys) == int(r['together']) for r in N), 'the words add up')
    klan = [r['prize'] for r in B if r['work'] == E[1]['work']]
    need(klan == ['Silver Honor']*2 and f'{len(B)} places' in (ROOT/'README.md').read_text(encoding='utf-8'), 'the Klan video on the list')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    need(all(f'| "{r["exact words"]}" | {r["day"]} |' in page for r in Q), 'the quotations on the page')
    need(all(f"| {r['entered by']} | {r['awards']} | {r['prize']} | {r['category']} |" in page for r in E), 'the entries on the page')
    need(all('| '+' | '.join(r.values())+' |' in page for r in B+N), 'the list and the counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, E, B, N)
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
