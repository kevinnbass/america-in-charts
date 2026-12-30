"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
import argparse
import csv
import hashlib
import html
import json
import re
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
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def check(args):
    Q, F, C = [draw_card.table(n) for n in ('quotations', 'the_four_wordings', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Say floods, not degrees. It worked better on Republicans.\n\n![') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1100, 'headline or ALT')
    K = {r['key']: r['exact words'] for r in Q}
    for r in Q:
        need('"'+r['exact words']+'"' in page, 'quotation on the page: '+r['key'])
    for r in F:
        need(r['words of the report on whom'] in K[r['quotation']], 'on whom: '+r['number'])
        need(' | '.join(('| '+r['number'], r['wording'], r['what it did'], '"'+r['words of the report on whom']+'" |')) in page, 'the four on the page: '+r['number'])
    for r in C:
        shown = ('$' if 'Dollars' in r['what'] else '')+r['number']
        need(f"| {r['what']} | {shown} |" in page, 'number on the page: '+r['what'])
    need(set(re.findall(r'\$[\d,]*\d', page+limits)) == {'$'+C[0]['number'], '$23,250'}, 'dollars on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        J = {f: json.loads((args.papers/f).read_text(encoding='utf-8'))['response']['award'][0] for f in {r['saved file'] for r in Q}}
        for r in Q:
            text = clean(J[r['saved file']][r['field of the record']])
            need(text.count(r['exact words']) == 1 and r['exact words']+'zz' not in text, 'not in its document: '+r['key'])
        a = J[Q[0]['saved file']]
        low = clean(a['projectOutComesReport']).lower()
        day = [s[6:]+'-'+s[:2]+'-'+s[3:5] for s in (a['startDate'], a['expDate'])]
        need([r['number'] for r in C[:3]] == [f"{int(a['fundsObligatedAmt']):,}"]+day, 'the award')
        for r in C[3:]:
            words = re.findall(r'"(.+?)"', r['what'])
            need(words and sum(len(re.findall(r'\b'+w.lower()+r'\b', low)) for w in words) == int(r['number']), 'counted again: '+r['what'])
        need([j['fundsObligatedAmt'] for f, j in J.items() if j is not a] == ['23250'], 'the second award')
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
    except (ValueError, KeyError, AttributeError) as exc:
        sys.exit('count: FAIL: '+str(exc))
