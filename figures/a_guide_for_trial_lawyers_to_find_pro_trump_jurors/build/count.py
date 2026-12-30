"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation again and counts the 32 articles again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from html.parser import HTMLParser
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


class Words(HTMLParser):
    """the visible words of a page"""
    def __init__(self):
        super().__init__()
        self.off, self.out = 0, []

    def handle_starttag(self, tag, attrs):
        self.off += tag in ('script', 'style')

    def handle_endtag(self, tag):
        self.off -= tag in ('script', 'style')

    def handle_data(self, data):
        if not self.off:
            self.out.append(data)


def flat(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def text(p):
    if p.suffix == '.pdf':
        return flat(subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    w = Words()
    w.feed(p.read_text(encoding='utf-8', errors='replace'))
    return flat(' '.join(w.out))


def check(args):
    Q, S, A = [draw_card.table(n) for n in ('quotations', 'slides', 'the_32_articles')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# A guide for trial lawyers: "This question will identify your pro-Trump jurors"\n') and len(alt) < 1000, 'headline or ALT')
    named = [r['title'] for r in A if re.search(r'\b(conservative|liberal|republican|democrat|trump|obama)', r['title'], re.I)]
    need(len(A) == 32 and len({r['address'] for r in A}) == 32, '32 articles')
    need(named == ['Identifying and connecting with conservative jurors'] and [r['title'] for r in A if r['title names jurors by politics']] == named, 'one title')
    for r in A:
        if r['conservative'] != '0' or r['liberal'] != '0':
            need(f"| {r['issue']} | [{r['title']}]({r['address']}) | {r['conservative']} | {r['liberal']} |" in page, 'the count on the page: '+r['title'])
    need(len(S) == 13 and all('"'+r['words']+'"' in page for r in S), 'the slides')
    need(sum(r['words'] in page for r in Q) >= 12 and all(k in page for k in (Q[0]['words'], Q[1]['words'], 'Weaponize Trump-y words')), 'the quotations on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {}
        for r in Q:
            s = T.setdefault(r['file'], text(args.papers/r['file']))
            need(r['words'] in s and r['words']+'zz' not in s, r['document']+': '+r['words'][:60])
        printed = text(args.papers/'Blue-Hirschhorn_article.pdf')
        need(Q[0]['words'] in printed and Q[1]['words'] in printed, 'the two passages on the card, as printed')
        listed = set()
        for i in (1, 2, 3):
            listed |= set(re.findall(r'href="[^"]*/(?:issues|article)/(20\d\d-[a-z]+/[^"/]+)"', (args.papers/f'tag{i}.html').read_text(encoding='utf-8', errors='replace')))
        need(listed == {r['address'].split('/article/')[1] for r in A}, 'the list of 32')
        for r in A:
            p = args.papers/'articles'/r['file']
            s = text(p).lower()
            title = flat(html.unescape(re.search(r'(?is)<title>(.*?)</title>', p.read_text(encoding='utf-8', errors='replace'))[1])).strip()
            phrase = len(re.findall(r'\bliberal and probing\b', s))
            have = [len(re.findall(r'\bconservatives?\b', s)), len(re.findall(r'\bliberals?\b', s))-phrase, phrase]
            need(title == r['title'] and have == [int(r[k]) for k in ('conservative', 'liberal', 'liberal and probing (a legal phrase)')], 'counted again: '+r['title'])
        print(len(Q), 'quotations found,', len(A), 'articles counted again.')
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
        sys.exit('count: FAIL — '+str(exc))
