"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts all gift lines again."""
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
RIGHT, LEFT = 'right[ -]wing|far[ -]right', 'left[ -]wing|far[ -]left|radical left|leftist'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def usd(s):
    return int(s.strip('$').replace(',', ''))


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'")


def gifts(s):
    """every gift paid in one return: purpose, dollars"""
    out = []
    for m in re.finditer(r'<(GrantOrContributionPdDurYrGrp|RecipientTable)>(.*?)</\1>', s, re.S):
        v = [re.search(f'<(?:{k})>([^<]*)<', m[2]) for k in ('GrantOrContributionPurposeTxt|PurposeOfGrantTxt', 'Amt|CashGrantAmt')]
        out.append([html.unescape(x[1]) if x else '' for x in v])
    return out


def check(args):
    Q, C, G, R = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'gift_lines_that_name_a_side', 'all_27_returns')]
    N = {r['what']: r['count'] for r in C}
    paid = lambda w: sum(usd(r['paid']) for r in Q if r['what'] == w)
    need(paid('the playbook') == usd(N['paid for the playbook']) == 100000, 'the playbook')
    need(paid('the podcast') == usd(N['paid for the podcast']) == 64560, 'the podcast')
    need(len(R) == int(N['returns']) and sum(int(r['gift lines']) for r in R) == usd(N['gift lines']), 'the returns')
    need(all(int(r['gifts paid'])+int(r['approved for later']) == int(r['gift lines']) for r in R) and sum(int(r['approved for later']) for r in R) == usd(N['of these, approved for later']), 'paid and approved')
    need(sum(bool(re.search(RIGHT, r['purpose'], re.I)) for r in G) == int(N['lines that name the right wing or far right']) == 9, 'nine lines')
    need(not any(re.search(LEFT, r['purpose'], re.I) for r in G) and N['lines that name the left wing or far left'] == '0', 'no line on the left')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Soros\'s foundation paid $100,000 for lessons from "anti-right wing" activists\n') and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(any(all(r[k] in x for k in ('what', 'exact words', 'address', 'paid', 'day', 'document and place')) for x in page.splitlines()), 'row on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in page for r in C), 'the counts on the page')
    need(all(f"| {r['what']} | {r['giver']} | {r['tax year']} | {r['dollars']} | {r['paid or approved']} |" in page for r in G), 'the lines on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = (args.papers/r['file']).read_text(encoding='utf-8-sig', errors='replace')
            if r['paid'] != '–':
                g = gifts(s)
                hit = [i for i, v in enumerate(g, 1) if r['exact words'] in v[0] and int(v[1]) == usd(r['paid'])]
                need(len(hit) == 1 and f'line {hit[0]:,} of {len(g):,}' in r['document and place'], 'quotation: '+r['exact words'][:60])
            elif r['exact words'] == 'TRUSTEE/CHAIR':
                need(re.search(r'GEORGE SOROS</PersonNm>(?:(?!</PersonNm>).)*?<TitleTxt>TRUSTEE/CHAIR</TitleTxt>\s*<AverageHrsPerWkDevotedToPosRt>25\.0<', s, re.S), 'the chair')
            else:
                need(r['exact words'] in flat(s) and r['exact words']+'zz' not in flat(s), 'quotation: '+r['exact words'][:60])
        with (args.papers/'open_society_gift_lines_20261230.tsv').open(encoding='utf-8', newline='') as f:
            A = list(csv.DictReader(f, delimiter='\t'))
        need(len(A) == usd(N['gift lines']), 'the lines, counted again')
        for r in R:
            v = [a for a in A if a['object_id']+'_public.xml' == r['IRS file']]
            need(len(v) == int(r['gift lines']) and sum(a['schedule'] == 'PF-future' for a in v) == int(r['approved for later']), 'return '+r['IRS file'])
        for k, rule in (('lines that name the right wing or far right', RIGHT), ('lines that name the left wing or far left', LEFT), ('lines with left-leaning', 'left-leaning'), ('lines on trends from the left and right', 'from the left and right')):
            hit = sorted((a['object_id']+'_public.xml', int(float(a['grant_amount']))) for a in A if re.search(rule, a['purpose'], re.I))
            need(len(hit) == int(N[k]) and hit == sorted((r['IRS file'], usd(r['dollars'])) for r in G if re.search(rule, r['purpose'], re.I)), k)
        for i in {r['file'] for r in Q if r['file'].endswith('.xml')}:
            n = len(gifts((args.papers/i).read_text(encoding='utf-8-sig')))
            v = [a for a in A if a['object_id'] == i[:-4] and a['schedule'] in ('PF-paid', 'I')]
            need(n == len(v), 'lines in the return itself: '+i)
        print(len(Q), 'quotations found,', f'{len(A):,}', 'lines counted again.')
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
