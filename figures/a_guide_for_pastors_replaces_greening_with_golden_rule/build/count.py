"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts again (needs pdftotext)."""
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
TITLE = '# A MacArthur-funded guide keeps climate sermons from sounding left-wing\n'
NUMBER = r'(?<![\w.])\d\d(?:\.\d)?(?![\w.])'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').strip()


def pages(p):
    if p.suffix == '.pdf':
        return [clean(s) for s in subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout.split('\f')]
    s = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'))
    return [clean(html.unescape(re.sub('<[^>]+>', ' ', s)))]


def papers(folder, Q, W, G, V, N):
    T = {f: pages(folder/f) for f in {r['saved file'] for r in Q}}
    for r in Q:
        s = T[r['saved file']][int(r['page'] or 1)-1]
        need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
    guide = T['eco_faith.pdf']
    for r in W:
        need(all(k in guide[10] for k in [r['embrace']]+r['replace'].split('; ')), 'the table: '+r['embrace'])
    for r in N:
        if r['what was counted'].startswith('the guide'):
            w = '"green team"' if r['words'] == 'green team' else r['words']
            need(sum(s.lower().count(w.lower()) for s in guide) == int(r['times']), 'counted again: '+r['words'])
    n = {r['what was counted'].split(',')[0]: int(r['times']) for r in N if r['words'] == 'climate change'}
    need(sum(s.lower().count('climate change') for s in guide[15:17]) == n['the sample sermon']+n['the margin of the sample sermon'] == 4, 'the sample sermon')
    need(not any('damage to the zebras' in s for s in guide), 'control')
    m = T['mac_eco.html'][0]
    need(sorted(re.findall(r'(20\d\d) \([^)]+\) \$([\d,]+)', m)) == sorted((r['year'], f"{int(r['dollars awarded']):,}") for r in G), 'the four grants')
    s = subprocess.run(['pdftotext', '-layout', '-f', '38', '-l', '38', str(folder/'eco_messaging.pdf'), '-'], capture_output=True, text=True, check=True).stdout
    marks = [k for k in (re.findall(NUMBER, z) for z in s.splitlines()) if len(k) >= 17]
    need([(k[-17], k[-1]) for k in marks] == [(r['marks from all voters, 1 to 100'], r['marks from Republicans']) for r in V], 'the marks on page 38')
    print(len(Q), 'quotations found on their pages; words, grants and marks counted again.')


def check(args):
    Q, W, G, V, N = [draw_card.table(n) for n in ('quotations', 'embrace_and_replace', 'macarthur_grants', 'fifteen_messages', 'whole_set')]
    need(len(W) == 9 and sum(int(r['dollars awarded']) for r in G) == 6550000 and len(V) == 15, 'the tables')
    own = sorted((float(r['marks from all voters, 1 to 100']), r['message']) for r in V if r['whose message'] == "the group's")
    need(len(own) == 13 and [k[1] for k in own[:2]] == ['Faith - general', 'Faith - papal inspired'], 'the two lowest')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    need(all(k in page for k in ('$6,550,000', '121,600', '$3,000,000', str(own[0][0]), str(own[1][0]))), 'the numbers on the page')
    need(all(r['times'] in page and f"| {r['words']} | {r['times']} |" in page for r in N), 'the counts on the page')
    need(all(f"| {r['embrace']} | {r['replace']} |" in page for r in W), 'the words on the page')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q in r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, W, G, V, N)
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
