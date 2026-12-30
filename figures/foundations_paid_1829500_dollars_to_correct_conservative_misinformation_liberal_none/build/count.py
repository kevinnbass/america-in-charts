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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def usd(s):
    return int(s.strip('$').replace(',', ''))


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))


def gifts(p):
    """every gift paid in one return: receiver, purpose, dollars"""
    s, out = p.read_text(encoding='utf-8-sig'), []
    for m in re.finditer(r'<GrantOrContributionPdDurYrGrp>(.*?)</GrantOrContributionPdDurYrGrp>', s, re.S):
        v = [re.search(f'<(?:{k})>([^<]*)<', m[1]) for k in ('BusinessNameLine1Txt|BusinessNameLine1|RecipientPersonNm', 'GrantOrContributionPurposeTxt', 'Amt')]
        out.append([re.sub(r'\s+', ' ', html.unescape(x[1])) if x else '' for x in v])
    return out


def check(args):
    Q, C, G, X = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'the_25_gifts', 'gifts_against_the_left')]
    N = {r['what']: r['count'] for r in C}
    S = [r for r in G if r['giver'] == 'The Streisand Foundation']
    need(len(G) == 25 == int(N['of these, gifts to Media Matters']) and sum(usd(r['paid']) for r in G) == 1829500 == usd(N['paid in these gifts']), 'the 25 gifts')
    need([usd(r['paid']) for r in S] == [6000, 10000, 12500, 12000, 15000], 'the five gifts')
    need(all('conservative misinformation' in r['purpose, exact words'].lower() and r['receiver'].startswith('Media Matters') for r in G), 'the words')
    need([usd(r['paid']) for r in Q if r['what'] == "the right's watchdog"] == [10000]*6, 'the six gifts')
    need(N['lines with "liberal misinformation"'] == N['lines with any word for the left before misinformation'] == '0' and N['lines with "conservative misinformation"'] == '26', 'the zero')
    need(len(X) == int(N['gifts against the left in other words']), 'against the left')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# $1.8 million to correct "conservative misinformation". For liberal: nothing.\n') and len(alt) < 1000, 'headline or ALT')
    rows = page.splitlines()
    for r in Q:
        need(any(f'"{r["exact words"]}"' in x and r['address'] in x and f"| {r['paid'] or '–'} |" in x and x.startswith(f"| {r['year']} |") for x in rows), 'row on the page: '+r['what'])
    for r in G:
        need(any(x.startswith(f"| {r['tax year']} | {r['giver']} | {r['paid']} | {r['purpose, exact words']} |") and r['address'] in x for x in rows), 'gift on the page: '+r['address'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in rows for r in C), 'the counts on the page')
    need(all(k in page for k in (f"{N['all gifts to Media Matters']} gifts to the group", '$829,500', f"{len(X)} such gifts, ${sum(usd(r['paid']) for r in X):,}")) and all('$1,829,500' in x and '$55,500' in x for x in (page, alt)), 'sums on the page')
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            files.setdefault(r['address'], r['file'])
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers and r['file']:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            p = args.papers/files[r['address']]
            if r['paid']:
                L = gifts(p)
                hit = [i for i, v in enumerate(L, 1) if r['exact words'] in v[1] and int(v[2]) == usd(r['paid'])]
                need(len(hit) == 1 and f'line {hit[0]} of {len(L)}' in r['document and place'], 'quotation: '+r['exact words'][:60])
            else:
                s = flat(p.read_text(encoding='utf-8-sig', errors='replace'))
                need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        found = [(p.name, v[1], int(v[2])) for p in sorted(args.papers.glob('*_public.xml')) for v in gifts(p) if 'conservative misinformation' in v[1].lower() and v[0].lower().startswith('media matters')]
        need(sorted(found) == sorted((r['address'].rsplit('/', 1)[1], r['purpose, exact words'], usd(r['paid'])) for r in G), 'the 25 gifts, counted again')
        need(all('BARBRA STREISAND' in (args.papers/files[r['address']]).read_text(encoding='utf-8-sig') for r in S), 'the president')
        w = dict(x.split('\t') for x in (args.papers/'whole_set_counts_20261230.txt').read_text().splitlines() if '\t' in x)
        for a, b in (('gift lines', 'gift lines in the electronic tax returns'), ('returns', 'returns'), ('conservative misinformation', 'lines with "conservative misinformation"'), ('liberal misinformation', 'lines with "liberal misinformation"'), ('any word for the left before misinformation', 'lines with any word for the left before misinformation'), ('gifts to Media Matters', 'all gifts to Media Matters')):
            need(f'{int(w[a]):,}' == N[b], 'the whole set: '+a)
        print(len(Q), 'quotations found,', len(found), 'gifts counted again, $'+format(sum(v[2] for v in found), ','))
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
