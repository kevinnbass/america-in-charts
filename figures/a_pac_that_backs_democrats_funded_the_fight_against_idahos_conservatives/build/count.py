"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its source and counts the words again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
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


def text(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'))
        s = html.unescape(re.sub('<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'")


def money(s):
    return int(s.replace('$', '').replace(',', ''))


def papers(folder, Q, R, G, F, C):
    texts = {n: text(folder/n) for n in {r['saved file'] for r in Q}}
    for r in Q:
        s = texts[r['saved file']]
        need(r['exact words'] in s and r['exact words']+'zz' not in s, 'not in its source: '+r['exact words'][:60])
    m = texts['idahoed.html']
    m = m[m.index('Money spent in opposition'):m.index('Money spent in support')]
    amounts = re.findall(r'\$[\d,]+', m)
    need(len(amounts) == 14 and sum(map(money, amounts[:13])) == money(amounts[13]) == 482554, 'the list, counted again')
    for r in R:
        need(re.search(re.escape(r['candidate'])+r' \$'+f"{int(r['dollars spent against']):,} ", m), 'the list: '+r['candidate'])
        n = r['page of the canvass']
        s = subprocess.run(['pdftotext', '-layout', '-f', n, '-l', n, str(folder/'id_canvass.pdf'), '-'], capture_output=True, text=True, check=True).stdout
        kind, no = re.match(r'(Senate|House), District (\d+)', r['seat']).groups()
        need(re.search(('State Senator' if kind == 'Senate' else 'State Representative')+' District '+no+r'\b.* - Republican', s), 'the ballot: '+r['candidate'])
        votes = [money(v) for v in re.search(r'Contest Total\s+(.+)', s)[1].split()]
        votes = votes[:len(votes)-4]
        need(int(r['votes']) in votes and int(r['votes of the opponent']) == max(v for v in votes if v != int(r['votes'])), 'the votes: '+r['candidate'])
    got = {}
    for line in (folder/'fec_waybackpac_all_gifts_to_candidates_2026.txt').read_text().splitlines()[1:]:
        c = [x.strip() for x in line.split(' | ')]
        got.setdefault((c[0], c[2]), []).append(int(c[8]))
    for n in ('2020959', '2053042'):  # the two gifts that stand in the PAC's reports and not in the commission's file
        for c in (x.split('\x1c') for x in (folder/(n+'.fec')).read_text(encoding='latin-1').split('\n') if 'D-42299-B' in x or 'D-49125-B' in x):
            i = next(k for k in c if re.fullmatch(r'[HS]\d\w\w\d{5}', k))
            got.setdefault((i, {'S6SD01117': 'IND', 'H6KS02276': 'DEM'}[i]), []).append(int(float(next(k for k in c if re.fullmatch(r'\d+\.\d\d', k)))))
    late = [[k for k in x.split('\x1c') if k] for x in (folder/'2034223.fec').read_text(encoding='latin-1').split('\n') if 'R-1573182-A' in x]
    need(len(late) == 1 and 'Western Futures Fund' in late[0] and '500000.00' in late[0] and '20261002' in late[0], 'the gift of October 2')
    three = [x for x in (folder/'1982527.fec').read_text(encoding='latin-1').split('\n') if x.startswith('SB29') and 'Defend and Protect Idaho' in x]
    need(sum(int(float(re.search(r'\x1c(\d+\.\d\d)\x1c', x)[1])) for x in three) == 350000 and len(three) == 3, 'the three payments')
    party = {'Democrat': 'DEM', 'independent': 'IND'}
    need(got.keys() == {(r['number of the candidate at the FEC'], party[r['party']]) for r in G}, 'the 20, counted again')
    for r in G:
        need(sum(got[r['number of the candidate at the FEC'], party[r['party']]]) == int(r['dollars']), 'gifts to '+r['candidate'])
    w = [x.split(' | ') for x in (folder/'fec_waybackpac_western_futures_2026.txt').read_text().splitlines() if x.startswith('WESTERN FUTURES')]
    need(sorted([int(x[2]) for x in w]+[500000]) == sorted(int(r['dollars']) for r in F), 'the five gifts')
    v = [int(x.split(' | ')[4]) for x in (folder/'fec_waybackpac_givers_2026.txt').read_text().splitlines()]
    v.sort(reverse=True)
    need([str(v[0]+500000), str(v[1])] == [r['number'] for r in C[-2:]], 'the largest givers')
    print(len(Q), 'quotations found;', len(R), 'candidates with votes,', len(G), 'receivers and', len(F), 'gifts counted again.')


def check(args):
    Q, R, G, F, C = [draw_card.table(n) for n in ('quotations', 'the_13_candidates', 'who_the_pac_gave_to', 'western_futures_to_the_pac', 'what_was_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# A PAC that backs Democrats funded the fight against Idaho's conservatives\n") and len(alt) < 1000, 'headline or ALT')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q in r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    for r in R:
        need(r['result'] == ('won' if int(r['votes']) > int(r['votes of the opponent']) else 'lost'), 'result: '+r['candidate'])
        need(f"| {r['candidate']} | {r['seat']} | ${int(r['dollars spent against']):,} | {r['result']} | {int(r['votes']):,} |" in page, 'row on the page: '+r['candidate'])
    for r in G:
        need(f"| {r['candidate']} | {r['party']} | {r['office']}, {r['state']} | ${int(r['dollars']):,} |" in page, 'row on the page: '+r['candidate'])
    side = {k: sum(int(r['dollars spent against']) for r in R if r['result'] == k) for k in ('lost', 'won')}
    n = [len(R), [r['result'] for r in R].count('lost'), [r['ballot'] for r in R].count('Republican'), side['lost'], side['won'], len(G)]
    n += [sum(r['party'] == p for r in G) for p in ('Democrat', 'independent', 'Republican')]+[sum(int(r['dollars']) for r in G), sum(int(r['dollars']) for r in F)]
    need(n == [int(r['number']) for r in C[:11]] and side['lost']+side['won'] == 482554, 'the counts')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, R, G, F, C)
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
