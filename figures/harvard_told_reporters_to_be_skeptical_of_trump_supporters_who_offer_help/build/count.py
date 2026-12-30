"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the list again and looks up every quotation."""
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
RIGHT, LEFT = 'names Trump, conservatives or the far right', 'names Democrats, liberals or the left'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(re.sub('<[^>]+>', '', s)).replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'"))


def check(args):
    A, W, Q = [draw_card.table(n) for n in ('all_396_tip_sheets', 'words_in_the_titles', 'quotations')]
    need(len(A) == 396 and len({r['address'] for r in A}) == 396, '396 tip sheets')
    pages = [sum(r['page of the list'] == str(i) for r in A) for i in range(1, 41)]
    need(pages == [10]*39+[6], 'ten a page, six on the last')
    for r in W:
        n = sum(bool(re.search(r'\b'+re.escape(r['words']), a['title'], re.I)) for a in A)
        need(n == int(r['titles that have them']), 'word: '+r['words'])
    for side, col, total in (('right', RIGHT, 6), ('left', LEFT, 0)):
        words = [r['words'] for r in W if r['side'] == side]
        yes = [a['address'] for a in A if any(re.search(r'\b'+re.escape(w), a['title'], re.I) for w in words)]
        need(yes == [a['address'] for a in A if a[col] == 'yes'] and len(yes) == total, 'titles on the '+side)
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Harvard told reporters to be skeptical of Trump supporters who offer help\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q if r['exact words'] != 'America uprising'), 'a quotation is missing on the page')
    paid = [int(r['place'].split('$')[1].replace(',', '')) for r in Q if r['place'].startswith('paid')]
    need(sum(paid) == 500000 and '$500,000' in page, 'the sum paid')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        got = []
        for i in range(1, 41):
            s = (args.papers/f'tip_sheet_list/p{i}.html').read_text(encoding='utf-8')
            s = s.split('id="main"', 1)[1].split('id="secondary"', 1)[0]
            got += [(a, clean(b)) for a, b in re.findall(r'<h2 class="entry-title[^>]*><a href="([^"]+)"[^>]*>(.*?)</a>', s, re.S)]
        need(got == [(r['address'], clean(r['title'])) for r in A], 'the list, read again')
        text = {}
        for r in Q:
            f = r['file']
            if f not in text:
                raw = (args.papers/f).read_text(encoding='utf-8')
                text[f] = clean(re.sub(r'<(script|style|textarea).*?</\1>', '', raw, flags=re.S))
            need(r['exact words'] in text[f] and r['exact words']+'zz' not in text[f], 'not in its document: '+r['exact words'][:60])
            if f.endswith('.xml'):
                raw = (args.papers/f).read_text(encoding='utf-8')
                paid = re.findall(r'<GrantOrContributionPdDurYrGrp>(.*?)</GrantOrContributionPdDurYrGrp>', raw, re.S)
                sums = [re.search(r'<Amt>(\d+)</Amt>', g)[1] for g in paid if r['exact words'] in g]
                need(sums == [r['place'].split('$')[1].replace(',', '')], 'the sum in '+f)
        print('396 titles counted again,', len(Q), 'quotations found.')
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
