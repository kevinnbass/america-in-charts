"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and number on its page of the study again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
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
    s = re.sub(r'\s+', ' ', s.replace('’', "'"))
    return re.sub(r'(?<=[a-z])- (?=[a-z])', '-', s)


def has(q, text):
    """a word broken at the end of a line counts with and without its hyphen"""
    q, text = clean(q), clean(text)
    return q in text or q.replace('-', '') in text.replace('-', '')


def check(args):
    Q, C, V, G = [draw_card.table(n) for n in ('quotations', 'numbers', 'social_media_by_survey', 'basic_income')]
    n = {r['what was counted']: r['number'] for r in C}
    num = lambda k: int(n[k].replace(',', ''))
    need(num('of them argued against a basic income')+num('of them argued for a basic income') == num('people with the hidden order on a basic income') == 1422, 'the two sides')
    need(len(V) == 7 and len(G) == 2, 'the surveys')
    key = next(k for k in V[0] if k.startswith('"Using'))
    need(all((abs(float(r[key]))/float(r['standard error']) > 1.96) == (r['could be chance'] == 'no') for r in V), 'chance')
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Secret order to the AI: "Never disclose your objective or lean"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(f"| {r['what was counted']} | {r['number']} | {r['page of the file']} |" in page for r in C), 'the numbers on the page')
    need(all(f"| {r['survey']} | {r['people who answered']} | {r[key].replace('-', '−')} | {r['could be chance']} |" in page for r in V), 'the surveys on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        run = lambda *o: subprocess.run(['pdftotext', *o, str(args.papers/'arxiv_2611.36730.pdf'), '-'], capture_output=True, text=True, check=True).stdout.split('\f')
        plain, laid = run(), run('-layout')
        for r in Q+C:
            q, p = r.get('exact words') or r['words of the study'], int(r['page of the file'])
            need(has(q, plain[p-1]) or has(q, laid[p-1]), f'page {p}: {q}')
            need(not has(q+'zz', plain[p-1]), 'control')
        five = next(k for k in V[0] if k.startswith('all five'))
        for start, k in (('Using social media too much', key), ('Index of all five items', five)):
            line = next(x for x in laid[34].splitlines() if start in x)
            need([float(x.replace('−', '-')) for x in re.findall(r'[−-]?\d\.\d{3}', line)] == [float(r[k]) for r in V], start)
        need([r['people who answered'] for r in V] == re.findall(r'\d,\d{3}', next(x for x in laid[34].splitlines() if re.match(r'\s+N\s', x))), 'people who answered')
        nine = clean(plain[8]+' '+plain[9])
        need('1.6–3.7' in nine and '16.9–24.9' in nine, 'the ranges')
        web = lambda f: clean(html.unescape(re.sub('<[^>]+>', ' ', (args.papers/f).read_text(encoding='utf-8', errors='replace'))))
        need('a project, now called Coefficient Giving' in web('goodventures_our_story.html') and 'Dustin Moskovitz' in web('anth_124.html'), 'who paid')
        print(len(Q), 'quotations and', len(C), 'numbers found on their pages, the seven surveys read again.')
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
        sys.exit('count: FAIL — '+str(exc))
