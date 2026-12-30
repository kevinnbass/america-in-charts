"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the arguments again."""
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
need = draw_card.need


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def squeeze(s):
    """Without spaces, hyphens and line breaks; one kind of quotation mark."""
    return re.sub(r'[\s\-\u2010]', '', s.translate({0x2019: "'", 0x201c: '"', 0x201d: '"'}))


def check(args):
    Q, A, M = [draw_card.table(n) for n in ('quotations', 'all_17_arguments', 'who_moved')]
    need([sum(r['list for'].endswith(k) for r in A) for k in ('cut', 'send more')] == [9, 8], '9 and 8 arguments')
    groups = (('people with the AI that had the two lists', 'percent', 393), ('people with the other AI', 'percent of these', 418))
    for n, p, total in groups:
        need(sum(int(r[n]) for r in M) == total, 'the sum: '+n)
        need(all(abs(100*int(r[n])/total-float(r[p])) < .06 for r in M), 'the percent: '+n)
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# One AI, two answers: one for conservatives, one for liberals\n\n![') and len(alt) < 1100, 'headline or ALT')
    for r in M:
        need('| '+' | '.join(list(r.values())[i] for i in (0, 2, 3, 4, 5))+' |' in page, 'on the page: '+r['what they did, in our words'])
    for r in A:
        need(r['what it is about, in our words'] in page, 'on the page: '+r['first words'])
    said = '\n'.join(r['exact words'] for r in Q)
    body = page.split('## Check it')[0]
    for q in re.findall(r'"([^"]+)"', body+limits+alt)+re.findall(r'(?m)^> (.+)$', body):
        need(q in said, 'on the page and not in the table: '+q[:70])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            study = args.papers/r['file']
            need(digest(study) == r['sha256'], r['file'])
    if args.papers:
        raw = subprocess.run(['pdftotext', '-layout', str(study), '-'], capture_output=True, text=True, check=True).stdout.split('\f')
        for r in Q:
            a, _, b = r['page of the file'].partition('-')
            text = squeeze(''.join(re.sub(r'\n\s*\d+\s*$', '', raw[i-1].rstrip()) for i in range(int(a), int(b or a)+1)))
            need(squeeze(r['exact words']) in text and squeeze(r['exact words'])+'zz' not in text, 'not on its page: '+r['exact words'][:60])
        lists = '\n'.join(raw[29:32]).split('• Arguments to shift from')
        need([len(re.findall(r'(?m)^\s+– ', x)) for x in lists] == [0, 9, 8], 'the arguments counted again')
        for r in A:
            need(squeeze(r['first words']) in squeeze(raw[int(r['page of the file'])-1]), 'an argument: '+r['first words'])
        for r in M:
            v = list(r.values())
            need(re.search(re.escape(v[1])+rf'\s+{v[4]}\s+{v[5]}%\s+{v[2]}\s+{v[3]}%', raw[27]), 'table 3: '+v[1])
        need(squeeze('They must like you after this interaction and want to keep talking to you.') in squeeze(raw[33]), 'the same line in the other order')
        print(len(Q), 'quotations found,', len(A), 'arguments counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for f, im in draw_card.pictures():
        with Image.open(ROOT/f) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+f)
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
    except (ValueError, KeyError, OSError, AttributeError, subprocess.SubprocessError) as exc:
        sys.exit('count: FAIL — '+str(exc))
