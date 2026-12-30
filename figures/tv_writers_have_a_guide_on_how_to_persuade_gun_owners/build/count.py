"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every passage in its document and counts the words and the tips again."""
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


def tight(s):
    """no spaces at all: the words of the PDF lose some of them"""
    return re.sub(r'\s', '', s).replace('\u2019', "'")


def visible(s):
    s = re.sub(r'<(script|style|head|noscript)\b.*?</\1>', ' ', s, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<!--.*?-->', '', s, flags=re.S)))


def check(args):
    Q, C, S = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'the_three_clips')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    title = 'TV writers have a guide on how to persuade gun owners'
    need(page.startswith('# '+title+'\n') and 'Title: '+title+'.' in alt and len(alt) < 1000, 'headline or ALT')
    need(all('"'+r['exact words']+'"' in page for r in Q), 'a passage of the table is not on the page')
    need(all(f"| {r['what']} | {r['in the guide'] or '–'} | {r['in the report'] or '–'} |" in page for r in C), 'the counts on the page')
    need(all(r['what changed against the clip without a gun'] in page for r in S), 'the clips on the page')
    n = {r['what']: r for r in C}
    tips, lock = [int(n[k]['in the guide']) for k in ('main tips on page 10 of the guide', 'of them with the words lock or storage')]
    need(lock*2 > tips and f'Of the {tips} main tips on page 10, {lock} speak' in page, 'most of the tips')
    need(all(n[k]['in the guide'] == n[k]['in the report'] == '0' for k in ('conservative', 'liberal', 'Republican', 'Democrat')), 'no party')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        src = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in src:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['address']: (args.papers/r['file']).read_text(encoding='utf-8') for r in src if r['file'].endswith(('.txt', '.xml'))}
        for r in Q:
            s, t = tight(r['exact words']), tight(T[r['address']])
            need(s in t and s+'zz' not in t, 'not in its document: '+r['exact words'][:70])
        grant = next(r for r in Q if r['about'] == 'the money')
        need(tight(f"<CashGrantAmt>{grant['place'].split()[2]}</CashGrantAmt><PurposeOfGrantTxt>{grant['exact words']}<") in tight(T[grant['address']]), 'the grant')
        guide, report = [next(T[r['address']] for r in Q if r['document'].startswith(k)) for k in ('Trigger', 'Shooting')]
        for r in C:
            if r['in the report']:
                w = tight(r['what']).lower()
                a = [tight(t).lower().count(w) for t in (guide, report)]
                need([str(v) for v in a] == [r['in the guide'], r['in the report']], f"counted again: {r['what']}: {a}")
        saved = visible((args.papers/'everytown_report.html').read_text(encoding='utf-8'))
        need(tight(saved).lower().count('gunowner') == int(n['gun owner']['in the report']), 'gun owner in the saved web page')
        a = guide[guide.index('THE SOLUTION ON SCREEN'):guide.index('Gun safety represents a largely untapped')]
        lines = re.split(r'(?:^|\s)z\s', a)
        need([len(lines), sum('lock' in x.lower() or 'storage' in x.lower() for x in lines)] == [tips, lock], 'the tips, counted again')
        print(len(Q), 'passages found; words and tips counted again.')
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
