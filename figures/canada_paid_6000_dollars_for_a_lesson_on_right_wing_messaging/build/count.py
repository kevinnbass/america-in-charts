"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and searches the firm's filings again."""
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
RULES = {'right-wing or right wing': r'right[\s-]*wing', 'conservative': 'conservative', 'slant': 'slant', 'left-wing or left wing': r'left[\s-]*wing',
         'Republican': 'republican', 'Democrat': 'democrat', 'media or media training (control)': r'\bmedia\b'}
CANADA = '7433-Exhibit-AB-20250505-4.pdf'
PAID = 'dollars received, by the report'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def tight(s):
    """without spaces: the text under the scans breaks words"""
    return re.sub(r'\s+', '', html.unescape(s)).replace('\u2019', "'")


def text(p, page='', layout=False):
    if p.suffix == '.html':
        return re.sub('<[^>]+>', '', p.read_text(encoding='utf-8', errors='replace'))
    cut = ['-f', page, '-l', page] if page else []
    return subprocess.run(['pdftotext', *(['-layout'] if layout else []), *cut, str(p), '-'], capture_output=True, text=True, check=True).stdout


def check(args):
    Q, C, S = [draw_card.table(n) for n in ('quotations', 'eight_clients', 'the_firms_filings_searched')]
    need(len(Q) == 13 and len(C) == 8 and len(S) == 29 and len({r['file'] for r in S}) == 29, 'rows of the tables')
    need([r['client'] for r in C if int(r[PAID])] == ['Embassy of Canada'] and sum(int(r[PAID]) for r in C) == 6000, 'who paid')
    side = [k for k in RULES if 'control' not in k]
    need([r['file'] for r in S if any(int(r[k]) for k in side)] == [CANADA], 'only one filing names a side')
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Canada paid $6,000 for a lesson on right-wing messaging\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q[:4]) and all(r['words of its filing on the job'] in page for r in C), 'quotations on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = tight(text(args.papers/r['file'], r['page of the PDF'], layout=r['page of the PDF'] == '5'))
            need(tight(r['exact words']) in s, 'not found: '+r['exact words'])
            need(tight(r['exact words'])+'zz' not in s, 'control')
        report = args.papers/'7433-Supplemental-Statement-20250829-2.pdf'
        jobs, money = tight(text(report, '4', True)).lower(), tight(text(report, '13', True)).lower()
        for r in C:
            n = tight(r['name in the report']).lower()
            need(n+'mediatraining' in jobs, 'item 11: '+r['client'])
            need(int(r[PAID]) or n+':'+tight(r['words of the report on the money']) in money, 'item 14: '+r['client'])
            s = tight(text(args.papers/r['file']))
            need(tight(r['words of its filing on the job']) in s, 'filing: '+r['client'])
        for r in S:
            s = text(args.papers/r['file'])
            for k, rule in RULES.items():
                need(len(re.findall(rule, s, re.I)) == int(r[k]), 'counted again: '+r['file']+', '+k)
        print(len(Q)+len(C), 'quotations found,', len(S), 'filings searched again.')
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
