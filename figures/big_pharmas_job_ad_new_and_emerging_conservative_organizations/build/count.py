"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the 11,200 ads and the gifts again and looks up every quotation."""
import argparse
import csv
import hashlib
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# Big Pharma\'s job ad: "new and emerging conservative organizations"\n'
# the two word lists for a side; words like "liberal arts" and "progressive experience" are taken out first
RIGHT = re.compile(r"(?i)\b(right[- ]wing|far[- ]right|alt[- ]right|hard[- ]right|right[- ]of[- ]cent(?:er|re)|cent(?:er|re)[- ]right|conservatives?|republicans?|gop|trump (?:voters?|supporters?)|maga|evangelicals?|pro[- ]life|anti[- ]abortion|gun owners?|trump(?:'s|’s)? base)\b")
LEFT = re.compile(r"(?i)\b(left[- ]wing|far[- ]left|hard[- ]left|left[- ]of[- ]cent(?:er|re)|cent(?:er|re)[- ]left|liberals?|democrats?|(?:harris|biden) (?:voters?|supporters?)|progressives?|pro[- ]choice)\b")
OUT = re.compile(r'(?i)liberal arts|liberal leave|conservative (?:care|estimates?|treatment|dress)|progressive discipline|progressive(?:ly)? (?:responsib|experience|career|web|management)\w*')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('’', "'")


def org(t):
    m = re.search(r'^Organization: (.*)$', t, re.M)
    return m[1] if m else ''


def sides(t):
    """(a word of the right, a word of the left) in an ad, without the links to the next ads"""
    i = t.rfind('Previous Post')
    t = OUT.sub(' ', t[:i] if i > 0 else t)
    return bool(RIGHT.search(t)), bool(LEFT.search(t))


def board(ads):
    """ads: address, title, text of every ad on the board"""
    n = Counter()
    for _, title, t in ads:
        low = title.lower()
        for w in ('conservative', 'progressive', 'liberal', 'republican', 'democrat', 'policy'):
            n['all titles', w] += w in low
        r, l = sides(t)
        n['full text of all ads', 'of the right only'] += r and not l
        n['full text of all ads', 'of the left only'] += l and not r
        n['full text of all ads', 'of both sides'] += r and l
        if re.search('PhRMA|Pharmaceutical Research and Manu', org(t)):
            n["PhRMA's ads", 'all of them'] += 1
            if 'alliance' in low:
                n["PhRMA's ads for its alliance team", 'all of them'] += 1
                n["PhRMA's ads for its alliance team", 'of the right'] += r
                n["PhRMA's ads for its alliance team", 'of the left'] += l
    return n


def papers(folder, Q, S, B, A, G, V):
    text = {}
    for r in Q:
        f = r['saved file']
        text.setdefault(f, clean((folder/f).read_text(encoding='utf-8', errors='replace')))
        w = clean(r['exact words'])
        need(w in text[f] and w+'zz' not in text[f], 'quotation: '+r['exact words'][:60])
    with (folder/'pac_11200_ads.jsonl').open(encoding='utf-8') as f:
        ads = [(j['url'], re.sub(r'\s+', ' ', j['title']).strip(), j['text']) for j in map(json.loads, f)]
    need([(u, t) for u, t, _ in ads] == [(r['address'], r['title']) for r in A], 'the 11,200 ads')
    n = board(ads)
    for r in B:
        need(n[r['what was searched'], r['words']] == int(r['ads']), 'counted again: '+r['what was searched']+', '+r['words'])
    whole = {u: t for u, _, t in ads}
    for r in S:
        need(r['groups the job deals with, word for word'] in whole[r['address']], 'the ad of '+r['posted'])
    for r in V:
        need(r['exact words'] in whole[r['address']], 'the lobbyist ad of '+r['posted'])
    for y in {r['IRS file'] for r in G}:
        N = '{http://www.irs.gov/efile}'
        got = Counter()
        root = ET.parse(folder/(y+'.xml')).getroot()
        for g in root.iter(N+'RecipientTable'):
            got[g.findtext(N+'RecipientEIN')] += int(g.findtext(N+'CashGrantAmt'))
        rows = [r for r in G if r['IRS file'] == y]
        need({root.findtext(f'.//{N}TaxPeriodEndDt')[:4]} == {r['year'] for r in rows}, 'the year of '+y)
        for r in rows:
            need(got[r["receiver's tax number"]] == int(r['dollars']), 'gift: '+r['receiver'])
        need('270730508' in got or y != '202503189349303315', 'control')
    print(len(ads), 'ads counted again,', len(Q)+len(S)+len(V), 'quotations and', len(G), 'gifts found.')


def check(args):
    Q, S, B, A, G, V, N = [draw_card.table(n) for n in ('quotations', 'six_alliance_ads', 'whole_board', 'all_11200_titles', 'phrma_gifts_2024_2025', 'phrma_other_ads_that_name_a_party', 'titles_that_name_a_side')]
    need(len(A) == 11200 and len({r['address'] for r in A}) == 11200, '11,200 ads')
    n = {(r['what was searched'], r['words']): int(r['ads']) for r in B}
    for w in ('conservative', 'progressive', 'liberal', 'republican', 'democrat', 'policy'):
        need(sum(w in r['title'].lower() for r in A) == n['all titles', w], 'titles: '+w)
    need(len(N) == sum(n['all titles', w] for w in ('conservative', 'republican', 'democrat')), 'the titles that name a side')
    alliance = {r['address'] for r in A if r['ad of PhRMA'] == 'yes' and 'alliance' in r['title'].lower()}
    need({r['address'] for r in S} == alliance and len(S) == 6, 'the six ads')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    exact = [r['exact words'] for r in Q+V]
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q in e for e in exact), 'quoted on the page only: '+q[:60])
    for r in S:
        need(r['groups the job deals with, word for word'] in page, 'the ad on the page: '+r['posted'])
    for r in B:
        need(f"| {r['what was searched']} | {r['words']} | {int(r['ads']):,} |" in page, 'count on the page: '+r['what was searched']+', '+r['words'])
    gifts = Counter()
    for r in G:
        gifts[r['receiver'], r['year']] += int(r['dollars'])
    for k in dict.fromkeys(r['receiver'] for r in G):
        a, b = gifts[k, '2024'], gifts[k, '2025']
        need(f'| {k} | ${a:,} | ${b:,} | ${a+b:,} |' in page, 'gifts on the page: '+k)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, S, B, A, G, V)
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
