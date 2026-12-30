"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
import argparse
import csv
import hashlib
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
NS = '{http://www.irs.gov/efile}'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'").strip()


def usd(s):
    return int(s.strip('$').replace(',', ''))


def check(args):
    Q, C, G, R, M = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'every_grant_of_the_fund', 'receivers_of_the_fund', 'report_card_grades')]
    N, W = {r['what']: r['count'] for r in C}, {r['what']: r['exact words'] for r in Q}
    by = {}
    for r in G:
        by.setdefault(r['tax number of the receiver'], []).append(usd(r['dollars']))
    need(len(G) == 23 == int(N['grants on them']) and len({r['tax year'] for r in G}) == 5 and len(by) == 17 == int(N['receivers']), 'grants, years, receivers')
    need([(r['tax number'], int(r['grants']), usd(r['dollars'])) for r in R] == sorted(((k, len(v), sum(v)) for k, v in by.items()), key=lambda t: -t[2]), 'the receivers added up')
    group, biden = sum(by['823877328']), sum(by['824170762'])
    need(by['823877328'] == [1000000, 1000000] and group == usd(N['dollars to Defending Democracy Together']), 'the two gifts')
    need(by['824170762'] == [55851537, 1000000] and biden == usd(N['dollars to Future Forward USA Action']) and f'{biden/group:.1f}' == N['how many times as much'], '28 times')
    need(sum(map(sum, by.values())) == usd(N['dollars in all grants']), 'all grants')
    need(usd(N['cost of Republicans for Ukraine in 2023']) == int(W['the cost']), 'the cost')
    need(len(M) == 218 == int(N['members on the report card']) and {r['grade'][0] for r in M} == set('ABCDF'), 'the report card')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Group behind Republicans for Ukraine took $2 million from a pro-Biden fund\n") and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    need(all(f"| {r['who says it']} | \"{r['exact words']}\" | [{r['document and place']}]({r['address']}) | {r['day']} |" in lines for r in Q), 'a quotation on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    need(all(f"| {r['receiver']} | {r['grants']} | {r['dollars']} |" in lines for r in R), 'the receivers on the page')
    need('took $2,000,000 from the Impetus Fund' in page and 'gave $56,851,537 to Future Forward USA Action' in page and 'cost $1,457,501 in 2023' in page and f"out of {N['dollars in all grants']} in all grants" in page, 'the sums on the page')
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            files[r['address']] = r['file']
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        raw = {a: (args.papers/f).read_text(encoding='utf-8-sig') for a, f in files.items() if not a.startswith('tables/')}
        for r in Q:
            s = flat(raw[r['address']])
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        again = []
        for a, s in raw.items():
            if '<EIN>851701143<' in s:
                for e in ET.fromstring(s.encode()).iter(NS+'RecipientTable'):
                    v = lambda k: e.find('.//'+NS+k).text
                    again.append((v('BusinessNameLine1Txt'), v('RecipientEIN'), int(v('CashGrantAmt')), v('PurposeOfGrantTxt'), a))
        need(sorted(again) == sorted((r['receiver, in the words of the return'], r['tax number of the receiver'], usd(r['dollars']), r['purpose, in the words of the return'], r['address']) for r in G), 'the grants, one by one')
        card = next(flat(s) for a, s in raw.items() if 'report-card' in a)
        need(all(r['member'] in card for r in M) and len(re.findall(r'Rep\. [A-Z]', card)) >= 218, 'the members, one by one')
        print(len(Q), 'quotations found,', len(G), 'grants and', len(M), 'members looked up again.')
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
