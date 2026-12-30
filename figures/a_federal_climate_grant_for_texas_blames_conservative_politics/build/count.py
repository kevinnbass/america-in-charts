"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and counts the words again."""
import argparse
import csv
import gzip
import hashlib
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
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')).lower()


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'the_two_grants', 'what_was_counted')]
    counted = {r['exact words in the description']: int(r['grants in the files, fiscal 2008 to 2026']) for r in C}
    need(counted == {'conservative politics': 1, 'liberal politics': 0, 'progressive politics': 0, 'conservative states': 1, 'liberal states': 0, 'progressive states': 1}, 'the count')
    need([(g['awarded'], g['paid out in the record'], g['has the word conservative']) for g in G] == [('$2,000,000', '$1,573,097', 'yes'), ('$2,000,000', '$849,335', 'no')], 'the two grants')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# A federal climate grant for Texas blames "conservative politics"\n') and len(alt) < 1000, 'headline or ALT')
    for q in Q:
        need(q['exact words'] in page and q['address'] in page, 'quotation on the page: '+q['key'])
    for g in G:
        need(f"| [{g['grant']}]({g['address']}) | {g['signed']} | {g['awarded']} | {g['paid out in the record']} | {g['has the word conservative']} |" in page and g['paid out in the record'] in limits, 'grant on the page')
    shown = {w: int(n) for w, n in re.findall(r'^\| "([^"]+)" \| (\d+) \|$', page, re.M)}
    need(shown == counted, 'the count on the page')
    need(all(f'"{w}" {n}' in alt for w, n in counted.items() if w != 'progressive states'), 'the count in ALT')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for q in Q:
            p = args.papers/q['saved file']
            s = json.loads(p.read_text(encoding='utf-8'))['description'] if p.suffix == '.json' else gzip.open(p, 'rt', encoding='utf-8').read() if p.suffix == '.gz' else p.read_text(encoding='utf-8')
            need(flat(q['exact words']) in flat(s) and flat(q['exact words'])+'zz' not in flat(s), 'quotation: '+q['key'])
        J = [json.loads((args.papers/f"award_{g['grant']}_013.json").read_text(encoding='utf-8')) for g in G]
        for g, j in zip(G, J):
            need(f"${j['total_obligation']:,.0f}" == g['awarded'] and f"${j['total_account_outlay']:,.0f}" == g['paid out in the record'] and j['date_signed'] == g['signed'], 'the record '+g['grant'])
            need(('CONSERVATIVE' in j['description'].upper()) == (g['has the word conservative'] == 'yes'), 'the word in '+g['grant'])
        html = (args.papers/'award_page_rendered.html').read_text(encoding='utf-8')
        need(all(q['exact words'] in html for q in Q[:2]), 'the words on the public page')
        ask = (args.papers/'doggett_fy22_requests.txt').read_text(encoding='utf-8')
        need('conservative' not in ask.lower() and '$2,475,000' in ask, "Doggett's request")
        found = {w: set() for w in counted}
        with gzip.open(args.papers/'lake_rows.tsv.gz', 'rt', encoding='utf-8') as f:
            for line in f:
                p = line.rstrip('\n').split('\t')
                s = ' '+re.sub('[^a-z0-9]+', ' ', p[-1].lower())+' '
                for w in found:
                    if ' '+w+' ' in s:
                        found[w].add(p[2])
        need({w: len(v) for w, v in found.items()} == counted and found['conservative politics'] == {'NA22OAR4690649'}, 'the words, counted again')
        for k in json.loads((args.papers/'keyword_searches.json').read_text(encoding='utf-8')):
            need({a['award'] for a in k['awards_with_the_exact_words']} <= found[k['words']], 'keyword search: '+k['words'])
        print(len(Q), 'quotations found, the words counted again.')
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
    except (ValueError, KeyError, IndexError) as exc:
        sys.exit('count: FAIL: '+str(exc))
