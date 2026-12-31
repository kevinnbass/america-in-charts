"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds the gifts and the spending up again."""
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


def psv(p):
    return [s.split('|') for s in p.read_text(encoding='utf-8').splitlines() if s.strip()]


def papers(A, T, N, files):
    for q in T['quotations']:
        s = re.sub(r'\s+', ' ', (A/files[q['address']]).read_text(encoding='utf-8')).translate({8220: '"', 8221: '"', 8217: "'"})
        need(q['exact words'] in s and q['exact words']+'zz' not in s, 'quotation: '+q['exact words'][:60])
    pac = {'C00825091': 'Vote Alaska Before Party', 'C00692319': 'Voter Protection Project'}
    raw = psv(A/'fec_house_majority_pac_gifts_2024.psv')
    gifts = sorted((r[2][4:]+'-'+r[2][:2]+'-'+r[2][2:4], pac[r[4] if r[0] == 'C00495028' else r[0]], f'${int(r[3]):,}', r[8]) for r in raw)
    need(gifts == sorted((g['day'], g['to'], g['dollars'], g['FEC record']) for g in T['gifts_of_house_majority_pac']), 'the gifts, one by one')
    money, count = Counter(), Counter()
    for name, file, who, race, side, usd in (('Vote Alaska Before Party', 'fec_vote_alaska_2024_spending.psv', 0, None, 1, 4), ('Voter Protection Project', 'fec_voter_protection_2024_spending.psv', 0, 1, 3, 6)):
        for r in psv(A/file):
            k = name, r[who], 'AK' if race is None else r[1] if r[2] == '00' else r[1]+'-'+r[2], {'S': 'for', 'O': 'against'}[r[side]]
            money[k] += float(r[usd])
            count[k] += 1
    rowsof = T['spending_of_the_two_pacs']
    need(len(money) == len(rowsof), 'the names in the spending')
    for r in rowsof:
        k = r['PAC'], r['candidate as printed'], r['race'], r['for or against']
        need(f'${money[k]:,.0f}' == r['dollars'] and count[k] == int(r['lines']), 'spending added up again: '+k[1])
    total = {r[0]: r for r in psv(A/'fec_pac_summary_2024_two_pacs.psv')}
    took = float(total['VOTE ALASKA BEFORE PARTY'][1])
    given = sum(int(r[3]) for r in raw if 'C00825091' in (r[0], r[4]))
    need(f'${took:,.0f}' == N['dollars Vote Alaska Before Party took in, 2024'] and f'{100*given/took:.1f}%' == N['share of that from House Majority PAC'], 'the share')
    for r in T['votes']:
        s = re.sub(r'\s+', ' ', (A/files[r['address']]).read_text(encoding='utf-8'))
        near = [m.end() for m in re.finditer(re.escape(r['candidate']), s)]
        need(any(re.search(r'(?<![\d,])'+r['votes']+r'(?![\d,])', s[i:i+400]) for i in near), 'votes: '+r['candidate'])
    print(len(T['quotations']), 'quotations found,', len(raw), 'gifts and', sum(count.values()), 'lines of spending added up again,', len(T['votes']), 'vote counts found.')


def check(args):
    T = {n: draw_card.table(n) for n in ('quotations', 'what_was_counted', 'gifts_of_house_majority_pac', 'spending_of_the_two_pacs', 'votes')}
    N, num, G = {r['what']: r['count'] for r in T['what_was_counted']}, draw_card.num, T['gifts_of_house_majority_pac']
    need(len(G) == 11 and sum(num(g['dollars']) for g in G) == num(N['dollars to the two PACs in 2024']) == 11805000, 'the eleven gifts')
    need(num(N['dollars from October 15 to October 30']) == 6805000 and N['dollars Voter Protection Project spent for Tom Pruss'] == '$423,263', 'the $6.8 million and the $423,263')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# House Democrats pitched a man who, they said, believes man-made climate change is "bad science"\n') and len(alt) < 1000, 'headline or ALT')
    lines = set(page.splitlines())
    for n, cols in (('quotations', ('who', 'about', 'document', 'exact words', 'day')), ('what_was_counted', ('what', 'count', 'rule')), ('gifts_of_house_majority_pac', ('day', 'to', 'dollars', 'reported by', 'FEC record')), ('spending_of_the_two_pacs', ('PAC', 'candidate as printed', 'race', 'for or against', 'dollars', 'lines')), ('votes', ('race', 'count', 'candidate', 'party', 'votes'))):
        for r in T[n]:
            need('| '+' | '.join(f"[{r[c]}]({r['address']})" if c in ('document', 'race') and 'address' in r else r[c] for c in cols)+' |' in lines, 'on the page: '+n+', '+r[cols[1]][:50])
    head = page.split('## Every quotation')[0]
    need(all(N[k] in head for k in ('dollars from October 15 to October 30', 'dollars Voter Protection Project spent for Tom Pruss')), 'the sums in the first lines')
    files = {}
    for r in rows(ROOT/'sources.tsv'):
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, T, N, files)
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
