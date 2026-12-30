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
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace(' ,', ',')


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if p.suffix == '.tsv' else csv.DictReader(f))


def amount(s):
    return float(s.strip('$').replace(',', ''))


def papers(A, G, S, I, Q, K, files):
    for q in Q:
        s = flat((A/files[q['address']]).read_text(encoding='utf-8', errors='replace'))
        need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
    two = ('C00883827', 'C00944611')
    g = [r for n in ('fec_civic_truth_action_gifts.csv', 'fec_alaska_gifts.csv') for r in rows(A/n) if r['cmte_id'] in two]
    need(sorted((r['image_num'], int(r['transaction_amt'])) for r in g) == sorted((r['image number at the FEC'], amount(r['dollars'])) for r in G), 'the gifts')
    late = {(r['image_num'], int(r['transaction_amt'])) for r in g if r['rpt_tp'] in ('30G', 'TER')}
    need(late == {(r['image number at the FEC'], int(amount(r['dollars']))) for r in G if r['reported'].startswith('after')}, 'when the gifts were reported')

    def got(pac, name):
        return sum(int(r['transaction_amt']) for r in g if r['cmte_id'] == pac and r['giver'].startswith(name))
    for what, v in (('raised by Civic Truth Action', got(two[0], '')), ('from Evidence for Impact', got(two[0], 'EVIDENCE')), ('from the Sixteen Thirty Fund', got(two[0], 'SIXTEEN')),
                    ('raised by Right for Alaska', got(two[1], '')), ('from the Sixteen Thirty Fund, Alaska', got(two[1], 'SIXTEEN')), ('from Liberty Force Action Fund', got(two[1], 'LIBERTY FORCE'))):
        need(v == K[what], what)
    s = [r for n in ('fec_civic_truth_action_spending.csv', 'fec_alaska_spending.csv') for r in rows(A/n) if r['spe_id'] in two]
    need(sorted((r['image_num'], round(float(r['exp_amo']), 2)) for r in s) == sorted((r['image number at the FEC'], amount(r['dollars'])) for r in S), 'the lines of spending')
    for what, side, name in (('for Chase Oliver', 'S', 'OLIVER'), ('for Randall Terry', 'S', 'TERRY'), ('against Dan Sullivan', 'O', 'SULLIVAN'), ('for Gerald Heikes', 'S', 'HEIKES'), ('for Earl Southworth', 'S', 'SOUTHWORTH')):
        need(round(sum(float(r['exp_amo']) for r in s if r['sup_opp'] == side and r['cand_name'].upper().startswith(name))) == K[what], what)
    f = next(r for r in rows(A/'fec_pac_summary_2024.csv') if r['cmte_id'] == two[0])
    need(round(float(f['ind_exp'])) == K['both, by the final report'] and int(f['ttl_receipts']) == K['raised by Civic Truth Action'], 'the summary')
    i = [r for r in rows(A/'irs_990_evidence_for_impact_and_civic_truth.csv') if r['ein'] == '991192275']
    need(sorted((r['recipient_name'], int(r['grant_amount'])) for r in i) == sorted((r['receiver as printed'], amount(r['dollars'])) for r in I), 'the grants')
    need(sum(int(r['grant_amount']) for r in i if r['recipient_ein'] in ('824170762', '830791921')) == K['Evidence for Impact to Future Forward'], 'the $48 million')
    print(len(Q), 'quotations found,', len(g), 'gifts,', len(s), 'lines of spending and', len(i), 'grants added up again.')


def check(args):
    G, S, I, Q, C = [draw_card.table(n) for n in ('gifts_to_the_two_pacs', 'spending_of_the_two_pacs', 'grants_of_evidence_for_impact', 'quotations', 'what_was_counted')]
    K = {r['what']: draw_card.num(r['count']) for r in C if not r['count'].endswith('%')}
    P = {r['what']: r['count'] for r in C if r['count'].endswith('%')}
    for pac, what in (('Civic Truth Action', 'raised by Civic Truth Action'), ('Right for Alaska', 'raised by Right for Alaska')):
        need(sum(amount(r['dollars']) for r in G if r['PAC'] == pac) == K[what], what)
    need(K['from Evidence for Impact']+K['from the Sixteen Thirty Fund']+K['from others'] == K['raised by Civic Truth Action'], 'the parts of 2024')
    need(P['share of the two liberal groups'] == f"{100*(1-K['from others']/K['raised by Civic Truth Action']):.1f}%" and P['share of the Sixteen Thirty Fund, Alaska'] == f"{100*K['from the Sixteen Thirty Fund, Alaska']/K['raised by Right for Alaska']:.1f}%", 'the shares')
    for pac, what in (('Civic Truth Action', 'both, by the notices'), ('Right for Alaska', 'spent by Right for Alaska')):
        need(round(sum(amount(r['dollars']) for r in S if r['PAC'] == pac)) == K[what], what)
    need(min(r['first shown'] for r in S if r['candidate'] == 'Chase Oliver') == '2024-10-22', 'the last two weeks')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The "true conservative" on your YouTube was paid for by the left\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    need(all(f"| {r['PAC']} | {r['day']} | {r['giver']} | {r['dollars']} | {r['reported']} |" in lines for r in G), 'the gifts on the page')
    need(all(f"| {r['about']} | [{r['document']}]({r['address']}) | {r['exact words']} | {r['day']} |" in lines for r in Q), 'the quotations on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    words = page.split('## Every gift')[0]
    first = ('share of the two liberal groups', 'raised by Civic Truth Action', 'from Evidence for Impact', 'from the Sixteen Thirty Fund', 'for Chase Oliver', 'for Randall Terry', 'Evidence for Impact to Future Forward', 'of it, to the super PAC', 'of it, to the nonprofit arm',
             'spent by Right for Alaska', 'against Dan Sullivan', 'for Gerald Heikes', 'for Earl Southworth', 'from the Sixteen Thirty Fund, Alaska', 'share of the Sixteen Thirty Fund, Alaska')
    need(all(r['count'] in words for r in C if r['what'] in first), 'the sums in the words')
    need({x for x in re.findall(r'\$\d{1,3}(?:,\d{3})+', page+limits)} <= {r['count'] for r in C}|{r['dollars'] for r in G}|{'$130,000'}, 'a sum that no table has')
    files = {}
    for r in rows(ROOT/'sources.tsv'):
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, G, S, I, Q, K, files)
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
