"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts sums and words again."""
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
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'").replace(' ,', ',')


def plan(p):
    """title, sums and words of the plan, out of the answer of NIH's project database"""
    rows = json.loads(p.read_text(encoding='utf-8'))['results']
    one = {f: next(r[f] for r in rows if r.get(f)) for f in ('abstract_text', 'phr_text')}
    return rows, clean(one['abstract_text']+' '+one['phr_text'])


def text(p):
    return plan(p)[1] if p.suffix == '.json' else clean(p.read_text(encoding='utf-8', errors='replace'))


WORDS = {'Republican(s)': 'republicans?', 'conservative(s)': 'conservatives?', 'gun control': 'gun control', 'gun owner(s) or firearm owner(s)': '(?:gun|firearm) owners?', 'suicide(s)': 'suicides?'}


def check(args):
    Q, M, C = [draw_card.table(n) for n in ('quotations', 'the_four_studies', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# $1.9 million to change gun safety attitudes in 50 4-H shooting clubs\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1200, 'headline or ALT')
    K, N = {r['key']: r['exact words'] for r in Q}, {r['what']: r['number'] for r in C}
    for r in Q:
        need('"'+r['exact words']+'"' in page, 'quotation on the page: '+r['key'])
    usd = [round(float(r['dollars awarded'])*100) for r in M if r['dollars awarded'] != 'none printed']
    need(len(M) == 5 and len(usd) == 4 and sum(usd[:3]) == usd[3] and N['Dollars awarded, the three studies with a sum'] == f'{usd[3]/100:,.2f}', 'the sum')
    need(all(f'${v/100:,.2f}' in page for v in usd), 'the sums on the page')
    need(N['4-H clubs in the study'] == '50' and 'fifty 4-H' in K['norms'] and N['Young people whom 4-H reaches']+' youth' in K['scaled'], 'the clubs')
    for r in C:
        need(f"| {r['what']} | {r['number']} |" in page, 'counted, on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        X = {f: text(args.papers/f) for f in {r['saved file'] for r in Q}}
        for r in Q:
            a = r['exact words'].replace('\u201c', '"').replace('\u201d', '"')
            b = X[r['saved file']].replace('\u201c', '"').replace('\u201d', '"')
            need(a in b and a+'zz' not in b, 'not in its document: '+r['key'])
        four = []
        for r in M[:4]:
            rows, words = plan(args.papers/f"nih_{r['award']}.json")
            four.append(words.lower())
            j = next(x for x in rows if x['project_detail_url'] == r['address of the plan'])
            need((j['project_title'], j['award_notice_date'][:10]) == (r['title'], r['day of the first award']), 'the record of award '+r['award'])
            if r['award'].startswith('R01'):
                u = json.loads((args.papers/f"usa_{r['award']}.json").read_text(encoding='utf-8'))
                need(u['fain'] == r['award'] and u['total_obligation'] == float(r['dollars awarded']), 'USAspending, award '+r['award'])
            else:
                need((f"{j['award_amount']:.2f}" if j['award_amount'] else 'none printed') == r['dollars awarded'], 'the sum of award '+r['award'])
            if r['key'] == 'clubs':
                need(f"{sum(x['award_amount'] for x in rows):,}" == N['Yearly rows for Brown in the NIH database, added'], 'the yearly rows')
        for w, x in WORDS.items():
            need(sum(len(re.findall(r'\b'+x+r'\b', s)) for s in four) == int(N[f'Times "{w}" stands in the four plans']), 'counted again: '+w)
        print(len(Q), 'quotations found, the sums and words of the four plans counted again.')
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
