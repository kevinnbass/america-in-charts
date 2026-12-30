"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the gift lines again."""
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
RIGHT = {'conservative', 'conservatives', 'republican', 'republicans', 'evangelical', 'evangelicals'}
LEFT = {'liberal', 'liberals', 'democrat', 'democrats', 'progressive', 'progressives'}
BLACK = {'black', 'hispanic', 'hispanics', 'latino', 'latinos', 'latina', 'latinas', 'latinx', 'latinxs', 'latine', 'latines'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(s))


def check(args):
    Q, C = [draw_card.table(n) for n in ('quotations', 'what_was_counted')]
    G, N = {r['what']: r for r in Q}, {r['what']: r['count'] for r in C}
    need(len(Q) == len(G) == 19 and len(C) == 5, 'rows')
    need((N['gift lines that name a vaccine'], N['of these, naming the right'], N['of these, naming the left']) == ('10,838', '1', '0'), 'the counts')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The Ad Council went after conservatives through church and country music\n\n![') and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['who wrote it']} | \"{r['exact words']}\" | [{r['document']}]({r['address']}), {r['place']} | {r['day written, filed or opened']} |" in page for r in Q), 'the quotations on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in page for r in C), 'the counts on the page')
    need(set(re.findall(r'\$[\d.,]*\d(?: million)?', page+limits+alt)) == {'$20,000', '$52 million'}, 'a sum in words')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t'))
    files = {}
    for r in S:
        files.setdefault(r['document'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = flat((args.papers/files[r['document']]).read_text(encoding='utf-8-sig'))
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        s = (args.papers/files[G['the $20,000']['document']]).read_text(encoding='utf-8-sig')
        gifts = re.findall(r'<GrantOrContributionPdDurYrGrp>(.*?)</GrantOrContributionPdDurYrGrp>', s, re.S)
        hit = [i for i, x in enumerate(gifts, 1) if G['the $20,000']['exact words'] in x and 'REDEEMING BABEL' in x and '<Amt>20000</Amt>' in x]
        need(len(hit) == 1 and G['the $20,000']['place'] == f'gifts paid, line {hit[0]} of {len(gifts)}', 'the gift')
        with (args.papers/'gift_lines_with_vaccin_20261230.tsv').open(encoding='utf-8', newline='') as f:
            V = [r['purpose'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)]
        need(all('vaccin' in v.lower() for v in V) and len(V) == int(N['gift lines that name a vaccine'].replace(',', '')), 'the gift lines')
        W = [set(re.findall(r'\w+', v.lower())) for v in V]
        near = [re.sub(r'[\s-]+', ' ', v.lower()) for v in V]
        n = [sum(bool(k & x) or z in v for x, v in zip(W, near)) for k, z in ((RIGHT, 'right wing'), (LEFT, 'left wing'), (BLACK, '\0'), ({'rural'}, '\0'))]
        need([str(x) for x in n] == [r['count'] for r in C[1:]], f'counted again: {n}')
        print(len(Q), 'quotations found, the gift found,', f'{len(V):,}', 'gift lines counted again.')
    for link in re.findall(r'\]\((?!<?https:)([^)#]+)[^)]*\)', page+limits):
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
