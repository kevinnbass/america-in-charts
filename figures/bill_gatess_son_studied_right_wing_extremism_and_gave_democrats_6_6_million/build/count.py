"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its source and counts the gifts again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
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


def flat(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'")


def text(p):
    if p.suffix == '.pdf':
        return flat(subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'))
    return flat(html.unescape(re.sub('<[^>]+>', '', s)))


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def papers(folder, Q, G, R, num):
    texts = {n: text(folder/n) for n in {r['saved file'] for r in Q}}
    for r in Q:
        s, q = texts[r['saved file']], flat(r['exact words'])
        need(q in s and q+'zz' not in s, 'not in its source: '+q[:60])
    # second rule: every line of the receivers' own reports, memo lines too (they cancel out), plus ActBlue where the receiver has none
    raw = rows(folder/'fec_rory_gates_2025_2026_all_lines.csv')
    own, act = Counter(), Counter()
    for r in raw:
        v = int(float(r['transaction_amt']))*(-1 if r['transaction_tp'].startswith('22') else 1)
        if r['cmte_id'] == 'C00401224':
            act[r['other_id']] += v
        else:
            own[r['cmte_id']] += v
    for c in act:
        if c not in own:
            own[c] = act[c]
    need(dict(own) == {r['number at the FEC']: int(r['dollars']) for r in R}, 'the gifts, counted again')
    party = {'DEM': 'Democrats', 'DFL': 'Democrats', 'IND': 'independent', 'REP': 'Republican'}
    for m in rows(folder/'fec_receivers_and_party_2026.csv'):
        if m['cand_name']:
            r = [r for r in R if r['number at the FEC'] == m['cmte_id']]
            need(len(r) == 1 and r[0]['counted as'] == party[m['cand_pty_affiliation']], 'party: '+m['cmte_nm'])
    old = rows(folder/'fec_rory_gates_2023_2024_all_lines.csv')
    for c, what in (('C00669259', 'to FF PAC on Oct. 18, 2024'), ('C00496075', 'to Rand Paul in 2024'), ('C00459255', 'to Todd Young in 2024')):
        need(sum(int(float(r['transaction_amt'])) for r in old if r['cmte_id'] == c) == num[what], what)
    lone = Counter()
    for r in rows(folder/'fec_lone_star_rising_all_reports_of_spending.csv'):
        lone[r['sup_opp'], r['cand_name']] += float(r['exp_amo'])
    need(round(lone['O', 'Paxton, Warren']) == num['Lone Star Rising PAC, spent against Ken Paxton'], 'against Paxton')
    need(round(lone['O', 'Crockett, Jasmine']) == num['Lone Star Rising PAC, spent against a Democrat'], 'against Crockett')
    hmp = [r for r in rows(folder/'fec_spending_by_receiver_2026.csv') if (r['spe_id'], r['sup_opp'], r['cand_pty_aff']) == ('C00495028', 'O', 'REPUBLICAN PARTY')]
    need(bool(hmp), 'HMP in the file of reports')
    hmp = [r for r in rows(folder/'fec_spending_by_receiver_2026.csv') if (r['spe_id'], r['sup_opp'], r['cand_pty_aff']) == ('C00495028', 'O', 'DEMOCRATIC PARTY')]
    need(int(float(hmp[0]['usd'])) == num['HMP, spent against Democrats'], 'HMP against Democrats')
    print(len(Q), 'quotations found;', len(raw), 'lines of gifts counted again by a second rule.')


def check(args):
    Q, G, R, C = [draw_card.table(n) for n in ('quotations', 'every_gift_2025_2026', 'receivers_2025_2026', 'what_was_counted')]
    num = {r['what']: int(r['number']) for r in C}
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Bill Gates\'s son studied "Right Wing Extremism" and gave Democrats $6.6 million\n') and len(alt) < 1000, 'headline or ALT')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(flat(q) in flat(r['exact words']) for r in Q), 'quoted on the page only: '+q[:60])
    s = Counter()
    for r in G:
        s[r['number at the FEC']] += int(r['dollars'])
    need(dict(s) == {r['number at the FEC']: int(r['dollars']) for r in R}, 'gifts against receivers')
    side = Counter()
    for r in R:
        side[r['counted as']] += int(r['dollars'])
    for k, what in (('Democrats', 'to Democrats and groups that work for them'), ('not counted for a party', 'to groups not counted for a party'), ('independent', 'to independents'), ('Republican', 'to Republicans')):
        need(side[k] == num[what], what)
    need(sum(side.values()) == num['all gifts, 2025 and 2026'], 'the sum')
    need(round(sum(float(r['dollars']) for r in draw_card.table('hmp_against_republicans'))) in (num['HMP, spent against Republicans'], num['HMP, spent against Republicans']-1), 'HMP, the rows added up')
    for r in C:
        need(f"{int(r['number']):,}" in page, 'number not on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, G, R, num)
    for link in re.findall(r'\]\((?!<?https:)([^)#]+)[^)]*\)', page+limits):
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
