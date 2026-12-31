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
    raw = p.read_text(encoding='utf-8-sig', errors='replace')
    s = raw
    if p.suffix == '.html':
        s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'</?(?:a|em|strong|i|b|span|sup)(?: [^>]*)?>', '', re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', s))))
        s += ' '+' '.join(re.findall(r'data-footnote-content="([^"]*)"', raw))
    return re.sub(r'\s+', ' ', s).translate({0x2019: "'", 0x2018: "'", 0x201c: '"', 0x201d: '"', 0x200b: None})


def grants(s):
    """(receiver, dollars, purpose) of every grant that a return names"""
    return [tuple(re.search(k+'>(.*?)<', b)[1] for k in ('Line1Txt', 'CashGrantAmt', 'PurposeOfGrantTxt')) for b in re.findall('<RecipientTable>.*?</RecipientTable>', s)]


def leaders(s):
    f = re.search('<Filer>.*?</Filer>', s)[0]
    P = {re.search('PersonNm>(.*?)<', b)[1]: re.search('TitleTxt>(.*?)<', b)[1] for b in re.findall('<Form990PartVIISectionAGrp>.*?</Form990PartVIISectionAGrp>', s)}
    who = lambda w: next((n for n, z in P.items() if re.search(w, z)), '')
    a, b = who(r'(?<!VICE )PRESIDENT'), who('EXECUTIVE DIRECTOR')
    return [re.search('Line1Txt>(.*?)<', f)[1], re.search('AddressLine1Txt>(.*?)<', f)[1], a, P[a], b, P.get(b, '')]


