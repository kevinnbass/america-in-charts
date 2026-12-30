"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page of the PDFs and counts the words again (needs pdftotext)."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from functools import lru_cache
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


@lru_cache(None)
def words(pdf, first, last):
    """The text of these pages in one line. The scan's text layer has "N=l,600" where the page has "N=1,600"."""
    s = subprocess.run(['pdftotext', '-layout', '-f', str(first), '-l', str(last), str(pdf), '-'], capture_output=True, text=True, check=True).stdout
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('N=l,', 'N=1,').replace('N= ', 'N=')


def check(args):
    Q, G, C, M = [draw_card.table(n) for n in ('quotations', 'interviews', 'what_was_counted', 'payments')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Saudi Arabia paid for "a dedicated analysis of MAGA Republicans"\n') and len(alt) < 1000, 'headline or ALT')
    q = {r['id']: r['exact words'] for r in Q}
    need(len(q) == len(Q) == 20, '20 quotations')
    for k in ('sentence', 'subject', 'since_2017', 'influencers', 'tables'):
        need(q[k] in page, 'quotation on the page: '+k)
    need('\n> '+q['sentence']+'\n' in page, 'the sentence on the page')
    need(q['secret'][:-1] in page and q['advice'][:-1] in page and q['sentence'] in alt, 'quotations on the page')
    for r in G:
        n = f'{int(r["interviews in one survey"]):,}'
        need('N='+n+' ' in r['words of the contract'] and f'| {r["contract"]} | {r["group"]} | {n} |' in page, 'interviews: '+r['group'])
    for y, total, k in (('2025', 1600, 'total'), ('2023', 3250, 'total_2023')):
        need(sum(int(r['interviews in one survey']) for r in G if r['contract'] == y) == total and f'{total:,}' in q[k], 'interviews together '+y)
    n = {(r['where'], r['letters searched']): int(r['times']) for r in C}
    need([n['contract of 2025', w] for w in ('MAGA', 'Republican', 'Democrat', 'independent')] == [1, 1, 0, 0], 'who is named, 2025')
    need([n['contract of 2023', w] for w in ('MAGA', 'Republican', 'Democrat')] == [0, 0, 0], 'who is named, 2023')
    for r in C:
        need(f'| {r["where"]} | {r["pages of the PDF"]} | {r["letters searched"]} | {r["times"]} | {r["note"]} |' in page, 'count on the page: '+r['letters searched'])
    for r in M:
        need(f'| {r["day"]} | {r["sum"]} | {r["for what"]} |' in page and r['sum as printed'] == r['sum']+'.00', 'payment: '+r['day'])
    need(M[1]['sum'] in q['price'], 'the price is what was paid')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], 'changed document: '+r['file'])
    if args.papers:
        for r in Q:
            s = words(args.papers/r['saved file'], int(r['page of the PDF']), int(r['page of the PDF']))
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'not on its page: '+r['id'])
        for r in G:
            need(r['words of the contract'] in words(args.papers/r['saved file'], int(r['page of the PDF']), int(r['page of the PDF'])), 'not on its page: '+r['group'])
        for r in C:
            a, b = r['pages of the PDF'].split(' to ')
            again = len(re.findall(re.escape(r['letters searched']), words(args.papers/r['saved file'], int(a), int(b)), re.I))
            need(again == int(r['times']), 'counted again: '+r['letters searched'])
            need('control' not in r['note'] or again > 0, 'control not found')
        need(len(re.findall('independent contractor', words(args.papers/C[-1]['saved file'], 6, 14), re.I)) == n['contract of 2023', 'independent'], 'independent contractor')
        for r in M:
            s = words(args.papers/r['saved file'], int(r['page of the PDF']), int(r['page of the PDF']))
            need(r['day as printed'] in s and r['sum as printed'] in s, 'payment not in the report: '+r['day'])
        print(len(Q), 'quotations and', len(G), 'groups found,', len(C), 'counts made again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    listed = set()
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        listed.add(k)
        need(digest(ROOT/k) == a, 'changed file: '+k)
    need(listed == {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name != 'MANIFEST.sha256'}, 'files of the manifest')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, IndexError, OSError, subprocess.CalledProcessError) as exc:
        print('count: FAIL,', exc)
        sys.exit(1)
