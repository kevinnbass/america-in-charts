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
FOUNDATION, NETWORK = ('943126848', '831740146'), '813459199'
RIGHT, LEFT = re.compile(r'\b(conservatives?|christian|evangelical)\b', re.I), re.compile('progress', re.I)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))


def field(s, k):
    m = re.search(f'<{k}>([^<]*)<', s)
    return html.unescape(m[1]) if m else ''


def gifts(s):
    """every gift in one return: name, dollars, purpose"""
    for m in re.finditer('<RecipientTable>(.*?)</RecipientTable>', s, re.S):
        name = ' '.join(filter(None, (field(m[1], 'BusinessNameLine1Txt'), field(m[1], 'BusinessNameLine2Txt'))))
        yield name, int(field(m[1], 'CashGrantAmt') or 0), flat(field(m[1], 'PurposeOfGrantTxt'))


def check(args):
    num = draw_card.num
    Q, C, G, R, P, N, F = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'sum_for_each_group', 'gifts_to_conservative_names',
                                                      'gifts_to_progressive_names', 'contributions_of_the_network', 'returns_of_the_foundation')]
    K = {r['what']: num(r['count']) for r in C}
    say = lambda rows, k='paid': sum(num(r[k]) for r in rows)
    need(len(R) == K['gifts to groups with conservative names'] == 39 and say(R) == say(G) == K['dollars to groups with conservative names'] == 23499252, 'the $23.5 million')
    for g in G:
        need(num(g['paid']) == say([r for r in R if r['group'] == g['group']]), 'the sum for '+g['group'])
    need(len(P) == K['gifts to groups with progressive names'] == 36 and say(P) == K['dollars to groups with progressive names'], 'the progressive names')
    need(len(F) == 11 and sum(int(r['gifts listed']) for r in F) == K['gifts in the 11 returns'] and say(F, 'paid in all listed gifts') == K['dollars in these gifts'], 'the 11 returns')
    cen = [r for r in R if r['group'] == 'Conservative Energy Network']
    need(len(N) == 9 and say(N, 'contributions it reported') == K['contributions the Conservative Energy Network reported'], 'the network')
    need(say(cen) == K['from the Energy Foundation to the network'] == say(N, 'from the Energy Foundation, by the foundation') and round(say(cen)/say(N, 'contributions it reported')*100) == 32, 'the 32 cents')
    need(say(R)-num(next(g['paid'] for g in G if g['group'].startswith('Evangelical'))) == K['the same without the Evangelical Environmental Network'], 'without the evangelical group')
    why = [r['purpose, exact words'].lower() for r in R]
    need(not sum('conservative' in w for w in why) and sum('to support education and outreach to build a clean energy future' in w for w in why) == K['the usual purpose'], 'the purposes')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# A climate foundation paid groups with conservative names $23.5 million\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    for r in Q:
        need(any(f"| {r['year']} | {r['paid'] or '–'} | \"{r['exact words']}\" |" in x and r['address'] in x for x in lines), 'row on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    need(all(any(x.startswith(f"| {g['group']} | {g['paid']} | {g['gifts']} |") for x in lines) for g in G), 'the groups on the page')
    need(all(f"| [{r['year']}]({r['address']}) | {r['contributions it reported']} | {r['from the Energy Foundation, by the foundation']} |" in lines for r in N), 'the years on the page')
    need(all(f'${v:,}' in page.split('## What speaks')[1] for v in (say(P), K['the same without the Evangelical Environmental Network'], K['dollars in these gifts'])) and f'${say(R):,}' in page.split('## Who got')[0], 'the sums in the words')
    files = {}
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            files.setdefault(r['address'], r['file'])
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = (args.papers/files[r['address']]).read_text(encoding='utf-8-sig', errors='replace')
            w = r['exact words']
            need(w in flat(s) and w+'zz' not in flat(s), 'quotation: '+w[:60])
            if r['paid']:
                need(any(w in why and v == num(r['paid']) and n.lower() == r['who got the money'].lower() for n, v, why in gifts(s)), 'paid: '+r['what'])
        right, left, total, n, word, books = [], [], 0, 0, 0, {}
        for x in {v for v in files.values() if v.endswith('.xml')}:
            s = (args.papers/x).read_text(encoding='utf-8-sig')
            who, year = re.search(r'<Filer>\s*<EIN>(\d+)<', s)[1], field(s, 'TaxYr')
            if who == NETWORK:
                books[year] = int(field(s, 'CYContributionsGrantsAmt'))
            if who in FOUNDATION:
                for name, v, w in gifts(s):
                    n, total, word = n+1, total+v, word+('conservative' in w.lower())
                    right += [(year, name, v, w)]*bool(RIGHT.search(name))
                    left += [(year, name, v)]*bool(LEFT.search(name))
        need(sorted(right) == sorted((r['year'], r['name in the return'], num(r['paid']), r['purpose, exact words']) for r in R), 'the 39 gifts, counted again')
        need(sorted(left) == sorted((r['year'], r['name in the return'], num(r['paid'])) for r in P), 'the 36 gifts, counted again')
        need((n, total, word) == (K['gifts in the 11 returns'], K['dollars in these gifts'], 0), 'all gifts, counted again')
        need(books == {r['year']: num(r['contributions it reported']) for r in N}, 'the books of the network')
        s = (args.papers/files[next(r['address'] for r in F if r['year'] == '2016')]).read_text(encoding='utf-8-sig')
        s = s[s.index('<IRS990ScheduleR '):]
        need('GREEN TECH ACTION FUND' in s and '<PaidEmployeesSharingInd>1<' in s and '<InvolvedAmt>2366000<' in s and 'THE ENERGY FOUNDATION' in s, 'the sister fund')
        print(len(Q), 'quotations found,', f'{n:,}', 'gifts counted again.')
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
