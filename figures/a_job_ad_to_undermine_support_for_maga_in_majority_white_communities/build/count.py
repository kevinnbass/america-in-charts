"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation, counts every word and adds up every gift again."""
import argparse
import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
SUMS = {'Lilly Endowment': 1250000, 'W.K. Kellogg Foundation': 1200000, 'Ford Foundation': 900000, 'Hewlett Foundation': 220000}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        while b := f.read(1 << 20):
            h.update(b)
    return h.hexdigest()


def clean(p):
    s = re.sub(r'<(script|style).*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'), flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'")


def papers(P, Q, W, B, G, C):
    text = {f: clean(P/f) for f in {r['file'] for r in Q+W}}
    for r in Q:
        need(r['exact words'] in text[r['file']] and r['exact words']+'zz' not in text[r['file']], 'not in its document: '+r['exact words'][:60])
    for r in W:
        t = text[r['file']]
        need([str(n) for n in (len(re.findall('maga', t, re.I)), len(re.findall('undermine', t, re.I)), t.count(r['control word']))] == [r['times MAGA'], r['times undermine'], r['times control word']], 'counted again: '+r['document'])
    for f in {r['file'] for r in G}:
        x, found = (P/f).read_text(encoding='utf-8'), []
        for tag, kind in (('GrantOrContributionPdDurYrGrp', 'paid'), ('GrantOrContriApprvForFutGrp', 'approved for later')):
            found += [(kind, re.search(r'<Amt>(\d+)', m)[1]) for m in re.findall(f'<{tag}>(.*?)</{tag}>', x, re.S) if 'SHOWING UP FOR RACIAL JUSTICE' in m.upper()]
        need(sorted(found) == sorted((r['paid or approved'], r['dollars']) for r in G if r['file'] == f), 'gifts in '+f)
    need(re.search('<ExpenseAmt>'+C['dollars']+r'</ExpenseAmt>.{0,300}?<Desc>Southern Crossroads and Appalachian', (P/(C['IRS file']+'.xml')).read_text(encoding='utf-8'), re.S), 'the cost of the program')
    for r in B:
        A = {}
        with (P/r['file']).open(encoding='utf-8') as f:
            for line in f:
                j = json.loads(line)
                A[j['url']] = re.sub(r'\s+', ' ', j['text']).lower()
        need([len(A), sum('undermine support' in s for s in A.values()), sum('policy' in s for s in A.values())] == [int(r[k]) for k in ('ads in the set', 'ads with undermine support', 'control: ads with policy')], 'the board '+r['board'])
    print(len(Q), 'quotations found,', len(W), 'documents and', len(B), 'job boards counted again,', len(G), 'gifts found.')


def check(args):
    Q, W, B, G, C = [draw_card.table(n) for n in ('quotations', 'words_in_the_documents', 'job_boards_searched', 'gifts', 'program_cost')]
    need({k: sum(x[1] for x in v) for k, v in draw_card.gifts().items()} == SUMS and sum(SUMS.values()) == 3570000, 'the four sums')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Job ad: "undermine support for MAGA in majority white communities"\n\n![') and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(r['exact words'] in page, 'not on the page: '+r['exact words'][:60])
    for k, v in SUMS.items():
        need(f'| {k} | ${v:,} |' in page, 'sum on the page: '+k)
    for r in W:
        need(f"| {r['who']}, [{r['document']}]({r['address']}) | {r['times MAGA']} | {r['times undermine']} | {r['control word']}: {r['times control word']} |" in page, 'words on the page: '+r['document'])
    for r in B:
        need(f"| {r['board']} | {int(r['ads in the set']):,} | {r['ads with undermine support']} |" in page, 'board on the page: '+r['board'])
    need(f"${int(C[0]['dollars']):,}" in page, 'the cost on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, W, B, G, C[0])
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
