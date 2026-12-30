"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
FIRST = '# The government funded "firearm retirement" for gun owners 65 and older\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(s)
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u200b', '')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def read(p):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'), flags=re.S | re.I)
    s = re.sub(r'</(td|th|p|div|li|h\d)>', ' ', s)
    return clean(re.sub(r'<[^>]+>', '', s))


def check(args):
    Q, A, V, N = [draw_card.table(n) for n in ('quotations', 'the_award', 'the_13_interviewed', 'words_in_the_nih_database')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith(FIRST), 'headline')
    need(len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'ALT')
    need(all(r['exact words'] in page for r in Q), 'a quotation is not on the page')
    a = {r['what']: r['value'] for r in A}
    need(a['awarded'] == '$309,621' and page.count(a['awarded']) > 1, 'the award')
    need([(r['political stance'], r['people']) for r in V] == [('Liberal', '8'), ('Moderate', '3'), ('Conservative', '1'), ("No opinion/don't know", '1')], 'the 13 people')
    need(all(f"| {r['political stance']} | {r['people']} |" in page for r in V), 'the 13 people on the page')
    need(all(f"| {r['exact words']} | {r['projects']} | {r['awards, every year counted']} |" in page for r in N), 'words in the database on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['address']: read(args.papers/r['file']) for r in S if r['file'].endswith(('.html', '.pdf'))}
        for r in Q:
            s = clean(r['exact words'])
            need(s in T[r['address']] and s+'zz' not in T[r['address']], 'quotation: '+r['key'])
        nih = T[A[0]['address']]
        need(all(v in nih for v in (a['project number'], a['former number'], a['awarded'], '18-September-2020')), 'the award in the database')
        table1 = T[V[0]['address']]
        for r in V:
            need(re.search(re.escape(r['political stance'])+' '+r['people']+r' \(', table1), 'Table 1: '+r['political stance'])
        J = json.loads((args.papers/'nih_count.json').read_text(encoding='utf-8'))
        for r in N:
            c = J[r['exact words']]
            need((c['total'], len({x['core_project_num'] for x in c['results']})) == (int(r['awards, every year counted']), int(r['projects'])), 'counted again: '+r['exact words'])
        print(len(Q), 'quotations found, the award, the 13 people and', len(N), 'searches counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, k = line.split('  ', 1)
        need(digest(ROOT/k) == h, k)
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
