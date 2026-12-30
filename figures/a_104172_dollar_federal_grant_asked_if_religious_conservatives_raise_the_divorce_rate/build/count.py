"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and sum again and counts the records again."""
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


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


def records(p):
    return json.loads(p.read_text(encoding='utf-8'), strict=False)['response']['award']


def text(p):
    if p.suffix == '.html':
        s = p.read_text(encoding='utf-8', errors='replace')
        return flat(html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'</?(?:em|strong|a|i|b|span)(?: [^>]*)?>', '', s))))
    if p.name.startswith('nsf_'):
        r = records(p)[0]
        return flat(r['title'])+' '+flat(r['abstractText'])
    r = json.loads(p.read_text(encoding='utf-8'))
    r = r if 'abstract_inverted_index' in r else r['results'][0]
    at = {i: w for w, places in r['abstract_inverted_index'].items() for i in places}
    return flat(' '.join(at[i] for i in sorted(at)))


def check(args):
    Q, A, R, C = [draw_card.table(n) for n in ('quotations', 'awards', 'records_with_the_two_words', 'what_was_counted')]
    n = {r['what']: int(r['count']) for r in C}
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A $104,172 federal grant asked if religious conservatives raise the divorce rate\n'), 'headline')
    for r in Q:
        need(f"[{r['paper']}]({r['address']}) | {r['exact words']} |" in page, 'quotation on the page: '+r['what'])
    for r in A:
        need(f"| {r['university']} | ${int(r['dollars awarded']):,} |" in page, 'award on the page: '+r['award'])
    for r in C:
        need(f"| {r['what']} | {int(r['count']):,} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    ids = {w: {r['award'] for r in R if r['word'] == w} for w in ('liberals', 'conservatives')}
    for w in ids:
        need(len(ids[w]) == n[f'records with the word "{w}"'] == sum(r['word'] == w for r in R), w)
        need(sum(r['word'] == w and r['marriage or divorce'] == 'yes' for r in R) == n[f'of the "{w}" records, with marriage or divorce'], w+', marriage or divorce')
    need(len(ids['liberals'] & ids['conservatives']) == n['records with both words'], 'both words')
    usd = {r['award']: int(r['dollars awarded']) for r in A}
    need(usd['1003960']+usd['0920228'] == n['dollars for the divorce study'], 'the divorce study')
    need(usd['0819423']+usd['0819412'] == n['dollars for the study of the environmental movement'], 'the movement')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {k: text(args.papers/k) for k in {r['file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in T[r['file']], 'not in the document: '+r['exact words'][:60])
        need('zebra crossing' not in ' '.join(T.values()), 'control')
        P = {i: records(args.papers/f'nsf_{i}.json')[0] for i in usd}
        for i, r in P.items():
            need(sum(float(x.split('$')[1].replace(',', '')) for x in r['fundsObligated']) == usd[i], 'the sum of '+i)
        need(P['1003960']['piId'] == P['9807611']['piId'], 'the same researcher')
        for w in ids:
            found = []
            for r in records(args.papers/f'nsf_search_{w}.json'):
                s = (r['title']+' '+(r.get('abstractText') or '')).lower()
                if w in re.findall(r'[a-z]+', s):
                    found.append((r['id'], r['fundsObligatedAmt'], flat(r['title']), 'yes' if any(k in s for k in ('divorc', 'marri', 'marital')) else 'no'))
            need(sorted(found) == sorted((r['award'], r['dollars in the record'], r['title'], r['marriage or divorce']) for r in R if r['word'] == w), 'counted again: '+w)
        print(len(Q), 'quotations,', len(usd), 'sums and', len(R), 'records found again.')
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
