"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and every pay figure in its document and counts the words again."""
import argparse
import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
ONLY = 'conservatives only'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(s)))
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2018', "'").strip()


def text(p):
    """the ad without the page around it; the article and the ad on pac.org whole"""
    raw = p.read_text(encoding='utf-8')
    if p.name.startswith('ashby_'):
        return flat(json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S).group(1))['description']), raw
    t = flat(re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', raw))
    if p.name in ('nation.html', 'pac_head_of_external_affairs.txt'):
        return t, raw
    i = t.index('Change.org is searching for a')
    return t[i:t.index('E-verify', i)], raw


def check(args):
    N, Y, Q = [draw_card.table(n) for n in ('nine_ads', 'pay_of_the_four', 'quotations')]
    con, lib = list(N[0])[6:8]
    four = [r['job'] for r in N if r['written for'] == ONLY]
    need(len(N) == 9 and len(four) == 4 and all(('Conservative' in r['job']) == (r['job'] in four) for r in N), 'nine ads, four only about conservatives')
    need([r['job'] for r in N if r['state'] == 'open 2026-12-30'] == [r['job'] for r in N if r['job'] not in four], 'five open ads')
    top = {j: max(int(r['San Francisco and New York'].strip('$').replace(',', '')) for r in Y if r['job'] == j) for j in four}
    need([f'${top[j]:,}' for j in four] == [r['highest pay a year in the ad'] for r in N if r['job'] in four] == ['$230,000', '$230,000', '$276,000', '$186,000'], 'the highest pay')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# $230,000 a year for a "Director of Conservative Content"\n') and len(alt) < 1000, 'headline or ALT')
    for r in N:
        need(f"]({r['address']}) | {r['posted']} | {r['state']} | {r['highest pay a year in the ad']} | {r['written for']} | {r[con]} | {r[lib]} |" in page, 'the ad on the page: '+r['job'])
    for r in Y:
        need('| '+' | '.join(list(r.values())[:5])+' |' in page, 'the pay on the page: '+r['job'])
    for r in Q:
        if r['what'] in ('what for', 'trust', 'influence', 'influencers', 'media', 'people', 'Italy', 'open platform', 'same job, other title', '2012'):
            need(r['exact words'] in page, 'quotation on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {f: text(args.papers/f) for f in {r['document'] for r in N} | {r['file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in T[r['file']][0] and r['exact words']+'zz' not in T[r['file']][0], 'quotation: '+r['exact words'][:60])
        for r in N:
            t, raw = T[r['document']]
            need(len(re.findall(r'\bconservatives?\b', t, re.I)) == int(r[con]) and len(re.findall(r'\b(?:liberals?|progressives?|left)\b', t, re.I)) == int(r[lib]), 'words counted again: '+r['job'])
            need(r['highest pay a year in the ad'] in t.replace('€ ', '€'), 'pay: '+r['job'])
            need(not r['posted'].startswith('20') or f'"datePosted":"{r["posted"]}' in raw.replace('": "', '":"'), 'day: '+r['job'])
        for r in Y:
            need(re.search(r'.{0,200}?'.join(re.escape(v) for v in list(r.values())[2:5]), T[r['document']][0]), 'pay by place: '+r['job'])
        print(len(Q), 'quotations and', len(Y), 'rows of pay found, words counted again in', len(N), 'ads.')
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
