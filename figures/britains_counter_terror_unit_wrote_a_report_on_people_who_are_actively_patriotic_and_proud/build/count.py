"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts words and money again."""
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
TITLE = '# Britain\'s anti-terror unit wrote about people "actively patriotic and proud"\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def papers(folder, Q, S, B, N):
    T = {f: text(folder/f) for f in {r['saved file'] for r in Q}}
    review = T['independent_review_of_prevent.html']
    for r in Q:
        s, w = T[r['saved file']], r['exact words']
        if re.fullmatch(r'\d\.\d+', r['place']):
            a, b = r['place'].split('.')
            s = s[s.index(f' {a}.{b} '):s.index(f' {a}.{int(b)+1} ')]
        need(w in s and w+'zz' not in s, 'quotation: '+w[:60])
    part = review[review.index(' 3.44 '):review.index(' 3.61 ')]
    for r in S:
        need(r['words of the review'] in part and (not r['year of the report'].isdigit() or 'from '+r['year of the report'] in part), 'the report in '+r['point'])
    for r in B:
        a, b, c = r.values()
        need(f'{a} £{b}m £{c}m' in review, 'the budget of '+a)
    for r in N:
        need(review.lower().count(r['words'].lower()) == int(r['times in the review']), 'counted again: '+r['words'])
    print(len(Q), 'quotations found at their places; words and money counted again.')


def check(args):
    Q, S, B, N = [draw_card.table(n) for n in ('quotations', 'reports_in_the_review', 'budget', 'words_counted')]
    money = [[round(10*float(v)) for v in list(r.values())[1:]] for r in B]
    need(all(sum(r[k] for r in money[:-1]) == money[-1][k] for k in (0, 1)), 'the budget adds up')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    unit = next(r for r in B if r['unit'] == 'RICU')['2019 to 2020, million pounds']
    need(all('£'+unit+' million' in s for s in (page, limits, alt)), 'the budget of the unit in the words')
    need(all(f"{r['place']} | \"{r['exact words']}\" |" in page for r in Q), 'the quotations on the page')
    need(all(f"| {r['point']} | {r['what the review describes']} | {r['year of the report'] or '–'} | \"{r['words of the review']}\" |" in page for r in S), 'the reports on the page')
    need(all('| '+' | '.join([r['unit']]+['£'+v+' million' for v in list(r.values())[1:]])+' |' in page for r in B), 'the budget on the page')
    need(all(f"| {r['words']} | {r['times in the review']} |" in page for r in N), 'the counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, S, B, N)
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
