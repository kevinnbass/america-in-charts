"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words again."""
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
FILES = {'Peace': 'taol_impact.pdf', 'Wikip': 'wiki_disney.html', 'PBS, ': 'pbs_armor.html'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    for a, b in (('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\ufb01', 'fi'), ('\ufb02', 'fl'), ('\u00a0', ' ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def pdf(p, *more):
    return subprocess.run(['pdftotext', *more, str(p), '-'], capture_output=True, text=True, check=True).stdout


def check(args):
    Q, S, G, N = [draw_card.table(n) for n in ('quotations', 'stars', 'grants', 'words_in_the_report')]
    need(len(Q) == 29 and len(S) == 6 and len(G) == 3 and len(N) == 7, 'rows')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# A Disney heiress\'s film plan for evangelicals: "Go Where Liberals Can\'t"\n') and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['star']} | {r['words of the report, page 11']} |" in page for r in S), 'the stars')
    need(all(f"| {r['words']} | {r['times']} |" in page for r in N), 'the words')
    need(all(f"| {r['giver']} | {r['tax year']} | {int(r['dollars']):,} | {r['purpose on the return']} |" in page for r in G), 'the grants')
    need(sum(int(r['dollars']) for r in G if r['giver'].startswith('Everytown')) == 250000 and '$250,000' in page, 'the two grants')
    said = clean(' '.join(r['exact words'] for r in Q))
    for row in re.findall(r'^\| (\d+) \| [^|]+ \| "(.+)" \|$', page, re.M):
        need(any(r['page'] == row[0] and clean(row[1]) in clean(r['exact words']) for r in Q), 'not in the table: '+row[1][:60])
    need(all(clean(z) in said for z in ('12 states and 58 congressional districts', 'by request only', 'to avoid alienating evangelical groups', 'exclusively evangelical, conservative Christian.', "our goals weren't explicitly political", 'a private page for pastors to view the entire film')), 'words on the card')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        whole, P = args.papers/'taol_impact.pdf', {}
        for r in Q:
            k = (r['document'][:5], r['page'])
            if k not in P:
                p = args.papers/FILES[k[0]]
                P[k] = clean(pdf(p, '-f', k[1], '-l', k[1])) if k[1] else clean(html.unescape(re.sub(r'\[\d+\]', '', re.sub('<[^>]+>', '', p.read_text(encoding='utf-8')))))
            need(clean(r['exact words']) in P[k], 'not on its page: '+r['exact words'][:60])
        need('Go Where Conservatives' not in P['Peace', '7'], 'control')
        eleven = clean(pdf(whole, '-f', '11', '-l', '11'))
        need(all(r['words of the report, page 11'] in eleven for r in S), 'the stars on page 11')
        t = pdf(whole)
        need(t.count('\f') == 72, '72 pages')
        for r in N:
            need(len(re.findall(r['rule'].split('; ', 1)[1], t, re.I)) == int(r['times']), 'counted again: '+r['words'])
        rows = (args.papers/'everytown_rows.tsv').read_text(encoding='utf-8').splitlines()
        for r in G:
            if r['giver'].startswith('Everytown'):
                need(any(x.startswith(r['return']+'\t') and '\t'+r['dollars']+'\t'+r['purpose on the return'].upper() in x for x in rows), r['return'])
        print(len(Q), 'quotations found, words counted again on 72 pages.')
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
