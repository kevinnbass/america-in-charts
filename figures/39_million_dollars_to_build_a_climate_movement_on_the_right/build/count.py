"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts all grants again."""
import argparse
import csv
import hashlib
import html
import re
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


def clean(s):
    s = re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)
    s = html.unescape(re.sub('<[^>]+>', ' ', s))
    s = s.translate({0x2019: "'", 0x201c: '"', 0x201d: '"'})
    return re.sub(r'\s+', ' ', s)


def squeeze(s):
    return re.sub(r'\s', '', s)


def check(args):
    G, Y, M, R, Q = [draw_card.table(n) for n in ('all_102_grants_of_deploy_us', 'grants_with_climate_in_the_purpose', 'founders_pledge_to_deploy_us', 'who_got_the_grants_2024_and_2025', 'quotations')]
    need(len(G) == 102, '102 grants')
    for r in Y:
        g = [x for x in G if x['year'] == r['year']]
        have = [len(g), sum('climate' in x['purpose'].lower() for x in g), sum('clean energy and pollution mitigation' in x['purpose'].lower() for x in g), sum(int(x['dollars']) for x in g)]
        need(have == [int(v) for v in list(r.values())[1:]], 'the count of '+r['year'])
    old, new = [[r for r in Y if (int(r['year']) < 2024) == k] for k in (True, False)]
    need([sum(int(r[k]) for r in z) for z in (old, new) for k in ('climate in the purpose', 'grants')] == [41, 44, 0, 58], '41 of 44 and 0 of 58')
    need([int(r['dollars']) for r in M] == [875000, 8925000, 23809976], 'Founders Pledge to DEPLOY/US')
    late = {}
    for x in G:
        if x['year'] in ('2024', '2025'):
            late.setdefault(x['tax number'], {'2024': 0, '2025': 0})[x['year']] += int(x['dollars'])
    need(len(late) == len(R), 'the groups')
    for r in R:
        v = late[r['tax number']]
        need((v['2024'], v['2025'], sum(v.values())) == tuple(int(r[k]) for k in ('dollars 2024', 'dollars 2025', 'dollars together')), 'the sum: '+r['recipient'])
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# $39.9 million to build a climate movement on the right\n\n![') and len(alt) < 1000, 'headline or ALT')
    for r in Y:
        need(f"| {r['year']} | {r['grants']} | {r['climate in the purpose']} |" in page, 'on the page: '+r['year'])
    for r in M:
        need(all(f"${int(r['dollars']):,}" in s for s in (page, alt)), 'the dollars on the page: '+r['year'])
    for r in R:
        need(int(r['dollars together']) <= 1000000 or f"| {r['recipient']} | ${int(r['dollars 2024']):,} | ${int(r['dollars 2025']):,} | ${int(r['dollars together']):,} |" in page, 'on the page: '+r['recipient'])
    said = ' '.join([r['exact words'] for r in Q]+[x['purpose'].lower() for x in G]+[x['recipient as the return prints it'] for x in G])
    body = page.split('## Check it')[0]
    own = {'More than half of that growth'}
    for q in re.findall(r'"([^"]+)"', body)+re.findall(r'(?m)^> (.+)$', body):
        need(q in said or q in own, 'on the page and not in the table: '+q[:70])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = squeeze(clean((args.papers/r['file']).read_text(encoding='utf-8')))
            need(squeeze(r['exact words']) in s and squeeze(r['exact words'])+'zz' not in s, 'not in its document: '+r['exact words'][:60])
        for year in [r['year'] for r in Y]:
            g = [x for x in G if x['year'] == year]
            raw = (args.papers/('irs_'+g[0]['address'].split('/')[-1].replace('_public', ''))).read_text(encoding='utf-8')
            blocks = re.findall(r'(?s)<RecipientTable>.*?</RecipientTable>', raw)
            need('DEPLOYUS' in raw and f'<TaxPeriodEndDt>{year}-12-31<' in raw and len(blocks) == len(g), 'the return for '+year)
            for x, b in zip(g, blocks):
                pick = [re.search(f'<{k}>([^<]*)<', b).group(1) for k in ('RecipientEIN', 'CashGrantAmt', 'PurposeOfGrantTxt')]
                need([x['tax number'], x['dollars'], x['purpose']] == [html.unescape(v).strip() for v in pick], 'a grant of '+year)
        for r in M:
            raw = (args.papers/('irs_'+r['address'].split('/')[-1].replace('_public', ''))).read_text(encoding='utf-8')
            need(re.search(r'<BusinessNameLine1Txt>DEPLOY-?US(?: INC)?</(?:(?!<BusinessNameLine1Txt>).)*?<(?:CashGrantAmt|Amt)>'+r['dollars']+'<', raw, re.S), 'the grant of '+r['year'])
        need('deploy' not in clean((args.papers/'een_statement_dev.html').read_text(encoding='utf-8')).lower(), 'the page on donations')
        print(len(G), 'grants counted again,', len(Q), 'quotations found.')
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
    except (ValueError, KeyError, OSError, AttributeError) as exc:
        sys.exit('count: FAIL — '+str(exc))
