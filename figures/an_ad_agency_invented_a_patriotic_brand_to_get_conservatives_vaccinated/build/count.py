"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts finalists and words again."""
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
TITLE = '# An ad agency invented a patriotic brand to get conservatives vaccinated\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def papers(folder, Q, F, C):
    entry = text(folder/'shorty_dvf.html')
    at = [entry.index(k) for k in ('From the 14th Annual', ' Objectives Despite', ' Strategy and Execution COVID-19', ' Results Sadly', ' Media ', ' Entrant Company')]
    at[4] = entry.index(' Media ', at[3])
    parts = dict(zip(('top of the page', 'Objectives', 'Strategy and Execution', 'Results', '', 'Entrant Company / Organization Name'), (entry[a:b] for a, b in zip(at, at[1:]+[at[5]+200]))))
    for r in Q:
        w = r['exact words']
        need(w in parts[r['place']] and w+'zz' not in entry, 'quotation: '+w[:60])
    page = (folder/'14th_finalists.html').read_text(encoding='utf-8')
    page = page[page.index('14th Annual Finalists'):]
    A, group = [], ''
    for m in re.finditer(r'<h3 class="[^"]*color-black">([^<]*)</h3>|href="([^"]*)" class="[^"]*front-entry-link">([^<]*)</a>\s*<div class="text-xs color-grey">([^<]*)</div>', page):
        if m[1]:
            group = clean(m[1])
        else:
            A.append((group, clean(m[3]), clean(m[4]), m[2]))
    need([tuple(r.values()) for r in F] == [r for r in A if r[0] == 'Non-Profit'], 'the finalists in Non-Profit')
    again = [len(A), len({r[3] for r in A}), len({r[0] for r in A}), len(F)]
    need([int(r['number']) for r in C[:4]] == again, 'counted again: the finalists')
    body = ''.join(parts[k] for k in ('Objectives', 'Strategy and Execution', 'Results')).lower()
    for r in C[4:]:
        need(len(re.findall(re.escape(r['what'].split('"')[1].lower()), body)) == int(r['number']), 'counted again: '+r['what'])
    print(len(Q), 'quotations found in their parts of the entry; finalists and words counted again.')


def check(args):
    Q, F, C = [draw_card.table(n) for n in ('quotations', 'nonprofit_finalists', 'what_was_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE+'\n![') and len(alt) < 1000, 'headline or ALT')
    need(int(C[3]['number']) == len(F), 'the number of finalists in Non-Profit')
    need(all(f"| {r['whose words']} | {r['place']} | \"{r['exact words']}\" |" in page for r in Q), 'the quotations on the page')
    need(all(f"| [{r['entry']}]({r['address']}) | {r['entered by']} |" in page for r in F), 'the finalists on the page')
    need(all(f"| {r['what']} | {r['number']} |" in page for r in C), 'the counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, F, C)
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
