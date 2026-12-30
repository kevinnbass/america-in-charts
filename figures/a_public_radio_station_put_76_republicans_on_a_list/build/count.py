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
YEARS = [1830777, 1227444, 1364212, 1342989]


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def usd(s):
    return int(s.strip('$').replace(',', ''))


def text(p):
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8-sig', errors='replace'))
    s = re.sub(r'(?i)</?(p|div|li|ul|h\d|br|td|tr)\b[^>]*>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\xa0', ' ')):
        s = s.replace(a, b)
    return s


def check(args):
    Q, C, M = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'the_money')]
    N = [r['count'] for r in C]
    need(N == ['76', '60', '84', '8', '19', '57', '14', '$5,765,422'], 'the counts')
    by = {}
    for r in M:
        by[r['year from']] = by.get(r['year from'], 0)+usd(r['cash to WITF'])
    need([by[k] for k in sorted(by)] == YEARS and sum(YEARS) == usd(N[7]) and len(M) == int(N[6]), 'the grants')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# A public radio station put 76 Republicans on a list\n') and len(alt) < 1000, 'headline or ALT')
    rows = page.splitlines()
    for r in Q:
        need(any(x.startswith(f"| {r['what']} |") and f'"{r["exact words"]}"' in x and r['address'] in x and x.endswith(f"| {r['day']} |") for x in rows), 'row on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in rows for r in C), 'the counts on the page')
    need(all(any(x.startswith(f"| {r['year from']} to {r['year to']} | {r['grant']} | {r['cash to WITF']} | [{r['file in the archive']}]") for x in rows) for r in M), 'the grants on the page')
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            files[r['address']] = r['file']
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['address']: text(args.papers/files[r['address']]) for r in Q}
        for r in Q:
            s = re.sub(r'\s+', ' ', T[r['address']])
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        found = []
        for p in sorted(args.papers.glob('*.xml')):
            s = p.read_text(encoding='utf-8-sig')
            for k in re.findall(r'<RecipientTable.*?</RecipientTable>', s, re.S):
                if '>WITF<' in k:
                    found.append((p.name.replace('.xml', '_public.xml'), int(re.search(r'<CashGrantAmt>(\d+)<', k)[1])))
        need(sorted(found) == sorted((r['file in the archive'], usd(r['cash to WITF'])) for r in M), 'the grants, counted again')
        s = [x.strip() for x in T[next(r['address'] for r in Q if r['what'] == 'the line for reporters')].splitlines()]
        i, j, k = [next(n for n, x in enumerate(s) if x.startswith(v)) for v in ('U.S. representatives who voted against', 'U.S. representatives who signed on', 'Why are we doing this now')]
        us = {x.split(',')[0].split(' 11th')[0] for x in s[i+1:j] if 'District' in x}
        st = [x for x in s[j:k] if 'District' in x and x.split(',')[0] not in us]
        sen = [x for x in st if x.startswith('Sen.') or 'Senate president' in x or 'Senate majority' in x]
        need([len(us)+len(st), len(us), len(sen), len(st)-len(sen)] == [int(v) for v in N[2:6]], f'the list, counted again: {len(us)} {len(st)} {len(sen)}')
        print(len(Q), 'quotations found,', len(found), 'grants counted again, $'+format(sum(v for _, v in found), ',')+',', len(us)+len(st), 'names on the list page.')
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
    except (ValueError, KeyError, StopIteration, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
