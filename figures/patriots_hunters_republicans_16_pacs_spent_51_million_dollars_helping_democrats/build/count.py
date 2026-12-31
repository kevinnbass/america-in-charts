"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds everything up again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
SPENT = 'spent for Democrats or against Republicans'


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


def papers(A, P, G, T, F, R, Q, K, files):
    for q in Q:
        s = flat((A/files[q['address']]).read_text(encoding='utf-8', errors='replace'))
        need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
    line = rows(A/'fec_independent_spending.tsv')
    reg = rows(A/'fec_regular_report_lines.tsv')
    total, less, told = Counter(), Counter(), Counter()
    for r in rows(A/'fec_committee_totals_20261231.tsv'):
        total[r['committee_id'], 'spent'] += float(r['independent_spending'] or 0)
        total[r['committee_id'], 'raised'] += float(r['receipts'] or 0)
    for r in reg:
        so, p = r['support_or_oppose'], r['party']
        runoff = r['candidate'].split(',')[0] in ('WALKER', 'LOEFFLER', 'PERDUE')
        kind = 'counted' if so+p == 'SDEM' else 'other way' if so+p in ('SREP', 'ODEM') else 'primary' if r['election'].startswith('P') and not runoff else 'counted'
        need(p in ('DEM', 'REP') and kind == r['class'], 'class of a line: '+r['transaction'])
        told[r['committee_id']] += int(r['dollars'])
        if kind != 'counted':
            less[r['committee_id'], kind] += float(r['exact_dollars_of_excluded_line'])
    for r in P:
        i = r['number at the FEC']
        need(abs(total[i, 'spent']-less[i, 'primary']-less[i, 'other way']-draw_card.num(r[SPENT])) < 1 and abs(less[i, 'other way']-draw_card.num(r['spent the other way'])) < 1, 'regular reports added up again: '+r['PAC'])
        need(abs(total[i, 'raised']-draw_card.num(r['raised, 2021 to 2026'])) < 1, 'raised: '+r['PAC'])
        need(told[i] <= total[i, 'spent']*1.02, 'lines above the total: '+r['PAC'])
    need(round(sum(total[r['number at the FEC'], 'spent'] for r in P)/1e5) == 524 and round(sum(v for (i, k), v in less.items() if k == 'primary')/1e5) == 17, 'the $52.4 million and the $1.7 million')
    gave = Counter()
    for r in rows(A/'fec_largest_givers_all_lines.tsv'):
        gave[r['committee_id']] += int(r['dollars'])
    need(all(gave[r['number at the FEC']] == draw_card.num(r['largest giver gave']) for r in P+F), 'what the largest givers gave')
    party = {(r['image_number'], r['candidate'].upper(), float(r['amount'])): r['party'] for r in line}
    right, primary = Counter(), 0
    for r in rows(A/'fec_spending_with_election_type.csv'):
        p = party.get((r['image_number'], r['candidate'].upper(), float(r['amount'])), '')
        if r['support_or_oppose'] == 'S' and p in ('DEM', 'DFL'):
            right[r['committee_id']] += float(r['amount'])
        elif r['support_or_oppose'] == 'O' and p == 'REP':
            if r['election_type'].startswith('P'):
                primary += float(r['amount'])*(r['committee_id'] in {x['number at the FEC'] for x in P})
            else:
                right[r['committee_id']] += float(r['amount'])
    need(round(sum(right[r['number at the FEC']] for r in P)/1e5) == 510 and round(primary/1e5) == 17, 'the $51.0 million of the notices')
    pats = Counter()
    for r in line:
        if r['committee_id'] == 'C00960781':
            pats[r['support_or_oppose']] += float(r['amount'])
    need(round(pats['O']) == round(pats['S']) == 455469 and round(pats['O']+pats['S']) == 910938, 'half of Principled Patriots')
    w = {r['committee_id']: r for r in rows(A/'left_names_right_side.tsv')}
    need(all((int(w[r['number at the FEC']]['raised']), int(w[r['number at the FEC']]['top_gave'])) == (draw_card.num(r['raised']), draw_card.num(r['largest giver gave'])) for r in F), 'the five')
    g = rows(A/'fec_montana_all_gifts.csv')
    need(sorted((r['image_num'], int(r['transaction_amt'])) for r in g) == sorted((r['image number at the FEC'], draw_card.num(r['dollars'])) for r in T), 'the 22 gifts')
    need(sum(int(r['transaction_amt']) for r in g if r['state'] == 'NY') == K['from New York'] and [int(r['transaction_amt']) for r in g if r['state'] == 'MT'] == [K['from Montana']], 'New York and Montana')
    need(sum(int(r['transaction_amt']) for r in g if r['occupation'] == 'FUND MANAGER') == K['from the fund manager in New York'], 'the fund manager')
    need(sum(int(r['transaction_amt']) for r in g if r['name'].startswith(('AMERICAN FEDERATION OF STATE', 'NATIONAL EDUCATION'))) == K['from two unions in Washington'], 'the two unions')

    def add(who, so, name):
        return sum(int(r['dollars']) for r in reg if (r['committee_id'], r['support_or_oppose'], r['cycle']) == (who, so, '2024') and name.upper() in r['candidate'])
    for what, v in (('the hunters’ spending for Jon Tester', add('C00493262', 'S', 'Tester')), ('the hunters’ spending against Tim Sheehy', add('C00493262', 'O', 'Sheehy')),
                    ('Building America’s spending for Kamala Harris in 2024', add('C00890392', 'S', 'Harris')),
                    ('Rural Freedom Network for Joe Biden in 2024', add('C00647966', 'S', 'Biden')), ('Rural Freedom Network for Kamala Harris in 2024', add('C00647966', 'S', 'Harris'))):
        need(0 <= K[what]-v <= 6, what)
    pp = [r for r in line if r['committee_id'] == 'C00960781' and r['support_or_oppose'] == 'O']
    need({r['candidate'] for r in pp} == {r['against the Republican'] for r in R} and {r['party'] for r in pp} == {'REP'}, 'the 19 races')
    need([(r['giver'], float(r['amount'])) for r in rows(A/'fec_gifts_1000_and_more.tsv') if r['committee_id'] == 'C00960781'] == [('BUILDING AMERICA', 250000)], 'the one gift')
    who = next(r['tres_nm'] for r in rows(A/'fec_committee_list_2026.csv') if r['cmte_id'] == 'C00647966')
    need(sum(int(r['transaction_amt']) for r in rows(A/'fec_rural_freedom_all_gifts.csv') if r['name'] == who and r['city'] == 'PITTSFIELD' and int(r['transaction_amt']) > 0) == 711058, 'the treasurer')
    print(len(Q), 'quotations found,', len(line), 'lines of spending and', len(g), 'gifts added up again.')


