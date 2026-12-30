"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the words again in all six decks and looks up every quotation."""
import argparse
import csv
import hashlib
import json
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


def flat(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'")


def pages(p):
    if p.suffix == '.html':
        return [flat(re.sub('<[^>]+>', ' ', p.read_text(encoding='utf-8', errors='replace')))]
    s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8')
    return [flat(x) for x in s.split('\f')[:-1]]


def papers(folder, Q, C, D, F):
    names = sorted({r['file'] for r in Q} | {f'icsve_{d}.pdf' for d in range(1, 7)})
    with ThreadPoolExecutor(4) as pool:
        T = dict(zip(names, pool.map(lambda n: pages(folder/n), names)))
    decks = {r['deck']: T[f"icsve_{r['deck']}.pdf"] for r in D}
    need(all(len(decks[r['deck']]) == int(r['slides']) for r in D), 'slides, counted again')
    for r in C:
        h = [(k+':'+str(i), len(re.findall(r['pattern (capitals ignored)'], s, re.I))) for k, t in decks.items() for i, s in enumerate(t, 1)]
        h = [x for x in h if x[1]]
        need((sum(x[1] for x in h), len(h)) == (int(r['times']), int(r['slides'])), 'counted again: '+r['word'])
        need(len(h) > 14 or ', '.join(x[0] for x in h) == r['deck:slide'], 'places: '+r['word'])
    for r in Q:
        t, s, place = T[r['file']], flat(r['exact words']), r['place'].split(' ')[-1]
        need(s in (t[int(place)-1] if place.isdigit() else ' '.join(t)) and s+'zz' not in ' '.join(t), 'quotation: '+s[:60])
    j = json.loads((folder/'usaspending_icsve.json').read_text(encoding='utf-8'))
    need(f"${j['total_obligation']:,.0f}" == F['awarded by Homeland Security'] and f"${j['total_account_outlay']:,.2f}" == F['paid out of it'] and j['date_signed'] == '2022-09-18', 'the award')
    print(len(C), 'words counted again in', sum(map(len, decks.values())), 'slides,', len(Q), 'quotations found.')


def check(args):
    Q, C, D, G = [draw_card.table(n) for n in ('quotations', 'words_in_the_189_slides', 'six_slide_decks', 'figures')]
    F = {r['what']: r['number'] for r in G}
    n = {r['word'].split(',')[0]: int(r['times']) for r in C}
    need((n['Republican'], n['GOP'], n['Democrat'], n['Antifa']) == (1, 0, 0, 11), 'the words')
    need(sum(int(r['slides']) for r in D) == 189 == int(F['slides in the six decks']), '189 slides')
    need((F['awarded by Homeland Security'], F['people who took the course']) == ('$147,510', '1,457'), 'the figures')
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Police course on extremists names "some Republican politicians"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q), 'a quotation is missing on the page')
    need(all(f"| {r['word']} | {r['times']} | {r['slides']} |" in page for r in C) and all(v in page for v in F.values()), 'a number on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, C, D, F)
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
