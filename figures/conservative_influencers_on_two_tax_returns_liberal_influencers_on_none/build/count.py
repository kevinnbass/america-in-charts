"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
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
# where a payment to somebody stands in a return: the group of fields, and the field with the dollars
GROUPS = (('RecipientTable', 'CashGrantAmt'), ('GrantOrContributionPdDurYrGrp', 'Amt'), ('ContractorCompensationGrp', 'CompensationAmt'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))


def paid(s):
    """every payment in one return: its words and its dollars"""
    for g, field in GROUPS:
        for m in re.finditer(f'<{g}>(.*?)</{g}>', s, re.S):
            v = re.search(f'<{field}>(\\d+)<', m[1])
            yield flat(m[1]), int(v[1]) if v else 0


def check(args):
    Q, C, E = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'every_gift_line_with_influencer')]
    N = {r['what']: r['count'] for r in C}
    G = [r for r in Q if r['what'].startswith('the gift of')]
    need([r['paid'] for r in G] == ['$500,000', '$250,000'] and G[0]['exact words'] == G[1]['exact words'], 'the two gifts')
    say = lambda rx: sum(bool(re.search(rx, r['words around it'], re.I)) for r in E)
    need(len(E) == 223 == int(N['influencer or influencers']) == say('influencer') and int(N['influencers']) == 175, 'the lines with the word')
    need([int(N[k+' influencers']) for k in ('conservative', 'liberal', 'progressive', 'Democratic', 'Republican')] == [2, 0, 0, 0, 0], 'the sides')
    need([say(k+' influencer') for k in ('conservative', 'liberal', 'progressive', 'democratic', 'republican')] == [2, 0, 0, 0, 0], 'the sides, counted in the lines')
    side = [r['side, by the looser rule'] for r in E]
    need([side.count(k) for k in ('right', 'left')] == [int(N[k+', by the looser rule']) for k in ('right', 'left')] == [3, 2], 'the looser rule')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# "Conservative influencers": on two tax returns. "Liberal influencers": on none.\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    for r in Q:
        need(any(f"| {r['year']} | {r['paid'] or '–'} | \"{r['exact words']}\" |" in x and r['address'] in x for x in lines), 'row on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    need('paid a group called Secure Democracy $500,000 in 2021 and $250,000 in 2022.' in page and 'together: $1,285,162.' in page and 'The $750,000 was for five' in page, 'the sums on the page')
    need(sum(int(r['paid'].strip('$').replace(',', '')) for r in Q if r['what'].startswith('polling firm')) == 1285162, 'the polling firms')
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            files.setdefault(r['address'], r['file'])
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = (args.papers/files[r['address']]).read_text(encoding='utf-8-sig')
            w = r['exact words']
            need(w in flat(s) and w+'zz' not in flat(s), 'quotation: '+w[:60])
            need(r['year'] == re.search(r'<TaxYr>(\d+)<', s)[1], 'year: '+r['what'])
            if r['paid']:
                hit = [v for t, v in paid(s) if w in t and re.sub(r'\W', '', r['who got the money']).lower() in re.sub(r'\W', '', t).lower()]
                need(int(r['paid'].strip('$').replace(',', '')) in hit, 'paid: '+r['what'])
        with (args.papers/'influencer_lines_counted_again_20261230.csv').open(encoding='utf-8', newline='') as f:
            raw = list(csv.DictReader(f))
        again = lambda rx: str(sum(bool(re.search(rx, r['grant_purpose'], re.I)) for r in raw))
        need([(r['object_id'], r['grant_amount']) for r in raw] == [(r['number of the return'], r['dollars']) for r in E], 'the lines, one by one')
        need(again('influencers') == N['influencers'] and all(again(k+' influencer') == N[k+' influencers'] for k in ('conservative', 'liberal', 'progressive', 'Democratic', 'Republican')), 'counted again in the whole purposes')
        w = dict(x.split('\t') for x in (args.papers/'whole_set_counts_20261230.txt').read_text().splitlines())
        need([f'{int(v):,}' for v in w.values()] == [C[0]['count'], C[1]['count']], 'the whole set')
        print(len(Q), 'quotations found,', len(E), 'gift lines counted again.')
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
