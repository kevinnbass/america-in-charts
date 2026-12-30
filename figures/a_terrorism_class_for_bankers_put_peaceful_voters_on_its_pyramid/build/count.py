"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, counts the slides again and cuts the passages again."""
import argparse
import csv
import datetime
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import crops
import draw_card
ROOT = Path(__file__).resolve().parent.parent
SLIDES = 'bankers_webinar_slides_20220928.pdf'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def text(p):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'(?s)<(script|style).*?</\1>', '', p.read_text(encoding='utf-8', errors='replace'))
    return clean(html.unescape(re.sub('<[^>]+>', ' ', s)))


def same(path, im):
    with Image.open(path) as saved:
        need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+path.name)


def check(args):
    Q, G, S, C = [draw_card.table(n) for n in ('quotations', 'the_four_groups', 'all_23_slides', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A terrorism class for bankers put peaceful voters on its pyramid\n\n!['), 'headline')
    n = {r['what']: int(r['count']) for r in C}
    need(len(S) == 23 == n['slides'] and [int(r['slide']) for r in S] == list(range(1, 24)), 'the slides')
    for col, key in (('the pyramid', 'the pyramid'), ('the six steps', 'the six steps'), ('First Amendment', "'First Amendment'"), ('Mar-a-Lago', "'Mar-a-Lago'")):
        need(sum(r[col] == 'yes' for r in S) == n[key], 'count: '+key)
    need((datetime.date(2022, 9, 28)-datetime.date(2022, 8, 8)).days == n['days from the search of Mar-a-Lago to the class'], 'days')
    words = {r['exact words'] for r in Q}
    for r in G:
        for k in ('who they are, slide 17', 'warning signs, slide 20', 'a second one'):
            need(not r[k] or r[k] in words, 'group: '+r[k])
            need(r[k] in page, 'on the page: '+r[k])
    for r in Q:
        need(f"[{r['document']}]({r['address']}) | \"{r['exact words']}\" |" in page, 'on the page: '+r['exact words'][:60])
    for r in C:
        need(f"| {r['what']} | {r['count']} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    for r in S:
        need(f"| {r['slide']} | {r['page of the appendix']} | {r['title']} |" in page, 'slide on the page: '+r['slide'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {k: text(args.papers/k) for k in {r['file'] for r in Q} if k != SLIDES}
        typed = {int(k): (a, clean(a+' '+b)) for k, a, b in re.findall(r'(?m)^== (\d+) \| (.*)\n(.*)$', (args.papers/'slides_typed.txt').read_text(encoding='utf-8'))}
        for r in Q:
            m = re.search(r'slide (\d+), page (\d+)', r['document'])
            need(r['exact words'] in (typed[int(m[1])][1] if r['file'] == SLIDES else T[r['file']]), 'not in the document: '+r['exact words'][:60])
        need('zebra crossing' not in ' '.join(list(T.values())+[b for _, b in typed.values()]), 'control')
        for r in S:
            need(typed[int(r['slide'])][0] == r['title'], 'title of slide '+r['slide'])
        for key, p in (("'First Amendment'", 'first amendment'), ("'vote' or 'rallies'", r'\bvote|\brall(y|ies)\b'), ("'Mar-a-Lago'", 'mar-a-lago'),
                       ("'conservative', 'liberal', 'Republican' or 'Democrat'", 'conservative|liberal|republican|democrat'), ("'right-wing' or 'left-wing'", '(right|left)[- ]wing'), ('the pyramid', r'\[pyramid\]'), ('the six steps', r'\[steps\]')):
            need(sum(bool(re.search(p, b, re.I)) for _, b in typed.values()) == n[key], 'counted again: '+key)
        need(sum('Radicalization' in a for a, _ in typed.values()) == n["'Radicalization' in the title"], 'counted again: titles')
        for name, im in crops.cut(args.papers/SLIDES):
            same(ROOT/'build/crops'/name, im)
        print(len(Q), 'quotations,', len(S), 'slides and', len(crops.CUTS), 'cut-outs found again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        same(ROOT/name, im)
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
