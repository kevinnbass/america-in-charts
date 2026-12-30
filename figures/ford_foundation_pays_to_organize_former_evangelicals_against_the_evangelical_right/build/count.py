"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts all gifts again."""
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
TITLE = '# Ford Foundation pays to organize ex-evangelicals against the evangelical right\n'
N, D, EN, ED = 'gifts paid, lines', 'dollars paid', 'lines with evangelical in the purpose', 'their dollars'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\u200b', '').replace('\xa0', ' ')
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').strip()


def papers(folder, Q, G, Y):
    raw = {f: (folder/f).read_text(encoding='utf-8') for f in {r['saved file'] for r in Q} | {r['return']+'_public.xml' for r in Y}}
    text = {f: clean(raw[f]) for f in {r['saved file'] for r in Q}}
    for r in Q:
        need(r['exact words'] in text[r['saved file']] and r['exact words']+'zz' not in text[r['saved file']], 'quotation: '+r['exact words'][:60])
    found = []
    for r in Y:
        # read as plain text, line by line; the tables were made with an XML reader
        lines = re.findall(r'<GrantOrContributionPdDurYrGrp>(.*?)</GrantOrContributionPdDurYrGrp>', raw[r['return']+'_public.xml'], re.S)
        got = []
        for s in lines:
            purpose = clean(' '.join(re.findall(r'<GrantOrContributionPurposeTxt>(.*?)</', s, re.S)))
            dollars = int(re.search(r'<Amt>(-?\d+)</Amt>', s)[1])
            got.append((purpose, dollars))
            found.append((r['year'], purpose, dollars))
        ev = [x for x in got if 'evangelic' in x[0].lower()]
        need([len(got), sum(x[1] for x in got), len(ev), sum(x[1] for x in ev)] == [int(r[k]) for k in (N, D, EN, ED)], 'counted again: '+r['year'])
    for r in G:
        need((r['year'], clean(r['purpose as the return prints it']), int(r[D])) in found, 'gift: '+r['paid to']+' '+r['year'])
    print(len(Q), 'quotations found;', len(found), 'gifts counted again.')


def check(args):
    Q, G, Y = [draw_card.table(n) for n in ('quotations', 'gifts_by_name', 'ten_tax_returns_counted')]
    need([sum(int(r[k]) for r in Y) for k in (N, D, EN, ED)] == [34464, 6936483830, 9, 595000], 'the ten years')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    for r in Y:
        need(f"| {int(r[N]):,} | ${int(r[D]):,} | {r[EN]} |" in page, 'the year on the page: '+r['year'])
    kinds = {r['kind'] for r in G if 'evangelic' in r['purpose as the return prints it'].lower()}
    need(len(kinds) == 5, 'five purposes')
    for k in kinds:
        need(f"| ${sum(int(r[D]) for r in G if r['kind'] == k):,} | " in page, 'the sum on the page: '+k)
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q == r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, G, Y)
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