def check(args):
    Q, G, B, C, F = [draw_card.table(n) for n in ('quotations', 'grants', 'leaders', 'counted', 'both_ways')]
    n = {r['what']: float(r['number']) for r in C}
    tot, hop, rest, second = [n[k] for k in ('dollars that Americans for Family Values took in', 'dollars of it from the Hopewell Fund', 'dollars of it from everybody else', 'dollars from the Hopewell Fund to Americans for Contraception')]
    pac, pac26 = n['dollars from the Good Neighbor Fund to the PAC in 2024'], n['dollars from the Good Neighbor Fund to the PAC in 2026, to Oct. 14']
    need(tot-hop == rest and round(100*hop/tot, 1) == n['percent of it from the Hopewell Fund'], 'the share of the Hopewell Fund')
    need(len(G) == n['grants that the return names'] == 4 and sum(int(r['dollars']) for r in G) == n['dollars in those grants'], 'the four grants')
    way = {(r['from'], r['to']): int(r['dollars']) for r in F}
    hub, con, fund = 'Americans for Family Values', 'Americans for Contraception', 'Good Neighbor Fund'
    need(len(way) == len(F) == 6 and all(way[hub, r['name on the card']] == int(r['dollars']) for r in G[:3]), 'the grants against the money in both directions')
    need([way[fund, hub], way[con, hub], way[fund, con]] == [n[f'dollars from {a} to {b}'] for a, b in (('the '+fund, hub), (con, hub), ('the '+fund, con))], 'the money that came back')
    left = n['dollars in all grants']-n['dollars in those grants']
    top = max(G, key=lambda r: int(r['dollars']))
    need(top['name on the card'] == 'Americans for Contraception' and left < int(top['dollars']), 'the biggest grant')
    need(B[0]['president'] == B[1]['president'] == B[2]['president'] and B[0]['executive director'] == B[1]['executive director'] and B[0]['address'] == B[1]['address'], 'the same leaders and address')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Americans for Family Values' biggest grant went to Americans for Contraception\n") and len(alt) < 1100, 'headline or ALT')
    need(all(f'${int(v):,}' in page for v in (tot, hop, rest, second, pac, pac26, left)), 'the sums on the page')
    need(all(f"| {r['name on the card']} | ${int(r['dollars']):,} | {r['purpose']} |" in page for r in G), 'the four grants on the page')
    need(all(f"| {r['from']} | {r['to']} | ${int(r['dollars']):,} | [{r['tax return of the giver']}]({r['address']})" in page and f"| {r['where in it']} |" in page for r in F[:5]) and f"${way[fund, con]:,}" in page, 'the money in both directions on the page')
    text = ' '.join(q['exact words'] for q in Q)
    body = page.split('\n', 1)[1]
    for s in re.findall(r'^> (.+)$', body, re.M)+re.findall(r'"([^"\n]{8,})"', re.sub(r'(?m)^>.*$', '', body)):
        need(s in text, 'quotation on the page without a row: '+s)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = {r['file']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
    need({q['saved as'] for q in Q} <= set(S), 'the documents')
    if args.papers:
        T = {}
        for a, r in S.items():
            need(digest(args.papers/a) == r['sha256'], a)
            T[a] = clean(args.papers/a)
        for q in Q:
            s = T[q['saved as']]
            need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
        afv, afc, gnf, hf = [T[k] for k in ('americans_for_family_values_990_2025.xml', 'americans_for_contraception_990_2025.xml', 'good_neighbor_fund_990_2024_25.xml', 'hopewell_fund_990_2025.xml')]
        need(sorted(grants(afv)) == sorted((r['receiver as the return prints it'], r['dollars'], r['purpose']) for r in G), 'the return, counted again')
        need(f"<CYGrantsAndSimilarPaidAmt>{n['dollars in all grants']:.0f}<" in afv and f'<CYTotalRevenueAmt>{tot:.0f}<' in afv and '<FormationYr>2025<' in afv, 'the totals of the return')
        keys = ('group as the return prints it', 'address', 'president', 'title', 'executive director', 'title of the second')
        need([leaders(s) for s in (afv, afc, gnf)] == [[r[k] for k in keys] for r in B], 'the leaders, read again')
        for s, who, v in ((hf, 'AMERICANS FOR FAMILY VALUES', hop), (hf, 'AMERICANS FOR CONTRACEPTION', second), (gnf, 'AMERICANS FOR FAMILY VALUES', n['dollars from the Good Neighbor Fund to Americans for Family Values']), (afc, 'AMERICANS FOR FAMILY VALUES', n['dollars from Americans for Contraception to Americans for Family Values'])):
            need([int(g[1]) for g in grants(s) if g[0] == who] == [v], 'grant to '+who)
        for r in F:
            g = grants(T[r['saved as']])
            i = [k for k, x in enumerate(g) if x[0].replace(' LLC', '') == r['to'].upper()]
            need(len(i) == 1 and g[i[0]][1:] == (r['dollars'], r['purpose']) and r['where in it'] == f'Schedule I, Part II, receiver {i[0]+1} of {len(g)}' and leaders(T[r['saved as']])[0] == r['from'].upper(), 'money from '+r['from']+' to '+r['to'])
        gifts = {}
        for y in ('2024', '2026'):
            d = json.loads((args.papers/f'gnf_{y}.json').read_text(encoding='utf-8'))
            need(d['pagination']['count'] == len(d['results']) and all((r['contributor_name'], r['committee_id'], r['memo_code']) == ('GOOD NEIGHBOR FUND', 'C00887968', None) for r in d['results']), "the commission's rows, "+y)
            gifts[y] = sorted((r['contribution_receipt_date'], r['contribution_receipt_amount']) for r in d['results'])
        c = (args.papers/'report_2036283_line17.txt').read_text(encoding='utf-8').strip().split('|')
        need(c[:2] == ['SA17', 'C00887968'] and c[6] == 'Good Neighbor Fund', 'the line of report 2036283')
        gifts['2026'].append((f'{c[19][:4]}-{c[19][4:6]}-{c[19][6:]}', float(c[20])))
        need([x[0] for x in gifts['2024']] == ['2024-10-02', '2024-10-25', '2024-11-04', '2024-11-05', '2024-12-11', '2024-12-30'] and sum(x[1] for x in gifts['2024']) == pac, 'the six gifts of 2024')
        need(gifts['2026'] == [('2026-09-02', 400000), ('2026-09-29', 650000), ('2026-10-14', 575000)] and sum(x[1] for x in gifts['2026']) == pac26 == float(c[21]), 'the three gifts of 2026')
        two = (T['afv_home.html']+T['afv_partners.html']).lower()
        need([two.count(w) for w in ('hopewell', 'contraception')] == [0, 0] and two.count('creator') > 3, 'the two pages of the website')
        print(len(Q), 'quotations found,', len(F), 'sums in both directions,', len(G), 'grants and', len(B), 'returns compared.')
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
