"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page of the report and counts the words again."""
import argparse
import csv
import hashlib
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


def flat(s):
    """no spaces and no hyphens, so that a line break inside a word changes nothing"""
    return re.sub(r'[\s\-\u00ad]+', '', s)


def check(args):
    Q, T, N = [draw_card.table(n) for n in ('quotations', 'tactics_page_16', 'words_in_the_whole_report')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A Carnegie plan lists evangelicals and veterans as "at-risk" for extremism\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q) and all(r['tactic, exact words'] in page for r in T), 'a quotation of the tables is missing on the page')
    count = {w: [r for r in N if r['word'] == w] for w in ('at risk or at-risk', 'evangelical', 'veteran')}
    need([len(v) for v in count.values()] == [5, 9, 1] and sum(r['part'] == 'notes' for r in N) == 3, 'the words counted')
    need([sum(r['strategy for'] == s for r in T) for s in ('the left', 'the right', 'both')] == [2, 4, 3], 'the nine tactics')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        raw = subprocess.run(['pdftotext', str(args.papers/'carnegie_five_strategies_202209.pdf'), '-'], capture_output=True, text=True, check=True).stdout
        P = [flat(s) for s in raw.split('\f')][:80]
        need(len(P) == 80, '80 pages')
        for r in Q:
            where = ''.join(P[:6]) if r['page'] == 'front matter' else P[int(r['page'])+5]
            need(flat(r['exact words']) in where and flat(r['exact words'])+'zz' not in where, 'quotation: '+r['exact words'][:60])
        for r in T:
            need(flat(r['tactic, exact words']) in P[21], 'tactic: '+r['tactic, exact words'][:60])
        for w, x in (('evangelical', 'evangelical'), ('veteran', 'veteran')):
            again = [i-5 for i, s in enumerate(P) for _ in re.findall(x, s, re.I)]
            need(again == [int(r['page']) for r in count[w]], w+', counted again')
        again = [i-5 for i, s in enumerate(raw.split('\f')) for _ in re.findall(r'\bat[\s-]+risk\b', s, re.I)]
        need(again == [int(r['page']) for r in count['at risk or at-risk']], 'at risk, counted again')
        print(len(Q), 'quotations and', len(T), 'tactics found on their pages, the words counted again.')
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
        sys.exit('count: FAIL — '+str(exc))
