"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its paper and adds up the returns again."""
import argparse
import csv
import hashlib
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'A charity pays for the projects. The job: "undermine support for MAGA"'
TWO, EVERY = 'the two projects', 'everything the charity spent'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(re.sub(r'<[^>]+>', ' ', t)).lower())


def again(path):
    """the second count, from the tree of the return: the program's cost, all spending added up from Part IX, column A, and No to campaigns and lobbying"""
    root = ET.fromstring(path.read_text(encoding='utf-8-sig'))
    tag = lambda e: e.tag.split('}')[-1]
    form = next(e for e in root.iter() if tag(e) == 'IRS990')
    cost = []
    for e in [form, *form]:
        kids = {tag(k): (k.text or '') for k in e}
        if 'ExpenseAmt' in kids and kids.get('Desc', '').startswith('Southern Crossroads and Appalachian People'):
            cost.append(int(kids['ExpenseAmt']))
    need(len(cost) == 1, 'the program in '+path.name)
    part9 = False
    total = 0
    for e in form:
        kids = {tag(k): (k.text or '') for k in e}
        if tag(e) == 'TotalFunctionalExpensesGrp':
            need(int(kids['TotalAmt']) == total, 'Part IX does not add up in '+path.name)
            part9 = True
        elif not part9 and 'TotalAmt' in kids and not {'BOYAmt', 'TotalRevenueColumnAmt'} & set(kids):
            total += int(kids['TotalAmt'])
    need(part9, 'no Part IX in '+path.name)
    said = [e.text for e in form.iter() if tag(e) in ('PoliticalCampaignActyInd', 'LobbyingActivitiesInd')]
    need(said == ['false', 'false'], 'its answers on campaigns and lobbying in '+path.name)
    return cost[0], total


def check(args):
    S, Y, Z = draw_card.table('the_sentences'), draw_card.table('spending_by_year'), draw_card.table('who_bore_the_staff_cost')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(S), len(Y), len(Z)) == (15, 4, 4), 'a row is missing')
    need([r['year'] for r in Y] == ['2022', '2023', '2024', '2025'], 'the years')
    for r in Y:
        n = [int(r[k]) for k in (TWO, 'education and action', 'management and fundraising', 'everything but the two projects', EVERY)]
        need(n[0]+n[1]+n[2] == n[4] and n[0]+n[3] == n[4], 'the parts of '+r['year'])
        need(all(f'${v:,}' in page for v in (n[0], n[1], n[2], n[4])) and f'${n[0]:,}' in alt and f'${n[4]:,}' in alt, 'a sum of '+r['year'])
        need(r['part in campaigns for or against candidates, its answer'] == r['lobbying, its answer'] == 'No', 'an answer of '+r['year'])
    total = sum(int(r[TWO]) for r in Y)
    need(total == 5862018 and f'${total:,}' in page and f'${total:,}' in alt, 'the four years')
    need((round(int(Y[0][TWO]), -5), round(int(Y[3][TWO]), -5)) == (1000000, 2200000), 'the heading of the bars')
    for r in Z:
        a, b = int(r['the charity']), int(r['the political group'])
        need(a+b == int(r['both']) and f'{100*a/(a+b):.1f}' == r['the charity in percent'] and f"| ${a:,} | ${b:,} | {r['the charity in percent']}% |" in page, 'staff cost '+r['year'])
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1300, 'headline or ALT')
    said = [flat(r['the words']) for r in S]
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words.replace(TITLE, '')):
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
        for bad in ('illegal', 'secret', 'launder', 'admitted', 'a front'):
            need(bad not in words.lower(), name+' says: '+bad)
    for words, where in (('Sharing staff is legal', page), ("don't name the job", page), ('for or against candidates', limits), ('lobbying', limits), ('no lobbying', alt), ('Foundations gave part', limits), ('legal', alt)):
        need(words in where, 'missing: '+words)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if not r['address'].startswith('https:'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in S:
            need(flat(r['the words']) in flat((args.papers/r['saved file']).read_text(encoding='utf-8-sig', errors='replace')), r['saved file']+': '+r['the words'][:60])
        for r in Y:
            need(again(args.papers/r['saved file']) == (int(r[TWO]), int(r[EVERY])), 'the return for '+r['year'])
        print(len(S), 'quotations found in their papers,', len(Y), 'returns added up again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need(link.startswith('../') or (ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
