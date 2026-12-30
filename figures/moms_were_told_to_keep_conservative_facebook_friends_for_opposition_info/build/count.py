"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and every payment in the saved documents and counts the names again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# Moms were told to keep conservative Facebook friends for "opposition info"\n'
SAVED = {'https://redwine.blue/parent_playbook_2026/': 'parent_playbook_2026.pdf', 'https://redwine.blue/about/': 'rwb_about.html',
         'https://www.opensocietyfoundations.org/who-we-are': 'open_society.html'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'")


def read(p):
    return clean(p.read_text(encoding='utf-8', errors='replace'))


def with_papers(P, pay, osf, quotes, hits, n):
    pages = [clean(s) for s in subprocess.run(['pdftotext', '-layout', str(P/SAVED[quotes[0]['address']]), '-'], capture_output=True, text=True, check=True).stdout.split('\f')[:17]]
    need(len(pages) == 17, '17 pages')
    web = {a: read(P/f) for a, f in SAVED.items() if f.endswith('.html')}
    for r in quotes:
        where = pages[int(r['page'])-1] if r['page'] else web[r['address']]
        w = clean(r['exact words'])
        need(w in where and w+'zz' not in where, 'quotation: '+w[:60])
    # a second way of counting: single words of the whole guide, one after the other
    W = [w.strip('.,:;!?()"').lower() for w in ' '.join(pages).replace('-', ' ').split()]
    pair = list(zip(W, W[1:]))
    again = {'right-wing or right wing': pair.count(('right', 'wing')), 'conservative': W.count('conservative'), 'far right': pair.count(('far', 'right')), 'Fox News': pair.count(('fox', 'news')),
             'progressive': W.count('progressive'), 'liberal': W.count('liberal')+W.count('liberals'), 'left-wing or left wing': pair.count(('left', 'wing')), 'far left': pair.count(('far', 'left')),
             'Democrat': sum(w.startswith('democrat') for w in W)}
    need(again == n, f'names, counted again: {again}')
    need('parents' in W, 'control word')
    for r in hits:
        need(clean(r['the words around it']) in pages[int(r['page'])-1], 'name on page '+r['page'])
    for rid in ('895599', '895662', '898876'):
        part = read(P/f'aft_lm2_{rid}.html').split('Name and Address (A) Red Wine & Blue ')
        need(len(part) == 2, 'one entry in report '+rid)
        part = part[1].split('Name and Address (A)')[0]
        mine = [r for r in pay if rid in r['address']]
        need(f"for This Schedule ${sum(int(r['dollars']) for r in mine):,} " in part, 'sum of report '+rid)
        for r in mine:
            a, b, c = r['day'].split('-')
            need(f"{r['purpose in the report']} {b}/{c}/{a} ${int(r['dollars']):,}" in part, 'payment of '+r['day'])
    for r in osf:
        s = next(P.glob('*_'+r['file number']+'.xml')).read_text(encoding='utf-8')
        need(re.search(r'<RecipientTable[^>]*>(?:(?!</RecipientTable>).)*RED WINE AND BLUE(?:(?!</RecipientTable>).)*<CashGrantAmt>'+r['dollars']+'<(?:(?!</RecipientTable>).)*'+re.escape(r['purpose in the return']), s, re.S), 'grant '+r['dollars'])
    print(len(quotes), 'quotations,', len(pay), 'payments,', len(osf), 'grants found; names counted a second way.')


def check(args):
    pay, osf, quotes, hits, counted = [draw_card.table(k) for k in ('union_payments', 'open_society_grants', 'quotations', 'names_in_the_guide', 'names_counted')]
    need(len(pay) == 11 and sum(int(r['dollars']) for r in pay) == 1145000, 'the union, $1,145,000')
    need(pay[0]['day'][:7] == '2021-12' and pay[-1]['day'] == '2024-05-31', 'first and last payment')
    need(sum(int(r['dollars']) for r in osf) == 800000, 'Open Society, $800,000')
    n = {r['name']: int(r['times in the 17 pages']) for r in counted}
    need(all(sum(h['name'] == k for h in hits) == v for k, v in n.items()) and sum(n.values()) == len(hits), 'names against the list')
    side = {s: sum(int(r['times in the 17 pages']) for r in counted if r['side'] == s) for s in ('right', 'left')}
    need(side == {'right': 17, 'left': 1}, 'the sides')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    for r in pay:
        need(f"| {r['day']} | ${int(r['dollars']):,} | {r['purpose in the report']} |" in page, 'payment on the page: '+r['day'])
    need(all(s in page and s in alt for s in ('$1,145,000', '$800,000')), 'sums on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        with_papers(args.papers, pay, osf, quotes, hits, n)
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'image differs: '+name)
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
