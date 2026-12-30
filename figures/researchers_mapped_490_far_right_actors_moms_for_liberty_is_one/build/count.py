"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts words and dollars again."""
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
TITLE = '490 names in a "far-right network". Moms for Liberty is one.'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def squeeze(s):
    """letters only comparable: no tags, one kind of quotation mark, no blanks or hyphens (words split at a line end)"""
    s = re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)
    s = html.unescape(re.sub('<[^>]+>', ' ', s))
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'[\s\u00ad-]+', '', s)


def words(pages, word):
    s = re.sub(r'http\S+', '', '\n'.join(pages))
    return len(re.findall(word, re.sub(r'-\s*\n\s*', '-', s), re.I))


def check(args):
    Q, C, M = [draw_card.table(n) for n in ('quotations', 'counts', 'money')]
    n = {r['key']: int(r['number']) for r in C}
    m = {r['key']: int(r['dollars']) for r in M}
    need(len(Q) == 29 and len({r['key'] for r in Q}) == 29, '29 quotations')
    need((n['network'], n['core'], n['articles'], n['right_text'], n['left_text'], n['right_title'], n['right_boxes'], n['right_notes']) == (490, 64, 75, 18, 0, 1, 2, 8), 'the counts')
    need(m == {'paid': 120138, 'later': 254859, 'website': 375000, 'report': 75000} and m['paid']+m['later'] == 374997, 'the money')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    for k in ('map490', 'map490b', 'map490c', 'purpose', 'churches', 'parents', 'lessons', 'algorithms', 'shared', 'separate', 'tease', 'meaning', 'website'):
        need(next(r['exact words'] for r in Q if r['key'] == k) in page, 'on the page: '+k)
    for v in ('$120,138', '$254,859', '$374,997', '$375,000', '$75,000'):
        need(v in page, v)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t'))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        where = {r['address']: r['file'] for r in reversed(S) if not r['file'].endswith('.pdf') and not r['address'].startswith('tables/')}
        text = {f: (args.papers/f).read_text(encoding='utf-8', errors='replace') for f in where.values()}
        for r in Q:
            s = squeeze(text[where[r['address']]])
            need(squeeze(r['exact words']) in s and squeeze(r['exact words'])+'zz' not in s, 'not in its document: '+r['key'])
        P = text['nepc_memo.txt'].split('\f')
        need(words(P[3:8], 'right-wing') == n['right_text']+n['right_title'], 'right-wing, pages 4 to 8')
        need(words([P[3].split('Introduction')[0]], 'right-wing') == n['right_title'], 'right-wing, title')
        need(words(P[8:14], 'right-wing') == n['right_notes'] and words(P, 'left-wing') == 0, 'right-wing in the notes, left-wing')
        x = text['202642939349100734_public.xml']
        got = [(k, int(a)) for k, a in re.findall(r'(?s)<(GrantOrContri\w+)>(?:(?!</GrantOrContri\w+Grp>).)*?FAR-RIGHT MOVEMENTS IN EDUCATION</GrantOrContributionPurposeTxt>\s*<Amt>(\d+)</Amt>', x)]
        need(sorted(a for _, a in got) == [m['paid'], m['later']], 'the two lines of the tax return')
        need(squeeze('$375,000 from the Spencer Foundation') in squeeze(text['usc_awards.html']), '$375,000')
        print(len(Q), 'quotations found in their documents; words and dollars counted again.')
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
