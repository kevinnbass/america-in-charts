"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
TEXTS = ('epic_aha.txt', 'epic_che.txt', 'digitalhealthnews.txt', 'nih_award_10165067.csv', 'protocol_pmc9694908.txt', 'northwell_education_2025.txt', 'ny_governor.txt', 'nraila_2020.txt')
RULES = (('SAFE Act', r'\bsafe act\b'), ('gun control', r'\bgun[- ]control\b'), ('extreme risk protection', r'\bextreme risk protection\b'), ('gun lock', r'\bgun[- ]?locks?\b'), ('voluntary', r'\bvoluntary\b'), ('firearm', r'\bfirearms?\b'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(s).replace('\u00ad', '')
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def read(p):
    s = p.read_text(encoding='utf-8')
    return clean(re.sub(r'<[^>]+>', ' ', s) if p.suffix == '.html' else s)


def counted(text, rule):
    return len(re.findall(rule, text, re.I))


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    Q, N, L, M = [draw_card.table(n) for n in ('quotations', 'words_counted', 'the_staff_slide', 'money')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Epic put a gun question into hospital software for 325 million patients\n'), 'headline')
    need(len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'ALT')
    for r in Q:
        need(r['exact words'] in page, 'not on the page: '+r['key'])
    for r in L:
        need(f"| {r['side']} | {r['words']} |" in page, 'slide on the page: '+r['words'])
    for r in M:
        need(f"| {r['who']} | ${int(r['dollars']):,} | {r['year']} |" in page, 'money on the page: '+r['who'])
    docs = list(dict.fromkeys(r['document'] for r in N))
    for d in docs:
        need(f'| {d} | '+' | '.join(r['times'] for r in N if r['document'] == d)+' |' in page, 'counts on the page: '+d)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        F = {r['file']: read(args.papers/r['file']) for r in S if r['file'].endswith(('.txt', '.csv', '.html')) and not r['address'].startswith('tables/')}
        found = [r for r in Q if r['file'] in F]
        for r in found:
            need(clean(r['exact words']) in F[r['file']] and clean(r['exact words'])+'zz' not in F[r['file']], 'quotation: '+r['key'])
        need({r['key'] for r in Q if r['file'] not in F} == {'board', 'record'}, 'the words on the chart')
        need([(r['file'], r['words'], r['rule']) for r in N] == [(f, n, x) for f in TEXTS for n, x in RULES], 'the rules')
        for r in N:
            need(counted(F[r['file']], r['rule']) == int(r['times']), 'counted again: '+r['file']+', '+r['words'])
        with (args.papers/'nih_award_10165067.csv').open(encoding='utf-8', newline='') as f:
            need([float(r['award_amount']) for r in csv.DictReader(f)] == [float(M[0]['dollars'])], 'the award')
        need(f"${int(M[1]['dollars'])/1e6:.1f} million investment" in F['ny_governor.txt'], 'the money of New York')
        print(len(found), 'quotations found,', len(N), 'counts made again. The slide and the chart are pictures: checked by their hash.')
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
        sys.exit('count: FAIL: '+str(exc))
