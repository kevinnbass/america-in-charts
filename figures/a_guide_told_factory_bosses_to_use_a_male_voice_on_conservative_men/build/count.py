"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words of the guide again."""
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
TITLE = 'Guide tells factory bosses: "Use a male voice" on conservative men'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(re.sub('<[^>]+>', ' ', s)).replace('\u200b', '').replace('\u2019', "'").replace('\u2022', ' ')
    return re.sub(r'\s+', ' ', re.sub(r'(?<=[a-z])-\s*(?=[a-z])', '', s))  # words divided at the end of a line


def check(args):
    Q, T, K = [draw_card.table(n) for n in ('quotations', 'the_test', 'what_was_counted')]
    k = {r['what']: (r['number'], r['on pages']) for r in K}
    need(k['male voice'] == ('1', '28') and k['urinal'] == ('2', '23, 28') and k['conservative or conservatives'][0] == '9' and k['liberal or liberals'][0] == '0', 'the words counted')
    need([(r['politics'], r['percent who would get the shot']) for r in T] == [('conservative', '81.4'), ('conservative', '73.7'), ('conservative', '60.6'), ('moderate', '83.0'), ('moderate', '82.1')], 'the test')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt, 'headline')
    need(all(f"| {r['percent who would get the shot']} |" in page for r in T), 'the test on the page')
    need(all(r['exact words'] in page for r in Q), 'the quotations on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        raw = {f: (args.papers/f).read_text(encoding='utf-8', errors='replace') for f in {r['saved file'] for r in Q}}
        pages = {f: s.split('\f') for f, s in raw.items()}
        for r in Q:
            m = re.fullmatch(r'page (\d+)', r['place'])
            text = clean(pages[r['saved file']][int(m[1])-1] if m else raw[r['saved file']])
            w = clean(r['exact words'])
            need(w in text and w+'zz' not in text, 'not found: '+w[:60])
        guide = pages['mi_uf_guide.plain.txt'][:64]
        for what, stem in (('male voice', r'male voice\b'), ('urinal', r'urinal'), ('conservative or conservatives', r'conservatives?\b'), ('liberal or liberals', r'liberals?\b'), ('Republican or Republicans', r'republicans?\b'), ('Democrat, Democrats or Democratic', r'democrat(?:s|ic)?\b'), ('progressive or progressives', r'progressives?\b'), ('erectile dysfunction', r'erectile dysfunction')):
            n = [len(re.findall(r'\b'+stem, re.sub(r'\s+', ' ', p).lower())) for p in guide]
            on = ', '.join(f'{i} ({x})' if x > 1 else str(i) for i, x in enumerate(n, 1) if x)
            need((str(sum(n)), on) == k[what], 'counted again: '+what)
        study = clean(raw['witus_plos.txt'])
        need(all(r['percent who would get the shot']+'%' in study for r in T), 'the test, read again')
        print(len(Q), 'quotations found, the words of the guide counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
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
