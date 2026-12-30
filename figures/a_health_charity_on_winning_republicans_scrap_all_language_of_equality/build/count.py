"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words again."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', re.sub('[\x00-\x08]', '', s)).strip()


def pdf(p, page=0):
    """the text of the guide, or of one of its pages; page 1 is the sixth of the file"""
    o = ['-f', str(page+5), '-l', str(page+5)] if page else []
    return clean(subprocess.run(['pdftotext', *o, str(p), '-'], capture_output=True, text=True, check=True).stdout)


def check(args):
    Q, F, C = [draw_card.table(n) for n in ('quotations', 'out_and_in', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A health charity on winning Republicans: scrap "all language of equality"\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1100, 'headline or ALT')
    for r in Q:
        need('"'+r['exact words']+'" |' in page, 'quotation on the page: '+r['key'])
    out, into = [[r['phrase of the guide'] for r in F if r['list'] == k] for k in ('out', 'in')]
    need(len(out) == len(into) == 5 and all(f'| {x} | {y} |' in page for x, y in zip(out, into)), 'the two lists on the page')
    for r in C:
        need(f"| {r['what']} | {r['number']} | {r['rule']} |" in page, 'number on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        guide = args.papers/Q[0]['saved file']
        whole = pdf(guide)
        for r in Q:
            if r['page']:
                text = pdf(guide, int(r['page']))
            else:
                text = clean(html.unescape(re.sub(r'<[^>]+>', ' ', (args.papers/r['saved file']).read_text(encoding='utf-8', errors='replace'))))
            need(text.count(r['exact words']) == 1 and r['exact words']+'zz' not in text, 'not in its document: '+r['key'])
        for r in F:
            need(pdf(guide, int(r['page'])).count(r['phrase of the guide']) == 1, 'not in the guide: '+r['phrase of the guide'])
        n = {r['what']: r['number'] for r in C}
        need(f"{n['Americans asked']} Americans across the country over four years" in whole and n['Years of research'] == '4', 'the people asked')
        need(f"with {n['Interviews behind the part on equality']} congressional staffers and health experts" in whole, 'the interviews')
        need((n['Phrases to move away from'], n['Phrases that are "better framing"']) == (str(len(out)), str(len(into))), 'the lists')
        for r in C[5:]:
            words = re.findall(r'"(.+?)"', r['what'])
            need(words and sum(len(re.findall(r'\b'+w.lower()+r'\b', whole.lower())) for w in words) == int(r['number']), 'counted again: '+r['what'])
        print(len(Q), 'quotations found, the words counted again.')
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
    except (ValueError, KeyError, AttributeError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
