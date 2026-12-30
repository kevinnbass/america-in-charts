"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document."""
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
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2018', "'").replace('\u2013', '-')


def check(args):
    Q, M, S, U, G = [draw_card.table(n) for n in ('quotations', 'every_page_that_names_the_score', 'what_the_score_did', 'unite_the_country_to_gqr', 'who_paid_gqr')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith("# Biden's White House kept citing a Facebook score that hit right-wing Breitbart\n") and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(len(Q) == 15 and all(r['exact words'] in page for r in Q), 'the quotations on the page')
    need(len(M) == 6 and [r['day'] for r in M if r['counted as'] == 'the White House brings it up'] == ['2021-04-14', '2021-06-15', '2021-04-23'], 'three times')
    need([(r['site'], r['after the 2020 election']) for r in S if r['side'] in ('left', 'right')] == [('Breitbart', 'less visible'), ('Occupy Democrats', 'less visible')], 'the sites')
    need(len(U) == 11 and sum(int(r['dollars']) for r in U) == 1057530 and '$1,057,530' in page, 'the 11 payments')
    need(all(f"| {r['day']} | ${int(r['dollars']):,} |" in page for r in U), 'the payments on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], 'changed: '+r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], 'changed: '+r['file'])
    if args.papers:
        T = {}
        for k in {r['saved file'] for r in Q}:
            s = (args.papers/k).read_text(encoding='utf-8', errors='replace')
            if k.endswith('.html'):
                s = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)))
            T[k] = clean(s)
        for r in Q:
            s = clean(r['exact words'])
            need(s in T[r['saved file']] and s+'zz' not in T[r['saved file']], 'not in its document: '+r['exact words'][:60])
        rows = [x.split('|') for x in (args.papers/'gqr_fec_2019_2020.psv').read_text().splitlines()]
        mine = sorted((x[4][6:]+'-'+x[4][:2]+'-'+x[4][3:5], str(int(float(x[5]))), x[7]) for x in rows if x[0] == 'C00701888')
        need(mine == sorted((r['day'], r['dollars'], r['FEC image number']) for r in U), 'the payments in the FEC file')
        marks = [sum(x[2] in k for x in rows) for k in (('DEM', 'DFL'), ('REP',), ('',))]
        need(marks == [int(r['payments']) for r in G] and sum(marks) == len(rows), 'the party marks')
        print(len(Q), 'quotations found in their documents,', len(U), 'payments added up again.')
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
        sys.exit('count: FAIL — '+str(exc))
