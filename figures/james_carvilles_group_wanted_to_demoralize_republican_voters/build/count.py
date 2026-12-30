"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the 14 documents again (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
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


def plain(s):
    for a, b in ('\u2019\'', '\u2018\'', '\u201c"', '\u201d"'):
        s = s.replace(a, b)
    return s


def pages(p):
    """every page twice: a hyphen at the end of a line dropped, and kept"""
    s = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    return [[re.sub(r'\s+', ' ', re.sub(r'-[ \t]*\n\s*', k, plain(x))) for k in ('', '-')] for x in s.split('\f')]


def web(p):
    s = re.sub('</?(?:a|em|strong|i|b|span)(?: [^>]*)?>', '', p.read_text(encoding='utf-8', errors='replace'))
    return plain(re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))))


def check(args):
    Q, C, S, A = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'all_7_times', 'all_14_documents')]
    N = {r['what']: int(r['count']) for r in C}
    need(len(A) == N['documents'] == 14 and [sum(r['kind'] == k for r in A) for k in ('memo', 'slides')] == [11, 3], 'the documents')
    need(sum(int(r['demoralize and its forms']) for r in A) == len(S) == N['demoralize and its forms'] == 7, 'seven times')
    need(all(re.search('demoraliz', r['exact words'], re.I) for r in S) and sum(r['about'] == 'Republicans' for r in S) == N['of these, about Republicans'] == 7 and N['of these, about Democrats'] == 0, 'about whom')
    need(sum(r['demoralize and its forms'] != '0' for r in A) == N['documents with a hit'] and sum(r['turnout'] != '0' for r in A) == N['documents with the word turnout'], 'documents with a hit')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# James Carville\'s group wanted to "demoralize" Republican voters\n') and len(alt) < 1100, 'headline or ALT')
    for T, keys in ((Q, ('what', 'planner', 'document and place', 'address', 'exact words', 'day')), (C, ('what', 'count', 'rule')), (S, ('day', 'place', 'exact words', 'about', 'address')), (A, ('day', 'title', 'signed by', 'address'))):
        for r in T:
            need(any(x.startswith('| ') and all(r[k] in x for k in keys) for x in page.splitlines()), 'row on the page: '+r[keys[0]])
    need(all(f"| {r['signed by']} | {r['demoralize and its forms']} | {r['turnout']} |" in page for r in A), 'the 14 documents on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        with ThreadPoolExecutor(4) as pool:
            P = dict(zip([r['file'] for r in A], pool.map(lambda r: pages(args.papers/r['file']), A)))
        for r in Q+S:
            s = P[r['file']][int(r['PDF page'])-1] if r['file'] in P else [web(args.papers/r['file'])]
            need(any(r['exact words'] in x for x in s) and not any(r['exact words']+'zz' in x for x in s), 'quotation: '+r['exact words'][:60])
        for r in A:
            for k, rule in (('demoralize and its forms', 'demorali[sz]'), ('turnout', 'turnout')):
                need(sum(len(re.findall(rule, x[0], re.I)) for x in P[r['file']]) == int(r[k]), k+' in '+r['file'])
        s = (args.papers/'priorities_usa_990_2018.xml').read_text(encoding='utf-8-sig')
        need(re.search(r'<RecipientEIN>522146456</RecipientEIN>\s*<IRCSectionDesc>[^<]*</IRCSectionDesc>\s*<CashGrantAmt>211471<', s) and '$211,471' in page, 'the gift')
        print(len(Q)+len(S), 'quotations found, 14 documents counted again.')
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
