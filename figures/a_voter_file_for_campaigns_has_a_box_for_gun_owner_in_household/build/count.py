"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved page and counts the list again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# A voter file with a box for "Gun Owner in Household"\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', s.replace('\ufb01', 'fi').replace('\ufb03', 'ffi').replace('\u2019', "'")).strip()


def clean(s):
    s = re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', s)
    return flat(html.unescape(re.sub(r'<[^>]+>', ' ', s)))


class List(HTMLParser):
    """the lowest items of the list, read from the tags one by one"""
    def __init__(self):
        super().__init__()
        self.open, self.out = [], []

    def handle_starttag(self, tag, attrs):
        if tag == 'ul' and self.open:
            self.open[-1][1] = True
        elif tag == 'li':
            self.open.append([[''], False])
        elif tag == 'br' and self.open:
            self.open[-1][0].append('')

    def handle_data(self, data):
        if self.open:
            self.open[-1][0][-1] += data

    def handle_endtag(self, tag):
        if tag == 'li' and self.open:
            text, parent = self.open.pop()
            if not parent:
                self.out += [flat(x) for x in text]


def check(args):
    Q, S, C = [draw_card.table(n) for n in ('quotations', 'all_299_entries', 'counted')]
    n = {r['what']: int(r['number']) for r in C}
    entries = [r['entry'] for r in S]
    need(len(S) == n['entries, whole list'] == 299, 'the list has 299 entries')
    for k, v in n.items():
        if k.startswith('entries under '):
            need(sum(r['part of the list'] == k[14:] for r in S) == v, k)
    need(sum(v for k, v in n.items() if k.startswith('entries under ')) == 299, 'the parts add up')
    need(sum(re.search(r'\bGun\b', e) is not None for e in entries) == n['entries with the word Gun'] == 2, 'guns')
    need(sum('in Household' in e for e in entries) == n['entries about the household ("in Household")'], 'in Household')
    need(sum('Christian' in e or 'Religio' in e for e in entries) == n['entries with Christian or Religio-'], 'religion')
    need(sum('Likely' in e or 'Est. ' in e or e.endswith(' Model') for e in entries) == n['entries marked as an estimate (Likely, Est., Model)'], 'estimates')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1100 and '299 entries' in alt, 'headline or ALT')
    for k, v in n.items():
        if k.startswith('entries under '):
            need(f'| {k[14:].capitalize()} | {v} |' in page, 'the page: '+k)
    text = ' '.join(r['exact words'] for r in Q)+' Social Position, Lifestyle and Neighborhood in Household Religion Religious Why Us your contact information Est. Model '
    for s in re.findall(r'^> (.+)$', page, re.M)+re.findall(r'"([^"\n]*)"', page.split('\n', 3)[3]):
        need(s.rstrip('.') in text, 'quotation on the page without a row: '+s)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        sources = list(csv.DictReader(f, delimiter='\t'))
    for r in sources:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    need({r['address'] for r in Q} == {r['address'] for r in sources if r['address'].startswith('https')}, 'the addresses')
    if args.papers:
        raw = {f: (args.papers/f).read_text(encoding='utf-8') for f in {r['file'] for r in Q}}
        T = {f: clean(s) for f, s in raw.items()}
        for r in Q:
            need(r['exact words'] in T[r['file']] and r['exact words']+'zz' not in T[r['file']], 'quotation: '+r['exact words'][:60])
        need('Social Position, Lifestyle and Neighborhood' in T['l2_dictionary.html'], 'the heading')
        s = raw['l2_dictionary.html']
        reader = List()
        reader.feed(s[s.index('INDIVIDUAL DATA</h1>'):s.index('Download VOTER')])
        need(reader.out == entries, 'the list, read again')
        print(len(Q), 'quotations found,', len(reader.out), 'entries read again.')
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
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
