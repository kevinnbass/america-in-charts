"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and number in the PDFs and counts the letters again (needs pdftotext)."""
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


def bare(s):
    """no spaces, no soft hyphens: one way of reading the study's PDF loses its spaces"""
    return re.sub(r'[\s\xad]', '', s)


def has(q, x):
    """q in x; a word can be cut by a hyphen at the end of a line"""
    q, x = bare(q), bare(x)
    return q in x or q.replace('-', '') in x.replace('-', '')


def papers(folder, Q, N, C):
    P = {}
    for k, f, n in (('study', 'nature_paper.pdf', 26), ('supplement', 'nature_si.pdf', 92)):
        P[k] = [bare(x) for x in subprocess.run(['pdftotext', '-raw', str(folder/f), '-'], capture_output=True, text=True, check=True).stdout.split('\f')[:-1]]
        need(len(P[k]) == n, 'pages of the '+k)
    for r in Q:
        if r['what'] != 'screen':
            x = P[r['document']][int(r['page of the file'])-1]
            need(has(r['exact words'], x) and not has(r['exact words']+'zz', x), 'quotation: '+r['exact words'][:60])
    for r in N:
        need(has(r['words in the document'], P[r['document']][int(r['page of the file'])-1]), 'number: '+r['what'])
    for r in C:
        for k in P:
            c = [x.lower().count(bare(r['letters']).lower()) for x in P[k]]
            need(sum(c) == int(r['times in the '+k]), 'counted again: '+r['letters'])
            on = [str(i+1) for i, n in enumerate(c) if n]
            need(r['pages of the '+k] == ((', '.join(on) if len(on) < 15 else f'{len(on)} pages') or 'none'), 'pages: '+r['letters'])
    w = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', (folder/'wiki_sshrc.html').read_text(encoding='utf-8')))
    need('Canadian federal research-funding agency' in w, 'the council')
    print(len(Q)-1, 'quotations and', len(N), 'numbers found,', len(C), 'words counted again. The screen on page 71 is a picture: read it by eye.')


def check(args):
    Q, G, N, C = [draw_card.table(n) for n in ('quotations', 'who_got_which_order', 'numbers', 'words_counted')]
    need((len(Q), len(G), len(N), len(C)) == (22, 8, 12, 11), 'tables')
    for r in N:
        need(all(z in bare(r['words in the document']).replace(',', '') for z in [r['number'].replace(',', '')]), 'number and its words: '+r['what'])
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Researchers ordered AI to talk Trump and Harris voters out of voting\n') and len(alt) < 1000, 'headline or ALT')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q == r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    for r in N:
        need('| '+' | '.join((r['what'], r['number'], r['95 percent range'], r['document']+' '+r['page of the file']))+' |' in page, 'number on the page: '+r['what'])
    for r in C:
        need('| '+' | '.join(list(r.values())[:5])+' |' in page, 'count on the page: '+r['letters'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, N, C)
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
