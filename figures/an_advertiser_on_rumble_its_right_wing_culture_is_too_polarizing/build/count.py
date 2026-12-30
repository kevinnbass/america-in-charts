"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and cuts the e-mail out again."""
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
# the readable lines as they stand in the picture, line by line, read by eye
PICTURE = ['To be honest,', 'I would be opposed to showing', 'up on the current version of the platform – the right', 'wing culture of the site is too polarizing from a brand',
           'suitability standpoint today.', 'but', 'We are open to continuing discussion as the site', 'evolves! I am sorry to share that because I want to', 'help.', 'Best,']


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, check=True).stdout.decode()
    else:
        s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'))
        s = html.unescape(re.sub('<[^>]+>', '', s))
    return re.sub(r'\s+', ' ', s)


def check(args):
    Q, N = draw_card.table('quotations'), draw_card.table('what_the_lines_name')
    mail = ' '.join(r['exact words'] for r in Q if r['id'].startswith('mail'))
    need(mail == ' '.join(PICTURE), 'the e-mail, word for word')
    words = re.findall(r"[a-z']+", mail.lower())
    for r in N:
        n = sum(words.count(w) for w in r['words searched'].split())
        need(str(n) == r['times'] and str(len(words)) == r['readable words in the whole e-mail'], 'count: '+r['what'])
        s = r['in the lines that can be read']
        need(s == 'none' if n == 0 else s.strip('“”') in mail, 'named: '+r['what'])
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# An advertiser on Rumble: its "right wing culture" is "too polarizing"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    for r in Q:
        need(f"| {r['who']} | [{r['document']}]({r['address']}) | {r['exact words']} | {r['day']} |" in page, 'the page, '+r['id'])
    for r in N:
        need(f"| {r['what']} | {r['in the lines that can be read']} | {r['times']} |" in page, 'the page, '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {f: clean(args.papers/f) for f in {r['file'] for r in Q} if not f.endswith('.png')}
        for r in Q:
            if r['file'] in T:
                need(r['exact words'] in T[r['file']] and r['exact words']+'zz' not in T[r['file']], 'not in its document: '+r['id'])
        with Image.open(args.papers/'rumble_email_1_orig.png') as z:
            b = Image.new('RGBA', z.size, (33, 34, 38, 255))
            b.alpha_composite(z.convert('RGBA'))
        with Image.open(ROOT/'build/crops/email.png') as c:
            need(ImageChops.difference(b.convert('RGB').crop((8, 8, 592, 290)), c.convert('RGB')).getbbox() is None, 'the cut-out')
        print(len(Q), 'quotations:', sum(r['file'] in T for r in Q), 'found in their documents, the others held against the lines of the picture; the cut-out is the picture.')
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
