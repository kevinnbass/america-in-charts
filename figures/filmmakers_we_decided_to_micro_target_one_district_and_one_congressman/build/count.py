"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and counts the 29 case studies again."""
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
    s = html.unescape(s)
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u200b', '')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def read(p):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'), flags=re.S | re.I)
    return clean(re.sub(r'<[^>]+>', '', s))


def check(args):
    Q, N, F = [draw_card.table(n) for n in ('quotations', 'the_tour_in_numbers', 'the_29_case_studies')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Filmmakers: "we decided to micro-target one district and one congressman"\n'), 'headline')
    need(len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'ALT')
    need(all(r['exact words'] in page for r in Q), 'a quotation is not on the page')
    size = ' '.join(r['exact words'] for r in Q)
    for r in N:
        need(r['number'] in r['words of the case study'] and r['words of the case study'] in size, 'number: '+r['what'])
        need(f"| {r['what']} | {r['number']} |" in page, 'number on the page: '+r['what'])
    need(len(F) == 29 and [r['film'] for r in F if r['one sitting member of Congress as the target'] == 'yes'] == ['Chasing Ice'], 'the 29 case studies')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        where = {r['address']: r['file'] for r in S if not r['file'].startswith('library/') or 'chasingcoral' in r['file']}
        T = {a: read(args.papers/f) for a, f in where.items() if not a.startswith('tables/')}
        for r in Q:
            need(clean(r['exact words']) in T[r['address']] and clean(r['exact words'])+'zz' not in T[r['address']], 'quotation: '+r['key'])
        need('Exposure Labs' in T['https://en.wikipedia.org/wiki/The_Social_Dilemma'], 'the company')
        for r in F:
            s = read(args.papers/'library'/(r['address'].rsplit('/', 1)[1]+'.pdf'))
            for col, rule in (('congressman', r'congress(?:wo)?m[ae]n'), ('senator', 'senator'), ('Republican', r'republican|\bGOP\b'), ('Democrat', r'\bdemocrats?\b')):
                need(len(re.findall(rule, s, re.I)) == int(r[col]), f"words counted again: {r['film']}, {col}")
        print(len(Q), 'quotations found,', len(F), 'case studies counted again.')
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
