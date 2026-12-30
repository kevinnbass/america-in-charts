"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, counts again and cuts the crops again."""
import argparse
import csv
import hashlib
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
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+', ' ', s)


def same(a, b):
    return a.size == b.size and ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox() is None


def check(args):
    Q, N, PAY, C = [draw_card.table(n) for n in ('quotations', 'counted', 'payments_to_gmmb', 'crops')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# An abortion-rights ad borrowed the right's anger at mask mandates\n\n![") and len(alt) < 1000, 'headline or ALT')
    need([r['number'] for r in N] == ['409', '389,579,862.84', '386,680,264.98', '61', '203,656,365.39', '2', '8', '1'], 'the counts')
    for r in N:
        need(f"| {r['what']} | {r['number']} |" in page, 'count on the page: '+r['what'])
    total = {}
    for r in PAY:
        total[r['payer']] = round(total.get(r['payer'], 0)+float(r['dollars']), 2)
        need(f"| {r['what for']} | {r['payments']} | ${float(r['dollars']):,.2f} |" in page, 'payment on the page')
    need(total == {'Obama for America': 389579862.84, 'Biden for President': 203656365.39, 'Kansans for Constitutional Freedom': 6791757.24}, 'the payments added up')
    need(all(w in alt for w in ('$6,790,854', '$389.6 million', '$203.7 million', '$6.8 million')), 'numbers in ALT')
    need(len(Q) == 16 and all(r['exact words'] in page for r in Q), 'a quotation is missing on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {k: clean((args.papers/k).read_text(encoding='utf-8')) for k in {r['file'] for r in Q}}
        for r in Q:
            need(clean(r['exact words']) in T[r['file']] and clean(r['exact words'])+'zz' not in T[r['file']], 'quotation: '+r['exact words'][:60])
        rows = [z.split('\t') for z in (args.papers/'gmmb_fec_lake.tsv').read_text().splitlines()]
        for year, cmte, name in (('2012', 'C00431445', 'Obama for America'), ('2020', 'C00703975', 'Biden for President')):
            mine = [z for z in rows if z[0] == year and z[1] == cmte]
            need(round(sum(float(z[5]) for z in mine), 2) == total[name] and str(sum(int(z[4]) for z in mine)) in [r['number'] for r in N], 'added up again: '+name)
        need(len(re.findall('^GMMB ', (args.papers/'kcf_2302.txt').read_text(encoding='utf-8'), re.M)) == 2, 'GMMB in the Kansas report')
        need(sum(p.count('GMMB') for p in (args.papers/'2023.txt').read_text(encoding='utf-8').split('\f')[2:]) == 8, 'prizes counted again')
        for r in C:
            with Image.open(args.papers/r['page']) as z, Image.open(ROOT/'build/crops'/r['crop']) as c:
                need(same(z.convert('RGB').crop([int(r[k]) for k in ('left', 'top', 'right', 'bottom')]), c), 'crop '+r['crop'])
        print(len(Q), 'quotations found, payments added up again,', len(C), 'crops cut again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(same(saved, im), 'Image differs: '+name)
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
    except (ValueError, KeyError, OSError, StopIteration) as exc:
        sys.exit('count: FAIL: '+str(exc))