def check(args):
    num = draw_card.num
    P, G, T, F, R, Q, C = [draw_card.table(n) for n in ('the_16_pacs', 'montana_hunters_gifts_by_state', 'montana_hunters_22_gifts', 'five_names_of_the_left', 'principled_patriots_19_races', 'quotations', 'what_was_counted')]
    K = {r['what']: num(r['count']) for r in C}
    total, big = K['dollars the 15 spent that way'], K['dollars of the Republican Accountability PAC']
    need(len(P) == K['of these, PACs that spent against their name'] == 15 and sum(num(r[SPENT]) for r in P) == total == 50509920 and num(P[0][SPENT]) == big and total-big == K['dollars of the other 14'], 'the $51 million')
    need(all(num(r[SPENT]) >= 10000 and num(r[SPENT]) >= .8*(num(r[SPENT])+num(r['spent the other way'])) for r in P), 'the rule')
    need(all(abs(float(r['share of all it raised'][:-1])-100*num(r['largest giver gave'])/num(r.get('raised') or r['raised, 2021 to 2026'])) < .051 for r in P+F), 'the shares')
    need(len(F) == K['of these, PACs that worked for the other side'] == 5 and sum(num(r['raised']) for r in F) == K['dollars the five raised'], 'the $7.3 million')
    by, n = Counter(), Counter()
    for r in T:
        by[r['state']] += num(r['dollars'])
        n[r['state']] += 1
    need(len(T) == 22 and all((by[r['state']], n[r['state']]) == (num(r['dollars']), int(r['gifts'])) for r in G) and sum(by.values()) == K['gifts to the Montana hunters for 2024'], 'the hunters’ gifts')
    need(len(R) == K['races of Principled Patriots PAC'] == 19 and all(abs(num(r['dollars against'])-num(r['dollars for'])) < 2 for r in R), 'the races')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Patriots, Hunters, Republicans: 15 PACs spent $51 million helping Democrats\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    need(all(f"| [{r['PAC']}]({r['address']}) | {r['raised, 2021 to 2026']} | {r[SPENT]} | {r['largest giver']} | {r['share of all it raised']} |" in lines for r in P), 'the 15 on the page')
    need(all(f"| {r['state']} | {r['gifts']} | {r['dollars']} | {r['share']} |" in lines for r in G), 'the states on the page')
    need(all(f"| [{r['PAC']}]({r['address']}) | {r['raised']} | {r['largest giver']} | {r['share of all it raised']} |" in lines for r in F), 'the five on the page')
    need(all(f"| {r['about']} | [{r['document']}]({r['address']}) | {r['exact words']} | {r['day']} |" in lines for r in Q), 'the quotations on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    head = page.split('## The 15 PACs')[0]
    need(all(f'${v:,}' in head for v in (total, big, total-big, K['from New York'], K['gifts to the Montana hunters for 2024'], K['from Montana'])), 'the sums in the first lines')
    body = page.split('## The Montana hunters')[1].split('## Every quotation')[0]
    need(all(f'${K[k]:,}' in body for k in K if k.startswith(('from two', 'the hunters', 'Building', 'Rural', 'dollars the five'))), 'the sums in the words')
    files = {}
    for r in rows(ROOT/'sources.tsv'):
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, P, G, T, F, R, Q, K, files)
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
