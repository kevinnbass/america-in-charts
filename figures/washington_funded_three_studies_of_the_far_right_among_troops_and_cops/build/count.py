"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the grants again."""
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


def text(p):
    if p.suffix == '.json':
        return clean(json.loads(p.read_text(encoding='utf-8'))['description'])
    return clean(p.read_text(encoding='utf-8', errors='replace'))


def check(args):
    Q, G, S, C = [draw_card.table(n) for n in ('quotations', 'the_three_grants', 'grants_that_name_a_side', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Washington funded three studies of the far right among troops and cops\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1200, 'headline or ALT')
    N = {r['what']: r['number'] for r in C}
    for r in Q:
        need('"'+r['exact words']+'"' in page, 'quotation on the page: '+r['key'])
    usd = [int(r['dollars awarded']) for r in G]
    need(len(usd) == 4 and sum(usd[:3]) == usd[3] and N['Dollars awarded for the three studies'] == f'{usd[3]:,}', 'the sum')
    need(all(f'${v:,}' in page for v in usd+[int(r['dollars awarded']) for r in S]), 'the sums on the page')
    against = page.split('## What speaks against a big reading')[1].split('\n2. ')[0]
    need('"support for pro-Trump anti-democratic violence"' in against and 'pro-Trump' not in (ROOT/'ALT.txt').read_text(encoding='utf-8'), 'the first point against')
    kinds = N["Dollars awarded for the Justice Department's study of extremists of all kinds"]
    need('$'+kinds in page, 'the study of all kinds')
    two = [r for r in S if r['department'] != 'Justice Department' and int(r['dollars awarded'])]
    for side in ('right', 'left'):
        n = sum(r['side'] == 'far '+side for r in two)
        need(str(n) == N['Grants of the two departments that name the far '+side] == N['Of those, naming the far '+side], 'the count of the '+side)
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
        for r in G[:3]+S:
            j = json.loads(next(args.papers.glob('usa_ASST_NON_'+r['award']+'_*.json')).read_text(encoding='utf-8'))
            need((int(j['total_obligation']), j['date_signed'], j['fain']) == (int(r['dollars awarded']), r['signed'], r['award']), 'the record of award '+r['award'])
        j = json.loads((args.papers/'usa_ASST_NON_2020ZACX0001_015.json').read_text(encoding='utf-8'))
        need((f"{int(j['total_obligation']):,}", j['date_signed']) == (kinds, '2020-08-13'), 'the record of award 2020ZACX0001')
        V = json.loads((args.papers/'usaspending_live_search_both_sides.json').read_text(encoding='utf-8'))['results']
        B = json.loads((args.papers/'usaspending_bulk_files_both_sides.json').read_text(encoding='utf-8'))
        rules = {r['what']: r['rule'] for r in C}
        for side in ('right', 'left'):
            words = rules['Grants of the two departments that name the far '+side].split('each phrase on its own: ')[1].split('; ')[0].split(', ')
            live = {x['Award ID'] for w in words for x in V[w] if x['Award Amount'] and x['Award ID'] != 'N000142612507'}
            bulk = {k.split('_')[2] for k, x in B['hits'][side].items() if float(x['obligated'])}
            need(live == bulk == {r['award'] for r in two if r['side'] == 'far '+side}, 'counted again: the '+side)
        need(str(len(V['radicalization'])) == N['Control: grants of the two departments with the word radicalization'] and str(len(B['hits']['control: radicalization'])) == N['Of those, with the word radicalization, the control'], 'the control')
        need(f"{sum(B['awards'].values()):,}" == N['Awards of the two departments in the bulk files'], 'the bulk files')
        print(len(Q), 'quotations found, both sides counted again in two ways.')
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
    except (ValueError, KeyError, AttributeError, IndexError, StopIteration) as exc:
        sys.exit('count: FAIL: '+str(exc))
