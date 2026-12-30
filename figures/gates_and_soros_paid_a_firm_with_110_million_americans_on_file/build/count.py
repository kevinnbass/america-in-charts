"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its paper, counts the grant lines again and compares the cut-outs with the slides."""
import argparse
import csv
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
CUTS = {'slide12_list': (12, (355, 160, 705, 298)), 'slide08_bible': (8, (290, 226, 650, 390)), 'slide09_foreign_aid': (9, (318, 65, 702, 256)), 'slide11_climate': (11, (308, 303, 664, 355))}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def same(a, b):
    return a.size == b.size and ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox() is None


def clean(s):
    s = s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+', ' ', s)


def tag(e):
    return e.tag.split('}')[-1]


def lines(p):
    """the grant lines to Public Democracy, out of the parsed return"""
    out = []
    for e in ET.parse(p).getroot().iter():
        if tag(e) in ('RecipientTable', 'GrantOrContributionPdDurYrGrp', 'GrantOrContriApprvForFutGrp'):
            v = {tag(x): (x.text or '').strip() for x in e.iter()}
            if 'PUBLIC DEMOCRACY' in v.get('BusinessNameLine1Txt', '').upper():
                out.append((v['BusinessNameLine1Txt'], v.get('CashGrantAmt') or v['Amt'], 'promised for later' if 'Fut' in tag(e) else 'paid', v.get('PurposeOfGrantTxt') or v['GrantOrContributionPurposeTxt']))
    return sorted(out)


def plain(p):
    """the same dollars by a second way: the text of the file, without a parser"""
    s = p.read_text(encoding='utf-8')
    got = []
    for a in re.findall(r'<(RecipientTable|GrantOrContributionPdDurYrGrp|GrantOrContriApprvForFutGrp)\b(.*?)</\1>', s, re.S):
        if re.search('PUBLIC DEMOCRACY', a[1], re.I):
            got.append(int(re.search(r'<(?:CashGrantAmt|Amt)>(\d+)<', a[1]).group(1)))
    return sorted(got)


def check(args):
    M, Q, S = [draw_card.table(n) for n in ('money_in_the_tax_returns', 'quotations', 'sums_by_receiver_and_payer')]
    paid = [r for r in M if r['state'] == 'paid']
    add = lambda k, v: sum(int(r['dollars']) for r in paid if v in r[k])
    need((len(M), len(paid), len(Q)) == (8, 7, 18), 'rows')
    need((add('receiver', 'the company'), add('receiver', 'the nonprofit arm'), add('payer', 'Open Society'), add('payer', 'Gates')) == (1350000, 982000, 500000, 1632000), 'the sums')
    for r in S[:-1]:
        v = [int(m['dollars']) for m in paid if (m['receiver'], m['payer']) == (r['receiver'], r['payer'])]
        need((len(v), sum(v)) == (int(r['lines']), int(r['dollars paid'])), 'sum of '+r['payer'])
    need((S[-1]['lines'], S[-1]['dollars paid']) == ('7', '2332000'), 'the whole sum')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Gates and Soros paid a firm with 110 million Americans on file\n') and len(alt) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q) and all(f"${int(r['dollars']):,}" in page for r in M), 'the page and the tables')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = clean((args.papers/r['file']).read_text(encoding='utf-8'))
            need(r['exact words'] in s and r['exact words']+'zz' not in s, r['exact words'][:60])
        for k in sorted({r['file'] for r in M}):
            mine = sorted((r['receiver in the return'], r['dollars'], r['state'], r['purpose in the return']) for r in M if r['file'] == k)
            need(mine == lines(args.papers/(k+'.xml')), 'grant lines of '+k)
            need(sorted(int(r[1]) for r in mine) == plain(args.papers/(k+'.xml')), 'grant lines, second way, of '+k)
        for n, (k, box) in CUTS.items():
            with Image.open(args.papers/f'slides/Slide{k}.jpeg') as z, Image.open(ROOT/'build/crops'/(n+'.png')) as c:
                need(same(z.convert('RGB').crop(box), c), 'cut-out '+n)
        arm = (args.papers/'202143069349302069.xml').read_text(encoding='utf-8')
        need('THE COMPANY IS OWNED BY A CURRENT DIRECTOR.' in arm and '1901 N FORT MYER DR NO 901' in arm, 'the nonprofit arm')
        print(len(Q), 'quotations found,', len(M), 'grant lines counted again in two ways, 4 cut-outs match the slides.')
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
