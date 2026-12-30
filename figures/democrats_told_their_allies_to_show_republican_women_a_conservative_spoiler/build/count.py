"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds the PAC's spending up again."""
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


def papers(A, O, S, Q, N, files):
    for q in Q:
        s = re.sub(r'\s+', ' ', (A/files[q['address']]).read_text(encoding='utf-8'))
        need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
    line, money, count, slip = rows(A/'fec_our_heritage_matters_spending.csv'), Counter(), Counter(), 0
    for r in line:
        if r['sup_opp'] == 'S' and r['cand_pty_aff'] == 'REPUBLICAN PARTY':
            slip += float(r['exp_amo'])
            continue
        seat = 'Senate' if r['can_office'] == 'S' else 'House' if r['can_office_dis'] == '00' else f"House, district {int(r['can_office_dis'])}"
        k = r['sup_opp'], r['cand_name'], seat
        money[k] += float(r['exp_amo'])
        count[k] += 1
    need(len(money) == len(O)+len(S), 'the names')
    for so, T in (('O', O), ('S', S)):
        for r in T:
            k = so, r['name in the notice'], r['seat']
            need(f'${money[k]:,.0f}' == r['dollars'] and count[k] == int(r['lines']), 'spending added up again: '+r['name in the notice'])
    both = {so: sum(v for k, v in money.items() if k[0] == so) for so in 'OS'}
    need([f'${v:,.0f}' for v in (both['O'], both['S'], slip, both['O']+both['S']+slip)] == [N[k] for k in ('dollars against Republicans', 'dollars for outsiders', 'dollars marked for a Republican, a slip', 'dollars in all lines')], 'the sums, added up again')
    need(len(line) == int(N['lines of spending in the notices']) and len({r['can_office_state'] for r in line if r['sup_opp'] == 'O'}) == int(N['states']), 'lines and states')
    need(len({r['cand_name'] for r in line if r['sup_opp'] == 'O'}) == int(N['Republicans attacked']) and {r['cand_name'] for r in line if r['sup_opp'] == 'O' and r['cand_pty_aff'] != 'REPUBLICAN PARTY'} == {'Hinson, Ashley', 'MCGUIRE, JOHN'} and not any('DEMOCRAT' in r['cand_pty_aff'].upper() for r in line), 'only Republicans attacked')
    m = next(r for r in rows(A/'fec_pac_summary_dec27.csv') if r['cmte_id'] == 'C00963736')
    need([f'${float(m[k]):,.0f}' for k in ('ind_exp', 'ttl_receipts')] == [N['dollars in the FEC’s summary file'], N['dollars the PAC took in']], 'the summary file')
    print(len(Q), 'quotations found,', len(line), 'lines of spending added up again.')


def check(args):
    O, S, Q, C = [draw_card.table(n) for n in ('against_35_republicans', 'for_the_outsiders', 'quotations', 'what_was_counted')]
    N, num = {r['what']: r['count'] for r in C}, draw_card.num
    need(len(O) == 35 == int(N['Republicans attacked']) and len({r['state'] for r in O}) == 18 == int(N['states']) and len({r['outsider'] for r in S}) == 26 == int(N['outsiders supported']), '35, 26 and 18')
    need(num(N['dollars for Lynn Chapman'])+num(N['dollars against David Flippo']) == num(N['dollars in Nevada’s 2nd District']) == 252122, 'the $252,000')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Democrats told their allies to show Republican women a conservative spoiler\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    need(all(f"| {r['Republican']} | {r['state']} | {r['seat']} | {r['dollars']} |" in lines for r in O), 'the 35 on the page')
    need(all(f"| {r['outsider']} | {r['state']} | {r['seat']} | {r['party in the notice']} | {r['dollars']} |" in lines for r in S), 'the outsiders on the page')
    need(all(f"| {r['who']} | {r['about']} | [{r['document']}]({r['address']}) | {r['exact words']} | {r['day']} |" in lines for r in Q), 'the quotations on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    head = page.split('## Every quotation')[0]
    need(all(N[k] in head for k in ('dollars in Nevada’s 2nd District', 'dollars for Lynn Chapman', 'dollars against David Flippo', 'dollars in all lines', 'dollars against Republicans', 'dollars for outsiders')), 'the sums in the first lines')
    files = {}
    for r in rows(ROOT/'sources.tsv'):
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, O, S, Q, N, files)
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
