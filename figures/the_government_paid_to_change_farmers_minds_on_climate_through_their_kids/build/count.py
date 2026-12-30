"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds up the money again."""
import argparse
import csv
import hashlib
import html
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
PLAN = (('Agriculture teachers in the plan', r'\b(\d+) NORTH CAROLINA HIGH SCHOOL AGRICULTURE TEACHERS'), ('Students in the plan, at least', r'MINIMUM OF (\d+) STUDENTS'), ('Parents in the plan, at least', r'STUDENTS AND (\d+) PARENTS'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(s)).replace('\u2019', "'")


def cents(s):
    return round(float(str(s).replace(',', ''))*100)


def text(p):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    if p.suffix == '.json':
        return clean(json.loads(p.read_text(encoding='utf-8'))['description'])
    return clean(p.read_text(encoding='utf-8'))


def check(args):
    Q, M, B, C = [draw_card.table(n) for n in ('quotations', 'money_paid', 'money_by_day', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Farmers doubted climate change. The government paid to go through their kids.\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1100, 'headline or ALT')
    K, N = {r['key']: r['exact words'] for r in Q}, {r['what']: r['number'] for r in C}
    for r in Q:
        words = re.sub(r'(research|climate change)\d+', r'\1', r['exact words'])
        need(words in page, 'quotation on the page: '+r['key'])
    for what, pattern in PLAN:
        need(re.search(pattern, K['plan']).group(1) == N[what], what)
    need(N['Families in the study of 2019']+' families' in K['families'] and N['Points by which parents of the taught children rose more than other parents']+' points more' in K['more'], 'the study')
    paid = [cents(r['paid out in dollars']) for r in M]
    need(paid[0]+paid[1] == paid[2] == cents(N['Dollars paid out, both grants']), 'the sum')
    need(all(f'${c/100:,.2f}' in page for c in paid), 'the sums on the page')
    for r, c in zip(M[:2], paid):
        moves = sum(int(x['dollars added or taken back, rounded by the site']) for x in B if x['university'] == r['university'])
        need(abs(moves-c/100) < 1, 'money by day: '+r['university'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        X = {f: text(args.papers/f) for f in {r['saved file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in X[r['saved file']] and r['exact words']+'zz' not in X[r['saved file']], 'not in its document: '+r['key'])
        J = [json.loads((args.papers/f).read_text(encoding='utf-8')) for f in ('usaspending_ncstate_award.json', 'usaspending_farm_award.json')]
        need([cents(j['total_outlay']) for j in J] == paid[:2] and [j['date_signed'] for j in J] == [r['signed'] for r in M[:2]], 'the records')
        for f, c in zip(('award_page_29627_live.txt', 'award_page_36586_live.txt'), paid):
            s = text(args.papers/f)
            need(re.search(r'Outlayed Amount \$'+re.escape(f'{c/100:,.2f}'), s), 'the sum on the page of the site: '+f)
        both = ' '.join(clean(j['description']) for j in J).lower()
        for k, v in N.items():
            w = re.search(r'the word "(.+?)"', k)
            need(not w or len(re.findall(r'\b'+w.group(1)+r'\b', both)) == int(v), 'counted again: '+k)
        print(len(Q), 'quotations found, the money added up again.')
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
    except (ValueError, KeyError, AttributeError) as exc:
        sys.exit('count: FAIL: '+str(exc))
