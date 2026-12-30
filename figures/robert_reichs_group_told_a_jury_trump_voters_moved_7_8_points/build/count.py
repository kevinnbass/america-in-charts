"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document and counts the results and the gifts again."""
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
ENTRIES = ['shorty_reich_immigration.html', 'shorty_reich_greedflation.html', 'shorty_reich_flying.html']


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    """the visible words of a saved web page"""
    s = re.sub(r'(?s)<!--.*?-->|<(script|style|noscript)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    s = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))
    return re.sub(r' ([,.):;])', r'\1', s)


def check(args):
    Q, S, G = [draw_card.table(n) for n in ('quotations', 'scores', 'gifts')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Robert Reich\'s group told a jury: "Trump voters moved 7.8 points"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    Z = {r['what']: r['exact words'] for r in Q}
    need(len(Z) == len(Q) == 26 and all(r['exact words'] in page for r in Q), 'the quotations on the page')
    need(len(S) == 7, 'seven results')
    for r in S:
        need(r['points']+' points' in r['exact words'] and r['exact words'] in Z.values() and f"| {r['who moved']} | {r['towards what']} | {r['points']} |" in page, 'a result: '+r['who moved'])
    for r in G:
        need(f"| {r['tax year']} | {r['receiver by its tax number']} | ${int(r['dollars']):,} | {r['purpose as printed']} |" in page, 'a gift on the page: '+r['tax year'])

    def total(giver, receiver=''):
        return sum(int(r['dollars']) for r in G if r['giver'].startswith(giver) and r['receiver by its tax number'].endswith(receiver))
    need(len(G) == 14 and (total('MoveOn'), total('MoveOn', 'Civic Action'), total('MoveOn', 'Inequality Media'), total('Mertz')) == (2510000, 1935000, 575000, 115000), 'the sums of the gifts')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {f: text(args.papers/f) for f in {r['file'] for r in Q} | set(ENTRIES)}
        for r in Q:
            need(r['exact words'] in T[r['file']] and r['exact words']+'zz' not in T[r['file']], 'quotation: '+r['what'])
        need([(k, a+b) for k in ENTRIES for a, b in re.findall(r'(more than )?(\d+(?:\.\d+)?) points', T[k])] == [(r['file'], r['points']) for r in S], 'the results, counted again')
        lines = [x.split('\t') for x in (args.papers/'reich_gifts_lake.tsv').read_text(encoding='utf-8').splitlines()]
        need(sorted((x[1], x[2], x[4], x[5], x[6]) for x in lines) == sorted((r['tax year'], r['receiver as printed'], r['dollars'], r['purpose as printed'], r['number of the return at the IRS']) for r in G), 'the gifts, counted again')
        won = text(args.papers/'9th-impact_winners.html')
        need('The Truth About Immigrants and the Economy Inequality Media Silver' in won and 'Is it Inflation? Or Greedflation? Inequality Media Civic Action Silver' in won, 'the two silver prizes')
        need(all(w in T['reich_video.html'] for w in ('Congressional Budget Office', 'libertarian Cato Institute')), 'the sources in the video')
        print(len(Q), 'quotations found, results, gifts and prizes counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the picture differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, 'manifest: '+k)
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
