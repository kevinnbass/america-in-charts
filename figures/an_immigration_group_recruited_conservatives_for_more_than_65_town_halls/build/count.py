"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and counts again."""
import argparse
import csv
import hashlib
import html
import re
import sys
import xml.etree.ElementTree as ET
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


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(s)).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def check(args):
    Q, M, C, L = [draw_card.table(n) for n in ('quotations', 'money', 'what_was_counted', 'the_memos_own_count')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# An immigration group recruited conservatives for more than 65 town halls\n') and len(alt) < 1000, 'headline or ALT')
    q = {r['id']: r['exact words'] for r in Q}
    need(len(Q) == len(q) == 17 and 'All 17 quotations' in page, '17 quotations')
    for k in ('goal', 'count', 'network', 'plan', 'dispatched', 'effect', 'ford2019', 'troops', 'others'):
        need('"'+q[k]+'"' in page, 'quotation on the page: '+k)
    need([(r['year'], r['dollars']) for r in M] == [('2012', '155714'), ('2013', '2237043'), ('2019', '100000'), ('2020', '100000'), ('2021', '100000')], 'the money')
    for r in M:
        need(re.search(rf"\| {r['year']} \|[^|]+\| \${int(r['dollars']):,} \|", page), 'money on the page: '+r['year'])
    need(all(f"${int(r['dollars']):,}" in alt for r in M[:2]), 'money in ALT')
    n = [int(r['count']) for r in C]
    entries = sum(int(re.search(r'all (\d+) entries', r['rule'])[1]) for r in C[:3])
    for total, words in ((sum(n[3:6]), '"evangelical" |'), (sum(n[6:9]), '"progressive" |'), (n[9], 'as a control |'), (sum(n[:3]), 'Badges and Business |')):
        need(f'{words} {total} |' in page, 'count on the page: '+words)
    need(f'{entries:,} entries' in page and len(L) == 8, 'the sets')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['file']: (args.papers/r['file']).read_text(encoding='utf-8-sig', errors='replace') for r in Q+M}
        for r in Q:
            t = T[r['file']]
            if r['page of the file']:
                t = t.split('\f')[int(r['page of the file'])-1]
            need(flat(t).count(r['exact words']) >= 1, 'not in its document: '+r['id'])
            need(r['exact words']+'zz' not in flat(t), 'control')
        memo = T['nif_radio_clips_memo.txt'].split('\f')
        need(all(r['exact words'] in flat(memo[1]) for r in L), 'the eight lines')
        m = ' '.join(memo[:3]).lower()
        need([m.count(re.search('"(.+)"', r['what'])[1]) for r in C[3:]] == n[3:], 'the words, counted again')
        tag = lambda e: e.tag.split('}')[-1]
        fund = {tag(e): e.text for e in ET.fromstring((args.papers/'nifaf_2013.xml').read_bytes()).iter()}
        need((fund['PYTotalRevenueAmt'], fund['CYTotalRevenueAmt'], fund['TaxPeriodEndDt']) == (M[0]['dollars'], M[1]['dollars'], '2013-12-31'), 'the action fund')
        for r, c in zip(M[2:], C[:3]):
            root = ET.fromstring((args.papers/r['file']).read_bytes())
            G = [{tag(x): x.text for x in g.iter()} for g in root.iter() if tag(g) == 'GrantOrContributionPdDurYrGrp']
            hit = [g for g in G if 'badges' in (g.get('GrantOrContributionPurposeTxt') or '').lower()]
            to = [g for g in G if (g.get('BusinessNameLine1Txt') or '').lower().startswith('national immigration forum')]
            need(hit == to and len(hit) == int(c['count']) and hit[0]['Amt'] == r['dollars'] and f'all {len(G)} entries' in c['rule'], 'Ford '+r['year'])
            need(next(e.text for e in root.iter() if tag(e) == 'TaxPeriodEndDt') == r['year']+'-12-31', 'Ford, the year')
        print(len(Q), 'quotations found, words and', f'{entries:,}', 'grants counted again.')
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
        sys.exit('count: FAIL — '+str(exc))
