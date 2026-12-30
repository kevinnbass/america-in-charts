"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds everything up again."""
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
from draw_card import num
ROOT = Path(__file__).resolve().parent.parent
AO, OF, BF = 'American Opportunity Action', 'Opportunity Action Fund', 'Buckeye Freedom PAC'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(s))


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if p.suffix == '.tsv' else csv.DictReader(f))


def papers(A, G, S, I, Q, K, O, files):
    for q in Q:
        s = flat((A/files[q['address']]).read_text(encoding='utf-8', errors='replace'))
        need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
    b = [r for r in rows(A/'fec_buckeye_freedom_pac.csv') if r['filing'] == '2059694']
    smp = [(r['name'], r['date'][4:]+r['date'][:4], int(r['amount'])) for r in rows(A/'fec_smp_gifts_2026.csv')]
    pac = [(r['name'], r['date'], int(float(r['amount']))) for r in b if r['line'] == 'SA11AI']
    for name, have in (('SMP', smp), (BF, pac)):
        need(sorted(have) == sorted((r['giver'].upper(), r['day'].replace('-', ''), int(num(r['dollars']))) for r in G if r['receiver'] == name), 'the gifts to '+name)
    s = [r for r in b if r['line'] in ('SE', 'SB21B')]
    need(sorted((r['name'], r['date'].replace('-', ''), float(r['amount'])) for r in s) == sorted((r['paid to'], r['day'].replace('-', ''), num(r['dollars'])) for r in S), 'the lines of spending')
    for what, side, name in (('for Bill Redpath', 'S', 'REDPATH'), ('against Jon Husted', 'O', 'HUSTED')):
        need(round(sum(float(r['amount']) for r in s if r['for_S_or_against_O'] == side and r['candidate'].startswith(name))) == K[what], what)
    receipts = {r['report']: float(r['amount']) for r in rows(A/'fec_buckeye_freedom_pac.csv') if r['line'] == 'TOTAL RECEIPTS IN PERIOD'}
    need(receipts == {'Q3': 0, '12G': 0, '30G': 4000000.01}, 'the receipts by report')
    g = [r for r in rows(A/'irs_gifts_to_the_three_groups.csv') if r['recipient_ein'] == '332238677' and r['tax_year'] == '2025']
    need(sorted((r['object_id'], int(r['grant_amount'])) for r in g) == sorted((r['file at the IRS'], num(r['dollars'])) for r in I), 'the grants')
    o = rows(A/'irs_gifts_by_american_opportunity_action_2025.csv')
    need([(r['recipient_name'], int(r['grant_amount'])) for r in o] == [(r['receiver as printed'], num(r['dollars'])) for r in O], 'its own grants')
    tax = [int(r['cy_contributions']) for r in rows(A/'irs_returns_of_the_groups.csv') if r['ein'] == '332238677']
    need(tax == [K['taken in by American Opportunity Action']], 'the tax return')
    e = [float(r['amount']) for r in rows(A/'fec_enough_promises_ohio.csv') if r['name'] == 'CONSERVATIVE AMERICANS PAC']
    need(sum(e) == K["to Enough Promises Ohio, the other side's PAC"], 'the other side')
    w = (A/'wiki_ohio.txt').read_text(encoding='utf-8')
    need(all(f"{int(K[k]):,}" in w for k in ('votes for Sherrod Brown', 'votes for Jon Husted', "Brown's lead", 'votes for Bill Redpath')), 'the votes')
    print(len(Q), 'quotations found,', len(smp)+len(pac), 'gifts,', len(s), 'lines of spending and', len(g), 'grants added up again.')


def check(args):
    G, S, I, Q, C, O = [draw_card.table(n) for n in ('gifts_of_the_two_groups', 'spending_of_buckeye_freedom', 'grants_to_american_opportunity_action_2025', 'quotations', 'what_was_counted', 'grants_by_american_opportunity_action_2025')]
    K = {r['what']: num(r['count']) for r in C}

    def got(giver, to):
        return sum(num(r['dollars']) for r in G if giver in ('', r['giver']) and r['receiver'] == to)
    for what, v in (('raised by Buckeye Freedom', got('', BF)), ('to it from '+AO, got(AO, BF)), ('to it from '+OF, got(OF, BF)), ('to SMP from '+AO, got(AO, 'SMP')), ('to SMP from '+OF, got(OF, 'SMP')), ('to SMP from both', got('', 'SMP')),
                    ('for Bill Redpath', round(sum(num(r['dollars']) for r in S if r['for or against'] == 'for'))), ('against Jon Husted', round(sum(num(r['dollars']) for r in S if r['for or against'] == 'against'))),
                    ('spent on ads, mail and texts', round(sum(num(r['dollars']) for r in S if r['for or against']))), ('to Impact Research', sum(num(r['dollars']) for r in S if r['paid to'].startswith('Impact'))),
                    ("from the two groups of Soros's network", sum(num(r['dollars']) for r in I if r['giver as printed'].startswith(('FUND FOR POLICY', 'OPEN SOCIETY')))),
                    ('from American Opportunity Action to Media Matters', sum(num(r['dollars']) for r in O if r['receiver as printed'].startswith('MEDIA MATTERS'))),
                    ("share of Soros's network", round(100*K["from the two groups of Soros's network"]/K['taken in by American Opportunity Action'])), ("Brown's lead", K['votes for Sherrod Brown']-K['votes for Jon Husted'])):
        need(v == K[what], what)
    need(K["Brown's lead"] > K['votes for Bill Redpath'], 'the lead')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Two groups that fund Democrats paid for Ohio\'s "real conservative"\n') and len(alt) < 1050, 'headline or ALT')
    lines = page.splitlines()
    need(all(f"| {r['giver']} | {r['receiver']} | {r['day']} | {r['dollars']} | {r['filing at the FEC']} |" in lines for r in G), 'the gifts on the page')
    need(all(f"| {r['giver as printed']} | {r['dollars']} | {r['purpose as printed']} |" in lines for r in I), 'the grants on the page')
    need(all(f"| {r['about']} | [{r['document']}]({r['address']}) | {r['exact words']} | {r['day']} |" in lines for r in Q), 'the quotations on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    known = {r['count'] for r in C}|{r['dollars'] for r in G+I}
    need({x for x in re.findall(r'\$\d{1,3}(?:,\d{3})+', page+limits+alt)} <= known, 'a sum that no table has')
    files = {}
    for r in rows(ROOT/'sources.tsv'):
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, G, S, I, Q, K, O, files)
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for s in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = s.split('  ', 1)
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
