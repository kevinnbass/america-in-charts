"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again (needs pdftotext)."""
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
COUNTS = ['27', '3,467', '91', '6', '6', '30', 'more than 250']


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
        s = re.sub(r'(?i)</?(p|div|li|ul|h\d|br)\b[^>]*>', ' ', s)
        s = html.unescape(re.sub(r'<[^>]+>', '', s))
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def check(args):
    Q, C = draw_card.table('quotations'), draw_card.table('what_was_counted')
    need([r['count'] for r in C] == COUNTS, 'the counts')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# They asked 3,467 conservatives how to win back their trust\n') and len(alt) < 1000, 'headline or ALT')
    rows = page.splitlines()
    for r in Q:
        need(f"| {r['what']} | {r['who wrote or said it']} | [{r['document']}]({r['address']}) | \"{r['exact words']}\" | {r['day']} |" in rows, 'row on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in rows for r in C), 'the counts on the page')
    said = ' '.join(r['exact words'] for r in Q)
    for s in re.findall(r'^> (.+)$', page, re.M):
        need(s in said, 'passage on the page: '+s[:60])
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            files[r['address']] = r['file']
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {files[k]: text(args.papers/files[k]) for k in {r['address'] for r in Q}}
        for r in Q:
            s = T[files[r['address']]]
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        w, talk = T['wcpo.html'], T['isoj_2022.pdf']
        part = w[w.index('developed six suggestions'):w.index('I have had several helpful')]
        advice = [x.strip() for x in re.split(r'(?:^|\s)[1-9]\. ', part)[1:]]
        need(advice == [r['exact words'] for r in Q if r['what'].startswith('advice ')], 'the advice, taken again')
        again = [re.search(r'(\d+) newsrooms participated', w)[1], re.search(r'surveyed ([\d,]+) Americans', w)[1], re.search(r'(\d+) total in-depth', w)[1], str(len(advice)),
                 str(sum(x in T['nenpa.html'] for x in advice)), re.search(r'one of (\d+) organizations', T['witf_hey.html'])[1], 'more than '+re.search(r'more than (\d+) people respond', w)[1]]
        need(again == COUNTS, f'counted again: {again}')
        need('27 local newsrooms' in talk and 'interviewed 91 of them' in talk, 'the numbers in the talk')
        print(len(Q), 'quotations found; counted again:', *again)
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
    except (ValueError, KeyError, OSError, TypeError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
