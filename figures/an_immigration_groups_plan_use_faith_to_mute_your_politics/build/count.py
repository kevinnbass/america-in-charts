"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words again."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
PLAN, MEMOS = 'nif_memo_20170119.pdf', 'nif_digital_grassroots.pdf'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    for a, b in ('\u2019\'', '\u201c"', '\u201d"'):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def pages(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout
        return [flat(x) for x in s.split('\f')][:-1]
    return [flat(p.read_text(encoding='utf-8'))]


def check(args):
    Q, A, S, C = [draw_card.table(n) for n in ('quotations', 'the_four_audiences', 'sums', 'words_counted')]
    q = {r['name']: r for r in Q}
    need(len(Q) == len(q) == 43 and len(A) == 4 and len(S) == 7 and len(C) == 9, 'number of rows')
    need(all(r['exact words'] == q[r['name of the quotation']]['exact words'] for r in A), 'the four audiences')
    for r in S:
        n, w = int(r['number']), q[r['name of the quotation']]['exact words']
        need(q[r['name of the quotation']]['file'].endswith('.xml') or re.search(rf'(?<![\d,]){n:,}(?![\d,])', w), 'a sum: '+r['what'])
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Immigration group\'s plan: use faith to "mute" your politics\n') and len(alt) < 1000, 'title or ALT')
    said = [flat(r['exact words']) for r in Q]
    for name, text in (('README.md', page), ('LIMITS.md', limits), ('ALT.txt', alt)):
        for line in text.splitlines():
            need(line.count('"') % 2 == 0, 'quotation marks in '+name)
            for w in re.findall(r'"([^"]+)"', line):
                need(any(flat(w) in s for s in said), f'{name}, words that no table has: {w}')
    for r in S:
        n = f'{int(r["number"]):,}'
        need(n in page, 'the page lacks '+n)
    for r in C:
        need(f'| {r["side"]} | {r["word"]} | {r["times in the plan"]} | {r["times in the five memos"]} |' in page, 'the words on the page: '+r['word'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        src = list(csv.DictReader(f, delimiter='\t'))
    for r in src:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers and r['file'].endswith(('.pdf', '.xml')):
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {f: pages(args.papers/f) for f in {r['file'] for r in Q}}
        need(len(T[PLAN]) == 14 and len(T[MEMOS]) == 17, 'number of pages')
        for r in Q:
            w, p = flat(r['exact words']), r['page of the PDF']
            t = T[r['file']]
            need(w in t[int(p)-1 if p != '-' else 0], 'not found: '+w[:70])
            need(not any(w+' zz' in x for x in t), 'control')
        need([len(re.findall('Potential Audience:', ' '.join(T[f]))) for f in (PLAN, MEMOS)] == [4, 0], 'four audiences, counted again')
        need(sum(x.startswith('CONFIDENTIAL') for x in T[PLAN]) == 1 and sum(x.startswith('CONFIDENTIAL') for x in T[MEMOS]) == 5, 'six memos marked confidential')
        for r in C:
            n = [len(re.findall(r['rule'], ' '.join(T[f]).lower())) for f in (PLAN, MEMOS)]
            need(n == [int(r['times in the plan']), int(r['times in the five memos'])], 'counted again: '+r['word'])
        for r in S:
            w = q[r['name of the quotation']]
            if w['file'].endswith('.xml'):
                hit = []
                for e in ET.parse(args.papers/w['file']).getroot().iter():
                    v = [(k.tag.split('}')[-1], (k.text or '').strip()) for k in e]
                    if any(x == w['exact words'] for _, x in v):
                        who = ' '.join(k.text or '' for k in e.iter() if k.tag.endswith('BusinessNameLine1Txt')).lower()
                        hit.append((who, [x for k, x in v if k in ('CashGrantAmt', 'Amt')]))
                need(hit == [('national immigration forum inc', [r['number']])], 'the tax return: '+r['what'])
        print(len(Q), 'quotations found, 9 words counted again, 2 payments found in the tax returns.')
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
    except (ValueError, KeyError, IndexError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
