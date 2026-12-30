"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds up the money again."""
import argparse
import csv
import hashlib
import html
import json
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
    s = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)))
    for a, b in (('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'grants', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# TV study: more transgender characters, less "disgust" among conservatives\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1100, 'headline or ALT')
    for r in Q:
        need('"'+r['exact words']+'"' in page, 'quotation on the page: '+r['key'])
    K, N = {r['key']: r['exact words'] for r in Q}, {r['what']: int(r['number']) for r in C}
    asked, saw = map(int, re.search(r'the (\d+) viewers in our study, (\d+) had', K['viewers']).groups())
    need([asked, saw, asked-saw] == [N['Viewers of the show who were asked'], N['Of them, viewers who saw the episode'], N['Of them, viewers who saw only an earlier episode']], 'the viewers')
    need(f"only {N['Minutes of the storyline']} minutes" in K['minutes'], 'the minutes')
    money = [int(g['dollars awarded']) for g in G]
    need(sum(money[:3]) == money[3] == N['Dollars awarded by the CDC on three grants'] and len(money) == 4, 'the sum')
    need(all(f'${v:,}' in page for v in money), 'the sums on the page')
    need(money[3]-N['Dollars in the single entries from July 2008 on'] == N['Dollars of the first grant before July 2008'], 'the second count')
    for r in C:
        need(f"| {r['what']} | {int(r['number']):,} |" in page, 'count on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        X = {f: clean((args.papers/f).read_text(encoding='utf-8')) for f in {r['saved file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in X[r['saved file']] and r['exact words']+'zz' not in X[r['saved file']], 'not in its document: '+r['key'])
        for g in G[:3]:
            j = json.loads((args.papers/(g['grant']+'.json')).read_text(encoding='utf-8'))
            need((int(j['total_obligation']), j['description'], j['period_of_performance']['start_date'], j['period_of_performance']['end_date'], j['recipient']['recipient_name']) == (int(g['dollars awarded']), g['title in the record'], g['from'], g['until'], g['recipient']), 'the record '+g['grant'])
        L = [x.split(' | ') for x in (args.papers/'cdc_tx.txt').read_text(encoding='utf-8').splitlines() if x.count(' | ') >= 4]
        need(len(L) == 39 and {x[1] for x in L} == {g['grant'] for g in G[:3]} and round(sum(float(x[-1]) for x in L)) == N['Dollars in the single entries from July 2008 on'], 'the single entries')
        s = X['usc_trans.html']
        s = s[s.index('In 2014, Time magazine'):s.index('how the public responds to media representations')].lower()
        for what, stems in (('"conservative" or "conservatism"', ('conservative', 'conservatism')), ('"liberal"', ('liberal',)), ('"disgust"', ('disgust',))):
            need(sum(s.count(k) for k in stems) == N['Times the study page says '+what], 'counted again: '+what)
        print(len(Q), 'quotations found, the money added up again.')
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
    except (ValueError, KeyError, AttributeError) as exc:
        sys.exit('count: FAIL: '+str(exc))
