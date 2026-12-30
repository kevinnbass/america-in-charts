"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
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
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'").strip()


def cents(s):
    return round(float(s.strip('$').replace(',', ''))*100)


def check(args):
    Q, C, K, B = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'five_highest_paid_contractors', 'payments_of_bidens_campaign_to_the_agency')]
    N, W = {r['what']: r['count'] for r in C}, {r['what']: r['exact words'] for r in Q}
    total = sum(cents(r['dollars']) for r in B)
    need(len(B) == 33 == int(N["payments of Biden's campaign to the agency"]) and total == cents(N['dollars in those payments']) == 4137362728, "the payments of Biden's campaign")
    need(sum(cents(r['dollars']) for r in B if r['purpose in the report'] == 'POLLING') == cents(N['of these, for polling']), 'polling')
    for y, who, k in (('2021', 'BULLY PULPIT INTERACTIVE', 'the payment, how much'), ('2023', 'FOX NEWS NETWORK LLC', 'Fox News, how much')):
        five = [r for r in K if r['year'] == y]
        need(len(five) == 5 and [cents(r['paid']) for r in five] == sorted((cents(r['paid']) for r in five), reverse=True), 'five contractors '+y)
        need(five[1]['contractor'] == who and cents(five[1]['paid']) == int(W[k])*100, 'second place '+y)
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# The group behind Republican Voters Against Trump paid Biden's ad agency\n") and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    need(all(f"| {r['who says it']} | \"{r['exact words']}\" | [{r['document and place']}]({r['address']}) | {r['day']} |" in lines for r in Q), 'a quotation on the page')
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    need(all(f"| {r['year']} | {r['place']} | {r['contractor']} | {r['services, in the words of the return']} | {r['paid']} |" in lines for r in K), 'the contractors on the page')
    need('paid Bully Pulpit Interactive $896,146 for advertising in 2021.' in page and 'paid the agency $41,373,627.28 in 2020' in page and 'paid Fox News $1,075,026 for advertising' in page, 'the sums on the page')
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            files[r['address']] = r['file']
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        raw = {a: (args.papers/f).read_text(encoding='utf-8-sig') for a, f in files.items() if not a.startswith('tables/')}
        for r in Q:
            s = flat(raw[r['address']])
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        for r in K:
            groups = [flat(m) for m in re.findall('<ContractorCompensationGrp>(.*?)</ContractorCompensationGrp>', raw[r['address']], re.S)]
            need(len(groups) == 5 and groups[int(r['place'])-1].startswith(r['contractor']) and groups[int(r['place'])-1].endswith(f"{r['services, in the words of the return']} {cents(r['paid'])//100}"), 'contractor: '+r['contractor'])
        fec = next(s for a, s in raw.items() if 'docquery.fec.gov' in a)
        again = sorted((r['tran_id'], r['transaction_dt'], cents(r['transaction_amt']), r['purpose']) for r in csv.DictReader(fec.splitlines(), delimiter='\t'))
        need(again == sorted((r['number of the payment'], r['day'], cents(r['dollars']), r['purpose in the report']) for r in B), 'the payments, one by one')
        A21 = next(s for a, s in raw.items() if '2023_TEOS' in a)
        need(max(int(v) for v in re.findall(r'<ExpenseAmt>(\d+)<', A21)) == cents(N['cost of the Republican Accountability Project in 2021'])//100, 'the largest project')
        print(len(Q), 'quotations found,', len(K), 'contractors and', len(B), 'payments counted again.')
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
