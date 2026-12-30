"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation, pair, percentage and sum in its document again."""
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
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def text(p, *options):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', *options, str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'</?(?:a|em|strong|i|b|span|sup)(?: [^>]*)?>', '', p.read_text(encoding='utf-8', errors='replace'))
    return clean(html.unescape(re.sub('<[^>]+>', ' ', s)))


def check(args):
    Q, P, F, M, C = [draw_card.table(n) for n in ('quotations', 'word_list', 'freedom_or_safety', 'money', 'what_was_counted')]
    n = {r['what']: int(r['count']) for r in C}
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A health foundation sold Republicans "choice" and then argued for mandates\n'), 'headline')
    need(len(P) == 12 == n['pairs of words in the guide'], 'twelve pairs')
    for r in P+F:
        need('| '+' | '.join(r.values())+' |' in page, 'on the page: '+' / '.join(r.values()))
    need(sum(int(r['personal freedom, percent']) > 50 for r in F) == n['groups in which most put personal freedom first'], 'the groups')
    for r in M:
        need(f"| {r['what']} | ${int(r['dollars']):,} | {r['when']} |" in page, 'sum on the page: '+r['what'])
    for r in Q:
        w = r['exact words']
        need(f"[{r['paper']}]({r['address']}) | "+(w if w[0] == '"' else '"'+w.replace('"', "'")+'"') in page, 'on the page: '+r['what'])
    for r in C:
        need(f"| {r['what']} | {int(r['count']):,} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {k: text(args.papers/k) for k in {r['file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in T[r['file']], 'not in the document: '+r['exact words'][:60])
        need('zebra crossing' not in ' '.join(T.values()), 'control')
        # page 4 as it is laid out: both halves of a pair on one line
        raw = subprocess.run(['pdftotext', '-layout', '-f', '4', '-l', '4', str(args.papers/'debeaumont_reptips.pdf'), '-'], capture_output=True, text=True, check=True).stdout
        lines = [re.split(r'\s{3,}', s.strip()) for s in raw.splitlines()]
        need([list(r.values()) for r in P] == [s for s in lines if len(s) == 2 and 'USE THESE' not in s[0]], 'the pairs, line by line')
        s = T['db_unvaccinated.pdf']
        s = s[s.index('PERSONAL FREEDOM PUBLIC SAFETY'):]
        key = {'All unvaccinated adults': 'All', 'Republicans': 'Rep', 'Independents': 'Ind', 'Democrats': 'Dem', 'Men': 'Male', 'Women': 'Female'}
        for r in F:
            g, a, b = r.values()
            need(re.search(rf'\b{key.get(g, g)} (\d+)% (\d+)%', s).groups() == (a, b), 'percent: '+g)
        x = (args.papers/'202233199349109723.xml').read_text(encoding='utf-8')
        for r, tag in zip(M, ('Expenses2Amt', 'CompensationAmt', 'FMVAssetsEOYAmt')):
            need(f"<{tag}>{r['dollars']}</{tag}>" in x, 'sum: '+r['what'])
        for w in ('Republican', 'Trump', 'Democrat', 'Biden voter'):
            need(T['debeaumont_reptips.pdf'].lower().count(w.lower()) == n[f"'{w}' in the guide"], 'counted again: '+w)
        print(len(Q), 'quotations,', len(P), 'pairs of words,', len(F), 'groups and', len(M), 'sums found again.')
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
