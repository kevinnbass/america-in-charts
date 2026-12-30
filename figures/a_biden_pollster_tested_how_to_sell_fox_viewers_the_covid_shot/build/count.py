"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its paper and adds up the payments again."""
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


def text(p, page=45):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', '-f', str(page), '-l', str(page), str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'</?(?:a|em|strong|i|b|span|sup)(?: [^>]*)?>', '', p.read_text(encoding='utf-8', errors='replace'))
    return clean(html.unescape(re.sub('<[^>]+>', ' ', s)))


def check(args):
    Q, G, F, C = [draw_card.table(n) for n in ('quotations', 'messages_and_groups', 'payments_39', 'what_was_counted')]
    n = {r['what']: int(r['count']) for r in C}
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    total, polls = sum(int(r['dollars']) for r in F), sum(int(r['dollars']) for r in F if r['purpose'] == 'POLLING')
    need(len({r['transaction'] for r in F}) == 39 and (total, polls) == (2241360, 1916000) == (n['dollars'], n['dollars for polling']), 'the payments')
    need(f'${total:,}' in page and f'${polls:,}' in page, 'the payments on the page')
    need(page.startswith('# A Biden pollster tested how to sell Fox viewers the COVID shot\n'), 'headline')
    need(len({r['message'] for r in G}) == 6 == n['messages tested'], 'six messages')
    need(sum(v[0] == '+' and not g.startswith('Everybody') for _, g, v, _ in (r.values() for r in G)) == 13 == n['groups with a plus number'], 'the groups')
    for m, g, v, w in (r.values() for r in G):
        need(f'| {m} | {g} | {v} |' in page, 'on the page: '+g)
        need(v[0] not in '+-' or re.search(re.escape(v)+'pp|by '+v[1:]+' percentage points', w), 'points: '+g)
    for r in Q:
        need(f"[{r['paper']}]({r['address']}) | \"{r['exact words']}\"" in page, 'on the page: '+r['what'])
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
            need(r['exact words'] in T[r['file']], 'not in the paper: '+r['exact words'][:60])
        need('zebra crossing' not in ' '.join(T.values()), 'control')
        s = T['civis_prn_spring.html']
        s = s[s.index('/PRNewswire/ --'):s.index('SOURCE Civis Analytics')]
        for r in G:
            need(r['exact words'] in s, 'not in the release: '+r['exact words'])
        for w in ('Republicans', 'Fox News', 'MSNBC', 'Democrats', 'White House', 'Biden'):
            need(s.count(w) == n[f'"{w}"'], 'counted again: '+w)
        with (args.papers/'fec_biden_for_president_to_civis_2019_2020.tsv').open(encoding='utf-8') as f:
            raw = list(csv.DictReader(f, delimiter='\t'))
        need([(r['amount'], r['purpose'], r['tran_id']) for r in raw] == [(r['dollars'], r['purpose'], r['transaction']) for r in F], 'the payments, row by row')
        print(len(Q), 'quotations and', len(G), 'results found,', len(F), 'payments added up again.')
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
