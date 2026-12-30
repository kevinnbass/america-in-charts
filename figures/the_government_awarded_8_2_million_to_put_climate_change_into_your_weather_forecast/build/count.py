"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds up the grants again."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', html.unescape(s)))).replace('\u2019', "'")


def award(p):
    return json.loads(p.read_text(encoding='utf-8'))['response']['award'][0]


def text(p):
    if p.name.startswith('nsf_award'):
        a = award(p)
        return clean(a['abstractText'])+' '+clean(a.get('projectOutComesReport', ''))
    if p.suffix == '.json':
        return clean(json.loads(p.read_text(encoding='utf-8'))['message']['abstract'])
    return clean(p.read_text(encoding='utf-8', errors='replace'))


def check(args):
    Q, M, C = [draw_card.table(n) for n in ('quotations', 'the_four_grants', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# $8.2 million to put climate change into your weather forecast\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1100, 'headline or ALT')
    K, N = {r['key']: r['exact words'] for r in Q}, {r['what']: r['number'] for r in C}
    for r in Q:
        need('"'+r['exact words']+'"' in page, 'quotation on the page: '+r['key'])
    usd = [int(r['dollars awarded']) for r in M]
    need(len(usd) == 5 and sum(usd[:4]) == usd[4] and N['Dollars awarded, four grants'] == f'{usd[4]:,}', 'the sum')
    need(all(f'${v:,}' in page for v in usd), 'the sums on the page')
    a, b = re.fullmatch(r'from (\S+) stories aired in 2014 to (\S+) stories aired in 2018\.', K['stories']).groups()
    need((a, b) == (N['Climate stories on the air in 2014'], N['Climate stories on the air in 2018']) and f'counts {a} stories aired in 2014 and {b} in 2018' in page, 'the stories')
    need(N['Times as many stories in 2018 as in 2014'] == f"{int(b.replace(',', ''))/int(a):.1f}", 'the division')
    need(N['Weathercasters in the program at the end of the third grant, August 2019']+' weathercasters' in K['reach'] and N['Share of U.S. media markets with at least one of them'] in K['markets'] and N['Stories in 2021, a wider count'] in K['stories_2021'], 'the reach')
    need(sum(map(int, re.findall(r'n = (\d+)', K['test']))) == int(N['People in the test of 2013']), 'the people in the test')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        X = {f: text(args.papers/f) for f in {r['saved file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in X[r['saved file']] and r['exact words']+'zz' not in X[r['saved file']], 'not in its document: '+r['key'])
        for r in M[:4]:
            j = award(args.papers/f"nsf_award_{r['award']}.json")
            need((int(j['fundsObligatedAmt']), j['title'], j['date'][-4:], j['awardeeName']) == (int(r['dollars awarded']), r['title'], r['year'], 'George Mason University'), 'the record of award '+r['award'])
        four = ' '.join(X[f"nsf_award_{r['award']}.json"] for r in M[:4]).lower()
        for k, v in N.items():
            w = re.search(r'the word "(.+?)"', k)
            need(not w or len(re.findall(r'\b'+w.group(1)+r'\b', four)) == int(v), 'counted again: '+k)
        print(len(Q), 'quotations found, the four grants added up again.')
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
    except (ValueError, KeyError, AttributeError, IndexError) as exc:
        sys.exit('count: FAIL: '+str(exc))
