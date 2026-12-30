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


def usd(s):
    return int(s.strip('$').replace(',', ''))


def flat(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))


def gifts(p):
    """every gift paid in one return: receiver, purpose, dollars"""
    s, out = p.read_text(encoding='utf-8-sig'), []
    for m in re.finditer(r'<GrantOrContributionPdDurYrGrp>(.*?)</GrantOrContributionPdDurYrGrp>', s, re.S):
        v = [re.search(f'<{k}>([^<]*)<', m[1]) for k in ('BusinessNameLine1Txt', 'GrantOrContributionPurposeTxt', 'Amt')]
        out.append([html.unescape(x[1]) if x else '' for x in v])
    return out


def check(args):
    Q, C, F, K = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'ford_gifts_to_faith_in_public_life', 'every_gift_with_the_word_cadre')]
    cad = [r for r in Q if r['what'] == 'the cadre']
    N = {r['what']: r['count'] for r in C}
    need([r['year'] for r in cad] == ['2022', '2023', '2024', '2025'] and [usd(r['paid']) for r in cad] == [200000]*4, 'the four payments')
    need(len({r['exact words'] for r in cad}) == 1, 'the same words four times')
    need(N['paid for the cadre, 2022 to 2025'] == '$800,000', 'the sum')
    need(len(K) == 138 == int(N['lines with the word cadre']), '138 lines')
    rel = [r for r in K if re.search('religious leaders|faith leaders|clergy|pastors|priests', r['purpose'], re.I)]
    need(rel == [r for r in K if r['on religious leaders'] == 'yes'] and len(rel) == 6 and {r['giver'].upper() for r in rel} == {'THE FORD FOUNDATION'}, 'nobody else')
    need(sum(int(r['dollars']) for r in rel if r['paid or approved'] == 'paid') == 800000, 'the sum, a second way')
    need(sum(usd(r['paid']) for r in F) == usd(N['paid by the Ford Foundation to Faith in Public Life, 2019 to 2025']), 'gifts to the group')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The Ford Foundation paid $800,000 for a "cadre of religious leaders"\n') and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(any(r['exact words'] in x and r['address'] in x and (r['paid'] or '–') in x and r['year'] in x for x in page.splitlines()), 'row on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['count']} | {r['rule']} |" in page for r in C), 'the counts on the page')
    need(all(f"| {r['year']} | {r['paid']} | {r['purpose']} |" in page for r in F), 'the gifts on the page')
    src = draw_card.csv.DictReader((ROOT/'sources.tsv').open(encoding='utf-8', newline=''), delimiter='\t')
    files = {}
    for r in src:
        files.setdefault(r['address'], r['file'])
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            p = args.papers/files[r['address']]
            if r['paid']:
                hit = [i for i, v in enumerate(gifts(p), 1) if r['exact words'] in v[1] and int(v[2]) == usd(r['paid'])]
                need(len(hit) == 1 and f'line {hit[0]:,} of {len(gifts(p)):,}' in r['document and place'], 'quotation: '+r['exact words'][:60])
            else:
                s = flat(p.read_text(encoding='utf-8-sig', errors='replace'))
                need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        for y in {r['year'] for r in F}:
            p = args.papers/files[next(r['address'] for r in F if r['year'] == y)]
            need([(v[1], int(v[2])) for v in gifts(p) if v[0].upper().startswith('FAITH IN PUBLIC LIFE')] == [(r['purpose'], usd(r['paid'])) for r in F if r['year'] == y], 'gifts to the group '+y)
        with (args.papers/'cadre_lines_counted_again_20261230.tsv').open(encoding='utf-8') as f:
            raw = [r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if re.search(r'\bcadres?\b', r['purpose'], re.I)]
        need([(r['purpose'], r['dollars'], r['filer']) for r in raw] == [(r['purpose'], r['dollars'], r['giver']) for r in K], 'the lines with cadre')
        lead = [r for r in raw if re.search(r'\bcadres?\b of .*?lead', r['purpose'], re.I)]
        need(str(len(lead)) == N['lines with cadre of ... lead'], 'cadre of ... lead')
        w = dict(x.split('\t') for x in (args.papers/'whole_set_counts_20261230.txt').read_text().splitlines() if '\t' in x)
        need(f"{int(w['gift lines']):,}" == N['gift lines in the electronic tax returns'] and f"{int(w['givers']):,}" == N['givers'], 'the whole set')
        print(len(Q), 'quotations found,', len(F), 'gifts and', len(K), 'lines counted again.')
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
