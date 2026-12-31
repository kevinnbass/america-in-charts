"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document and counts again."""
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


def clean(p):
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', s)))
    return re.sub(r'\s+', ' ', s).translate({0x2019: "'", 0x201c: '"', 0x201d: '"', 0x200b: None})


def check(args):
    Q, G, M, C = [draw_card.table(n) for n in ('quotations', 'fund_gifts', 'gifts_and_ads', 'counted')]
    n = {r['what']: float(r['number']) for r in C}
    add = lambda what, year: sum(int(r['dollars']) for r in M if r['what'].startswith(what) and r['day'].startswith(year))
    total, gift = n['dollars raised by the PAC in 2024'], n['dollars from the Good Neighbor Fund in 2024']
    need(add('gift', '2024') == gift == 2015000 and add('gift', '2026') == n['dollars from the Good Neighbor Fund in September and October 2026'], 'the gifts')
    need(add('the PAC pays', '2024') == n['dollars spent on ads for Harris in 2024'], 'the ads')
    need(abs(total-gift-n['dollars from everybody else in 2024']) < .005 and round(100*gift/total, 1) == n['percent from the Good Neighbor Fund in 2024'] == 91.0, 'the share')
    need(len(G) == n['gifts of the fund in its tax year'] and sum(int(r['dollars']) for r in G) == n['dollars given by the fund in its tax year'], 'the eight gifts')
    need(max(G, key=lambda r: int(r['dollars']))['receiver as the return prints it'] == 'EVANGELICALS FOR A BETTER FUTURE', 'the largest gift')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# One fund paid 91% of the bill for "Evangelicals for Harris"\n') and len(alt) < 1100, 'headline or ALT')
    need(all(f'${int(v):,}' in page for v in (total, gift, total-gift, n['dollars spent on ads for Harris in 2024'], n['dollars from the Good Neighbor Fund in September and October 2026'])), 'the sums on the page')
    need(all(f"| {r['name on the card']} | ${int(r['dollars']):,} | {r['purpose']} |" in page for r in G), 'the eight gifts on the page')
    need(all(f"| {r['day']} | {r['what']} | ${int(r['dollars']):,} |" in page for r in M), 'the days on the page')
    text = ' '.join(q['exact words'] for q in Q)
    body = page.split('\n', 1)[1]
    for s in re.findall(r'^> (.+)$', body, re.M)+re.findall(r'"([^"\n]{8,})"', re.sub(r'(?m)^>.*$', '', body)):
        need(s in text, 'quotation on the page without a row: '+s)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = {r['address']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
    need({q['address'] for q in Q} < set(S), 'the documents')
    if args.papers:
        T = {}
        for a, r in S.items():
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
            T[r['file']] = clean(args.papers/r['file'])
        for q in Q:
            s = T[S[q['address']]['file']]
            need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
        x = T['good_neighbor_fund_990_2024_25.xml'].split('<RecipientTable>')[1:]
        got = sorted((re.search('Line1Txt>(.*?)<', p)[1], re.search('CashGrantAmt>(.*?)<', p)[1], re.search('PurposeOfGrantTxt>(.*?)<', p)[1]) for p in x)
        need(got == sorted((r['receiver as the return prints it'], r['dollars'], r['purpose']) for r in G), 'the return, counted again')
        need('<CYGrantsAndSimilarPaidAmt>4504000<' in T['good_neighbor_fund_990_2024_25.xml'], 'the total of the return')
        for f, who, sums in (('future_forward_usa_action_990_2024.xml', 'GOOD NEIGHBOR FUND', '1900000'), ('future_forward_usa_action_990_2024.xml', 'FF PAC', '251500000'), ('coefficient_giving_action_fund_990_2025.xml', 'GOOD NEIGHBOR FUND', '350000')):
            need([re.search('CashGrantAmt>(.*?)<', p)[1] for p in re.findall('<RecipientTable>.*?</RecipientTable>', T[f]) if f'Line1Txt>{who}<' in p] == [sums], 'gift: '+who)
        with (args.papers/'fec_C00887968.tsv').open(encoding='utf-8', newline='') as f:
            rows = [r for r in csv.DictReader(f, delimiter='\t') if r['side'] in ('gift', 'ad payment')]
        rows = [(r['day'], r['dollars'], r['image_or_file']) for r in rows]
        gifts = []
        for y in ('2024', '2026'):
            d = json.loads((args.papers/f'gnf_{y}.json').read_text(encoding='utf-8'))
            need(d['pagination']['count'] == len(d['results']) and all((r['contributor_name'], r['committee_id'], r['memo_code']) == ('GOOD NEIGHBOR FUND', 'C00887968', None) for r in d['results']), "the fund's gifts, "+y)
            gifts += [(r['contribution_receipt_date'], str(int(r['contribution_receipt_amount'])), r['image_number']) for r in d['results']]
        c = (args.papers/'report_2036283_line17.txt').read_text(encoding='utf-8').strip().split('|')
        need(c[:2] == ['SA17', 'C00887968'] and c[6] == 'Good Neighbor Fund' and float(c[21]) == n['dollars from the Good Neighbor Fund in September and October 2026'], 'the line of report 2036283')
        gifts.append((f'{c[19][:4]}-{c[19][4:6]}-{c[19][6:]}', str(int(float(c[20]))), 'report 2036283'))
        need(len(gifts) == 9 and len(set(rows) & set(gifts)) == 6, 'six gifts in both files')
        rows = set(rows) | set(gifts)
        need(sorted(rows) == sorted((r['day'], r['dollars'], r['FEC image number']) for r in M), 'the commission\'s rows')
        need(f'Total receipts ${total:,.2f}' in T['fec_c24.html'], 'total receipts')
        print(len(Q), 'quotations found,', len(G), 'gifts of the return and', len(M), 'rows of the commission compared.')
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
