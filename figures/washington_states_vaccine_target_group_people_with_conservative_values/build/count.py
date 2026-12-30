"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words again."""
import argparse
import csv
import hashlib
import re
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
    """no spaces, straight quotation marks: the files split some words"""
    return re.sub(r'\s', '', s).translate({0x201c: '"', 0x201d: '"', 0x2019: "'"})


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'the_five_groups', 'words_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Washington State\'s vaccine target group: "people with conservative values"\n') and len(alt) < 1000, 'headline or ALT')
    need(len(Q) == 20 and all(r['exact words'] in page and r['address'] in page for r in Q), 'a quotation is not on the page')
    need([r['group'] for r in G if r['defined by (our word)'] == 'values'] == ['People with conservative values'] and len(G) == 5, 'the five groups')
    entry = {r['what']: r['exact words'] for r in Q if r['document'] == 'award entry'}
    for r in G:
        a, z = r['percent behind the state in May 2021'], r['percent behind the state in January 2022']
        need(('| '+r['group']+' | '+r['defined by (our word)']+' | '+r['campaign of its own']+' | '+(a+'% behind the state in May 2021, '+z+'% in January 2022' if a else 'no number')+' |') in page, 'row on the page: '+r['group'])
        said = entry.get('result, '+r['group'][0].lower()+r['group'][1:]) or entry.get('result, '+r['group'])
        need([a, z] == re.findall(r'(\d+)%', said) if said else a == z == '', 'result: '+r['group'])
    n = {r['words']: (int(r['award entry, 2 pages']), int(r['presentation, 14 pages'])) for r in C}
    need(n['conservative values'] == (4, 2) and n['liberal'] == (0, 0), 'the words')
    need(all(f'| {k} | {a} | {b} |' in page for k, (a, b) in n.items()), 'counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {}
        for r in Q:
            if r['document'] not in T:
                T[r['document']] = [clean(p) for p in (args.papers/r['saved file']).read_text(encoding='utf-8').removesuffix('\f').split('\f')]
            text, s = T[r['document']][int(r['page'])-1], clean(r['exact words'])
            need(s in text and s+'zz' not in text, 'not in the document: '+r['exact words'][:60])
        need([len(T[k]) for k in ('award entry', 'presentation')] == [2, 14], 'pages')
        for k, v in n.items():
            got = tuple(sum(p.lower().count(clean(k).lower()) for p in T[d]) for d in ('award entry', 'presentation'))
            need(got == v, f'{k}: {got}, not {v}')
        print(len(Q), 'quotations found on their pages,', len(n), 'words counted again.')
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
