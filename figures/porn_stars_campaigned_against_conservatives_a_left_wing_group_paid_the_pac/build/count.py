"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and adds up the money again."""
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
TITLE = '# Porn stars campaigned against conservatives. A left-wing group paid the PAC.\n\n!['
SUMS = {'All that the PAC took in, 2023 and 2024': 722377.05, 'From United for Democracy': 650000, 'From everybody else': 72377.05,
        'All reported ad spending': 626210, 'Ad payments to the agency': 616000, 'Other payments to the agency': 9645.68}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(p):
    return re.sub(r'\s+', ' ', html.unescape(p.read_text(encoding='utf-8', errors='replace'))).replace('\u2019', "'")


def usd(v):
    return '$'+format(float(v), ',.2f').replace('.00', '')


def rows(p, sep='\t'):
    return [s.split(sep) for s in p.read_text(encoding='utf-8').splitlines() if s.strip()]


def papers(P, Q, M, G, B):
    text = {f: clean(P/f) for f in {r['file'] for r in Q}}
    for r in Q:
        need(r['exact words'] in text[r['file']] and r['exact words']+'zz' not in text[r['file']], 'not in its document: '+r['exact words'][:60])
    s = json.loads((P/'fec_auc_summary.json').read_text(encoding='utf-8'))
    need((s['cmte_id'], float(s['ttl_receipts']), float(s['ind_exp'])) == ('C00703082', 722377.05, 626210), 'the FEC summary')
    got = sorted((r[4][4:]+'-'+r[4][:2]+'-'+r[4][2:4], float(r[5])) for r in rows(P/'fec_auc_receipts.tsv') if r[0].startswith('UNITED FOR DEMOCRACY'))
    need(got == sorted((r['day'], float(r['dollars'])) for r in M if r['direction'] == 'in'), 'the two gifts')
    ads = rows(P/'fec_auc_expenditures.tsv')
    need(len(ads) == 8 and all(r[4:6] == ['TRUMP, DONALD J.', 'O'] for r in ads), 'eight ad payments, all against Donald Trump')
    need(sorted((r[1], float(r[2])) for r in ads) == sorted((r['day'], float(r['dollars'])) for r in M if r['direction'] == 'out'), 'the ad payments')
    need(sum(float(r[2]) for r in rows(P/'fec_auc_agency_other_payments.tsv')[1:]) == 9645.68, 'the other payments')
    need([r[2] for r in rows(P/'fec_auc_loan.tsv')[1:]] == ['30000'], 'the loan')
    tax = rows(P/'gifts_lake.tsv', '|')
    need(sorted((r[4], r[5], r[6]) for r in tax if r[0].startswith('UNITED FOR DEMOCRACY')) == sorted((r['receiver'], r['dollars'], r['purpose in the tax return']) for r in G), 'the 12 grants')
    need([(r[4], r[5]) for r in tax if r[0] == B['giver']] == [(B['receiver'], B['dollars'])], 'the gift to United for Democracy')
    print(len(Q), 'quotations found,', len(M), 'gifts and payments and', len(G)+1, 'grants found again.')


def check(args):
    Q, M, C, G, B = [draw_card.table(n) for n in ('quotations', 'money_of_the_pac', 'what_was_counted', 'gifts_of_united_for_democracy', 'gift_to_united_for_democracy')]
    need({r['what']: float(r['dollars']) for r in C} == SUMS, 'the sums')

    def add(k, who=''):
        return round(sum(float(r['dollars']) for r in M if r['direction'] == k and who in r['who']), 2)
    need([add('in'), add('out'), add('out', 'agency'), add('out, not an ad')] == [650000, 626210, 616000, 9645.68], 'the payments do not add up')
    need(len(G) == 12 and max(G, key=lambda r: int(r['dollars']))['receiver'] == 'ARTISTS UNITED FOR CHANGE' and B[0]['dollars'] == '2850000', 'the grants')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need('"'+r['exact words']+'"' in page, 'not on the page: '+r['exact words'][:60])
    for r in C:
        need(f"| {r['what']} | {usd(r['dollars'])} | {r['rule']} |" in page, 'sum on the page: '+r['what'])
    for r in M:
        need(f"| {r['day']} | {r['direction']} | {r['who']} | {usd(r['dollars'])} | {r['what the filing says']} |" in page, 'payment on the page: '+r['day'])
    for r in G:
        need(f"| {r['receiver']} | {usd(r['dollars'])} | {r['purpose in the tax return']} |" in page, 'grant on the page: '+r['receiver'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, M, G, B[0])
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
