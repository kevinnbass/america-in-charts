"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation on its page and counts the kidney list again."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def check(args):
    Q, P, K = [draw_card.table(n) for n in ('quotations', 'price_list', 'kidney_list_removals')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    n = {r['column at HRSA']: int(r['names']) for r in K}
    need(len(n) == 8 and sum(n.values()) == 2040 and (n['died'], n['too_sick_for_transplant']) == (198, 231), 'the kidney list')
    need([r['rate'].split()[0] for r in P] == ['400%', '300%', '50%', '65%'], 'the four rates')
    need(page.startswith('# Abu Dhabi got its own transplant rate at a New York hospital\n') and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['why the name came off']} | {r['names']} |" in page for r in K) and '| All | 2,040 |' in page, 'the kidney list on the page')
    need(all(r['exact words'] in page for r in Q if r['read from'] == 'picture'), 'the price list on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        read = lambda k: (args.papers/k).read_text(encoding='utf-8', errors='replace')
        report, pages, last = read('wm_report_full.txt'), {}, 0
        for m in re.finditer(r'Page (\d+) of 68', report):
            pages[int(m[1])] = clean(report[last:m.start()])
            last = m.end()
        other = {'the committee’s letter': clean(read('wm_letters_202601.txt')),
                 'its release': clean(read('wm_release.txt')),
                 'The Express Gazette': clean(html.unescape(re.sub('<[^>]+>', ' ', read('www.express-gazette.com.html'))))}
        text = 0
        for r in Q:
            if r['read from'] == 'picture':
                continue
            if r['document'] == 'the House report':
                where = clean(' '.join(pages[int(i)] for i in re.findall(r'\d+', r['place'])))
            else:
                where = other[r['document']]
            need(clean(r['exact words']) in where, 'quotation: '+r['exact words'][:70])
            text += 1
        rows = [x for x in csv.DictReader((args.papers/'hrsa_montefiore_waitlist_removals.tsv').open(encoding='utf-8'), delimiter='\t') if x['organ_type'] == 'Kidney']
        need(len(rows) == 1 and all(int(rows[0][k]) == v for k, v in n.items()), 'the kidney list, counted again')
        print(text, 'quotations found on their pages,', len(Q)-text, 'stand in the picture on page 63. The kidney list counted again.')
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
