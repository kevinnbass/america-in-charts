"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts again (needs pdftotext)."""
import argparse
import csv
import hashlib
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
TITLE = '# $750,000 for "disinformation" workshops in churches. Plan names Evangelicals.\n'
MISREAD = 'the same place in the text layer of the scan, where it misreads or runs across columns'
EYE = '928346e2bc5b923f6ab6d66e8e7dab539d3889738a11d35e91406b8300102f88'  # the quotations that the text layer misreads, read by eye on the page, all in one hash
OTHERS = 'Catholic, Baptist, Lutheran, Methodist, Presbyterian, Pentecostal, Episcopal, Orthodox'
SPELLINGS = {'non-Christian': ['non-christian', 'non-chr1shan'], 'white supremacy, white supremacist': ['white suprem'], 'quizzes': ['quiz'], OTHERS: OTHERS.lower().split(', ')}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').strip()



def papers(folder, Q, G, N):
    T = {f: [clean(s) for s in subprocess.run(['pdftotext', str(folder/f), '-'], capture_output=True, text=True, check=True).stdout.split('\f')] for f in {r['saved file'] for r in Q}}
    for r in Q:
        s, w = T[r['saved file']][int(r['PDF page'])-1], r[MISREAD] or r['exact words']
        need(w in s and w+'zz' not in s, 'quotation: '+r['exact words'][:60])
    need(hashlib.sha256('\n'.join(r['exact words'] for r in Q if r[MISREAD]).encode()).hexdigest() == EYE, 'the words read by eye')
    plan = T['ICRD_application_2022.pdf'][:48]
    for r in N:
        if r['words'] == 'pages withheld whole':
            need(sum('Withheld pursuant to exemption' in s for s in plan) == int(r['times']), 'pages withheld')
        else:
            words = SPELLINGS.get(r['words'], [r['words'].lower()])
            need(sum(s.lower().count(w) for s in plan for w in words) == int(r['times']), 'counted again: '+r['words'])
    for r in G:
        j = json.loads((folder/r['saved file']).read_text(encoding='utf-8'))
        need((j['fain'], j['date_signed'], f"{j['total_obligation']:.2f}", f"{j['total_outlay']:.2f}") == (r['grant'], r['awarded on'], r['dollars now'], r['dollars paid out']), 'the grant '+r['grant'])
    print(len(Q), 'quotations found on their pages; words and money counted again.')


def check(args):
    Q, G, N = [draw_card.table(n) for n in ('quotations', 'two_grants', 'whole_set')]
    n = {r['words']: int(r['times']) for r in N}
    need((n['Evangelical'], n[OTHERS], len(G)) == (1, 0, 2), 'the tables')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['words']} | {r['times']} |" in page for r in N), 'the counts on the page')
    need(all(f"| {r['awarded on']} | ${float(r['dollars awarded']):,.2f} | ${float(r['dollars now']):,.2f} | ${float(r['dollars paid out']):,.2f} |" in page for r in G), 'the money on the page')
    need(f"Texas, 2021, ${int(float(G[1]['dollars awarded'])):,}:" in alt and f"cut by ${float(G[1]['dollars awarded'])-float(G[1]['dollars now']):,.2f} on" in page, 'the Texas grant')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q == r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, G, N)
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
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
