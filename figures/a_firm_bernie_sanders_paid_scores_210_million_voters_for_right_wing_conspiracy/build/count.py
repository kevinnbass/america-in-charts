"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts names and payers again."""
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
TITLE = 'A firm Bernie Sanders paid scores 210 million voters for "right_wing_conspiracy"'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(re.sub('<[^>]+>', ' ', s)).replace('\u200b', '').replace('\u2019', "'")
    return re.sub(r'\s+', ' ', s)


def check(args):
    Q, N, T, C, K = [draw_card.table(n) for n in ('quotations', 'all_300_inside_names', 'the_test_on_page_76', 'all_42_payers', 'what_was_counted')]
    k = {r['what']: r['number'] for r in K}
    right = [r['inside name as printed'] for r in N if r['has right_wing'] == 'yes']
    need(len(N) == 300 and right == ['q_right_wing_conspiracy_possible_aw']*2 and all(r['has left_wing'] == 'no' for r in N), 'the inside names')
    need((k['inside names in the guide'], k['inside names with right_wing'], k['inside names with left_wing']) == ('300', '2', '0'), 'the counts of names')
    need([int(r['of 100, counted as believers']) for r in T] == [3, 2, 1, 14, 8, 12, 23, 24, 30, 51], 'the test')
    need(all(int(r['of 100, counted as believers'])+int(r['of 100, said definitely no']) == 100 for r in T), 'of 100')
    party = [r['party in the FEC file'] for r in C]
    need(len({r['committee id'] for r in C}) == 42 and [party.count(p) for p in ('Democratic', 'independent', 'none given', 'Republican')] == [31, 1, 10, 0], 'the payers')
    need([(r['committee'], r['dollars']) for r in C[:2]] == [('BERNIE 2020', '1982210.86'), ('BERNIE 2016', '1566101.53')], 'the two campaigns')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and '$3,548,312.39' in page, 'headline or sum')
    need(all(r['exact words'] in page for r in Q), 'the quotations on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        raw = {f: (args.papers/f).read_text(encoding='utf-8', errors='replace') for f in {r['saved file'] for r in Q}}
        guide = raw['haystaq_guide_2025.txt'].split('\f')
        for r in Q:
            m = re.fullmatch(r'page (\d+)', r['place'])
            text = clean(guide[int(m[1])-1] if m else raw[r['saved file']])
            w = clean(r['exact words'])
            need(w in text and w+'zz' not in text, 'not found: '+w[:60])
        again = [(str(i), m.strip()) for i, p in enumerate(guide, 1) for m in re.findall(r'Internal Haystaq Model Name:([^\n]+)', p)]
        need(again == [(r['page of the guide'], r['inside name as printed']) for r in N], 'the names, counted again')
        whole = raw['haystaq_guide_2025.txt'].lower()
        need(len(re.findall(r'right[ _-]?wing', whole)) == 2 and not re.findall(r'left[ _-]?wing', whole), 'right and left, counted again')
        with (args.papers/'fec_payments_to_haystaq.tsv').open(encoding='utf-8') as f:
            P = list(csv.DictReader((s for s in f if s[0] != '#'), delimiter='\t'))
        cents = {}
        for r in P:
            cents[r['committee_id']] = cents.get(r['committee_id'], 0)+round(float(r['dollars'])*100)
        need(cents == {r['committee id']: round(float(r['dollars'])*100) for r in C} and not any(r['party'].startswith('REP') for r in P), 'the payers, counted again')
        print(len(Q), 'quotations found, 300 names and 42 payers counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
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
