"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and compares every gift and payment."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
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


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if p.suffix == '.tsv' else csv.DictReader(f))


def papers(A, G, E, T, Q, N, R, files):
    cents = lambda v: f'${v:,.2f}'
    for q in Q:
        s = re.sub(r'\s+', ' ', (A/files[q['address']]).read_text(encoding='utf-8'))
        need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
    F = rows(A/'fec_alaska_values_pac.csv')
    iso = lambda r: '-'.join((r['date'][:4], r['date'][4:6], r['date'][6:]))
    now = Counter((r['name'].replace(' INC', '').title(), iso(r), f"${float(r['amount']):,.0f}") for r in F if r['line'] == 'SA11AI')
    need(now == Counter((r['donor'], r['day'], r['dollars']) for r in G), 'the gifts, line by line')
    now = Counter((iso(r), r['name'], {'S': 'for Gerald Heikes', 'O': 'against Dan Sullivan'}[r['for_S_or_against_O']], cents(float(r['amount']))) for r in F if r['line'] == 'SE')
    need(now == Counter((r['day'], r['paid to'], r['for or against'], r['dollars']) for r in E), 'the spending, line by line')
    full = {r['line']: float(r['amount'] or r['year_to_date'] or 0) for r in F if r['line'].startswith('TOTAL')}
    need([f'${v:,.0f}' for v in full.values()] == [N['dollars the PAC took in'], N['dollars the PAC spent in all']], 'the totals of the report')
    tie = Counter((r['tax_year'], f"${float(r['grant_amount']):,.0f}") for r in rows(A/'irs_gifts_to_the_three_groups.csv') if r['filer_name'] == 'SIXTEEN THIRTY FUND' and r['recipient_name'].startswith('WESTERN FUTURES'))
    tie += Counter((f"{r['date'][4:]}-{r['date'][:2]}-{r['date'][2:4]}", f"${float(r['amount']):,.0f}") for r in rows(A/'fec_smp_gifts_2026.csv') if r['name'] == 'AMERICAN OPPORTUNITY ACTION')
    need(tie == Counter((r['when'], r['dollars']) for r in T), 'what ties the donors, line by line')
    smp = {(r['party'][:3], r['for_s_or_against_o']): 0 for r in rows(A/'fec_smp_spending_2020_2022.csv')}
    for r in rows(A/'fec_smp_spending_2020_2022.csv'):
        smp[r['party'][:3], r['for_s_or_against_o']] += int(r['dollars'])
    need([f'${smp[z]:,}' for z in (('REP', 'O'), ('DEM', 'S'), ('DEM', 'O'))] == [N['dollars that super PAC spent '+z] for z in ('against Republicans', 'for Democrats', 'against a Democrat')], 'the super PAC for Democrats')
    give, use = rows(A/'fec_right_for_alaska_gifts.csv'), rows(A/'fec_right_for_alaska_spending.csv')
    g = lambda *k: f"${sum(float(r['amount']) for r in give if r['name'] in k or r['entity'] in k):,.0f}"
    u = lambda *k: cents(sum(float(r['amount']) for r in use if r['candidate'].split(',')[0].upper() in k))
    now = [g('LIBERTY FORCE ACTION FUND'), g('SIXTEEN THIRTY FUND'), g('IND'), u('SULLIVAN'), u('HEIKES'), u('SOUTHWORTH'), u('SULLIVAN', 'HEIKES'), u('SULLIVAN', 'HEIKES', 'SOUTHWORTH')]
    need(now == [r['dollars'] for r in R] and now[-1] == cents(float(rows(A/'fec_right_for_alaska_totals.csv')[0]['independent_expenditures'])), 'the other PAC in the primary')
    w = (A/'wiki_alaska.txt').read_text(encoding='utf-8')
    for name, what in (('Mary Peltola', 'Mary Peltola'), ('Dan S. Sullivan (incumbent)', 'Dan Sullivan'), ('Gerald L. Heikes', 'Gerald Heikes')):
        need(re.search(re.escape(name)+r'\s+'+N['votes for '+what]+r'\s', w), 'votes for '+what)
    need(re.search(re.escape('Mary Peltola')+r'\s+'+N['votes for Mary Peltola']+r'\s+'+re.escape(N['percent for Mary Peltola in the first count'])+r'\s', w) and re.search(r'Total votes\s+'+N['votes for all candidates']+r'\s', w), 'the first count')
    print(len(Q), 'quotations found,', len(G)+len(E)+len(T), 'gifts and payments compared line by line.')


def check(args):
    G, E, T, Q, C, R = [draw_card.table(n) for n in ('gifts_to_the_pac', 'spending_of_the_pac', 'what_ties_the_donors_to_the_left', 'quotations', 'what_was_counted', 'the_other_pac_in_the_primary')]
    N, num = {r['what']: r['count'] for r in C}, draw_card.num
    need(num(N['votes for Mary Peltola'])-num(N['votes for Dan Sullivan']) == num(N['Peltola’s lead over Sullivan']), 'the lead')
    need(N['percent for Mary Peltola in the first count'] == f"{100*num(N['votes for Mary Peltola'])/num(N['votes for all candidates']):.2f}", 'the percent in the first count')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# An "electgop" PAC spent $3.75 million to beat a Republican senator\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    for X in (G, E, T, C, R):
        need(all('| '+' | '.join(r.values())+' |' in lines for r in X), 'a table on the page')
    need(all(f"| {r['who']} | {r['about']} | [{r['document']}]({r['address']}) | {r['exact words']} | {r['day']} |" in lines for r in Q), 'the quotations on the page')
    head = page.split('## Every quotation')[0]
    need(all(N[k] in head for k in ('dollars for ads, mail and texts', 'dollars from Western Futures Fund', 'dollars from American Opportunity Action', 'dollars from the Sixteen Thirty Fund to Western Futures Fund')), 'the sums in the first lines')
    files = {}
    for r in rows(ROOT/'sources.tsv'):
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, G, E, T, Q, N, R, files)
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
