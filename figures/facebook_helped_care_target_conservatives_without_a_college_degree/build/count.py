"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved page and counts the words again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
RULES = {'conservative': r'\bconservatives?\b', 'evangelical': r'\bevangelicals?\b', 'Republican': r'\brepublicans?\b', 'liberal': r'\bliberals?\b',
         'progressive': r'\bprogressives?\b', 'Democrat': r'\bdemocrat(s|ic)?\b', 'vaccine': r'\bvaccin'}
EIGHT = ['care_16913', 'care_17947', 'care_18439', 'care_18543', 'care_20582', 'care_20469', 'care_21344', 'care_21931']


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    """the visible words of a saved web page"""
    s = re.sub(r'(?s)<!--.*?-->|<(script|style|noscript)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    s = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))
    return re.sub(r' ([,.):;])', r'\1', s)


def check(args):
    Q, S, W = [draw_card.table(n) for n in ('quotations', 'the_series', 'words_on_the_eight_pages')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Facebook helped CARE target conservatives without a college degree\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    Z = {r['what']: r['exact words'] for r in Q}
    need(len(Z) == len(Q) == 35 and all(r['exact words'] in page for r in Q), 'the quotations on the page')
    ser = {r['series']: r for r in S}
    need(len(ser) == len(S) == 7 and [r['series'] for r in S if r['politically conservative'] == 'yes'] == ['Seven veterans', 'Vaccine myths', 'Women who had doubted'], 'the seven series')
    for name, col, key, word in (('First series', 'people reached', 'ads donated in spring', '{} people'), ('First series', 'ads donated', 'ads donated in spring', '{} in ad credits'),
                                 ('Faith leaders, doctors, celebrities', 'ads donated', 'ads donated in July', '{} in ad credits'), ('Seven veterans', 'people reached', 'reach of the veterans', '{} people')):
        need(word.format(ser[name][col]) in Z[key], 'a number of the series: '+name+', '+col)
    need('reach 2M people' in Z['ads donated in July'] and ser['Faith leaders, doctors, celebrities']['people reached'] == '2 million', 'the reach in July')

    def day(s):
        a = date.fromisoformat(s)
        return f'{a:%B} {a.day}'
    a, b, c = [(day(ser[k]['first day']), day(ser[k]['last day'])) for k in ('Seven veterans', 'Vaccine myths', 'Women who had doubted')]
    need(f'launched {a[0]} and ran through {a[1]}, 2021' in Z['the days of the veterans'] and f"{b[0]} – {b[1].split()[1]}, 2021" in Z['the days of the myths'] and f'{c[0]} – {c[1]}, 2021' in Z['the days of that series'], 'the days of the series')
    for r in S:
        need(f"| {r['shown to']} | {r['people reached']} | {r['ads donated']} |" in page, 'the series on the page: '+r['series'])
    for r in W:
        need(int(r['times']) == sum(int(v) for k, v in r.items() if k not in ('word', 'times')) and f"| {r['word']} | {r['times']} |" in page, 'the count on the page: '+r['word'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {f: text(args.papers/f) for f in {r['file'] for r in Q} | {k+'.html' for k in EIGHT}}
        for r in Q:
            need(r['exact words'] in T[r['file']] and r['exact words']+'zz' not in T[r['file']], 'quotation: '+r['what'])
        for r in W:
            n = [len(re.findall(RULES[r['word']], T[k+'.html'], re.I)) for k in EIGHT]
            need([int(v) for k, v in r.items() if k not in ('word', 'times')] == n, 'the words, counted again: '+r['word'])
        f, m = T['care_18543.html'], T['care_16913.html']
        need(all(s in f for s in ('July 22 – August 9, 2021', 'July 28 – August 18, 2021', 'In July, CARE USA ran a series', '25–34-year-old men and 35–44-year-old women', 'targeted men and women 18-65')) and 'From April 9th to May 7th, 2021' in m, 'the days of spring and summer')
        need('Originally, these were slated to run in August' in T['care_20469.html'] and '+2.3pts' in T['care_20582.html'] and 'comment moderation' in m, 'the points against')
        print(len(Q), 'quotations found, eight pages counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the picture differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, 'manifest: '+k)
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
