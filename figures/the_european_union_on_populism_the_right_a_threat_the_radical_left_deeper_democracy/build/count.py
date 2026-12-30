"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved page and counts words, sums and dates again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def lines(p):
    """what a reader of the page sees, tag by tag"""
    s = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    s = html.unescape(re.sub(r'<[^>]+>', '\n', s))
    return [x for x in (re.sub(r'\s+', ' ', x).strip() for x in s.split('\n')) if x]


def words(p, stem):
    """words that begin with the stem: threat, threats, threaten, threatening"""
    return len(re.findall(r'\b'+stem, ' '.join(lines(p)), re.I))


def facts(p):
    """EU contribution, first and last day of a project"""
    L = lines(p)
    i = L.index('EU contribution')
    m = next(x for x in L[i:] if re.fullmatch(r'€ [\d ]+,\d\d', x))
    day = [datetime.strptime(L[L.index(k)+1], '%d %B %Y').strftime('%Y-%m-%d') for k in ('Start date', 'End date')]
    return (m[2:].replace(' ', '').replace(',', '.'), *day)


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    S, Q, N = [draw_card.table(n) for n in ('the_four_studies', 'quotations', 'words_on_the_pages')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The European Union on populism: right a "threat", left "deeper democracy"\n') and len(alt) < 1000, 'headline or ALT')
    need([r['side'] for r in S] == ['right']*3+['radical left'] and [int(r['"threat" on that page']) > 0 for r in S] == [True]*3+[False], 'the four studies')
    for r in S:
        euro = '€'+format(round(float(r['EU contribution in euros'])), ',')
        need(euro in page and euro in alt and r['address'] in page, 'sum of '+r['study'])
    need(all(r['exact words'] in page for r in Q), 'a quotation on the page')
    need(all(f"| {r['threat']} | {r['danger']} | {r['democracy']} |" in page for r in N), 'the counted words on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        src = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    file = {r['address']: r['file'] for r in src}
    for r in src:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            L = lines(args.papers/file[r['address']])
            need(sum(r['exact words'] in x for x in L) == 1 and not any(r['exact words']+'zz' in x for x in L), r['exact words'][:60])
        for r in S:
            need(facts(args.papers/file[r['address']]) == (r['EU contribution in euros'], r['start'], r['end']), 'sum or days of '+r['study'])
        for r in N:
            p = args.papers/file[r['address']]
            need([words(p, k) for k in ('threat', 'danger', 'democra')] == [int(r[k]) for k in ('threat', 'danger', 'democracy')], 'words on '+r['page'])
        need('threat' not in (args.papers/file[S[3]['address']]).read_text(encoding='utf-8').lower(), 'threat in the source of the fourth page')
        print(len(Q), 'quotations found,', len(S), 'sums and', len(N), 'pages counted again.')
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
        sys.exit('count: FAIL: '+str(exc))
