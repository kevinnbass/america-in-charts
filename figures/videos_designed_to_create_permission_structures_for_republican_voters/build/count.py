"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and sum again in the saved returns and pages."""
import argparse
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


def clean(s):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'").replace(' ,', ',')


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'gifts_to_the_group_2020', 'whole_set_counts')]
    q, c = {r['key']: r for r in Q}, {r['what']: r['number'] for r in C}
    need(len(q) == len(Q), 'a key twice')
    need(len(G) == int(c['gifts to the group in them']) and max(int(r['dollars']) for r in G) == int(c['largest of them']), 'the gifts to the group')
    need(q['designed']['dollars'] == c['cost of the project'] and f"{int(c['cost of the project'])/1e6:.1f}" == '24.7', 'the cost')
    for a, b in (('sixteen_thirty', 'SIXTEEN THIRTY FUND'), ('republicans', 'AMERICAN FUTURE REPUBLIC'), ('environmental', 'PACIFIC ENVIRONMENTAL COALITION')):
        need([(r['dollars'], r['purpose']) for r in G if r['giver'] == b] == [(q[a]['dollars'], q[a]['exact words'])], b)
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# $24.7 million to make Republican voters feel allowed to drop Trump\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    for r in Q:
        need(r['exact words'].lower().rstrip('.') in page.lower(), 'not on the page: '+r['key'])
        need(not r['dollars'] or draw_card.money(r['dollars']) in page, 'sum not on the page: '+r['key'])
    for r in G:
        need(draw_card.money(r['dollars']) in page and r['giver'].lower() in page.lower(), 'gift not on the page: '+r['giver'])
    for r in C:
        need(f"{int(r['number']):,}" in page, 'count not on the page: '+r['what'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    S = {r['file']: r for r in draw_card.table('../sources')}
    need({r['file'] for r in Q} <= set(S), 'a paper is missing in sources.tsv')
    if args.papers:
        T = {}
        for f, r in S.items():
            need(digest(args.papers/f) == r['sha256'], 'another paper: '+f)
            T[f] = (args.papers/f).read_text(encoding='utf-8-sig')
        for r in Q:
            if r['to']:
                rows = [clean(m) for m in re.findall(r'(?s)<RecipientTable>.*?</RecipientTable>', T[r['file']])]
                need(any(r['to'] in m and f" {r['dollars']} " in m and r['exact words'] in m for m in rows), 'gift not in its return: '+r['key'])
            else:
                need(r['exact words'] in clean(T[r['file']]), 'not in its paper: '+r['key'])
        ddt, afr = T[q['designed']['file']], T[q['republicans']['file']]
        need([re.search(f'<{k}>(.*?)<', re.search(r'(?s)<ProgSrvcAccomActy3Grp>.*?</ProgSrvcAccomActy3Grp>', ddt)[0])[1] for k in ('ExpenseAmt', 'GrantAmt')] == [c['cost of the project'], c['of it passed on as grants']], 'line 4c')
        need(f"<CYContributionsGrantsAmt>{c['all gifts the group took in, by its own return']}<" in ddt and '<SignatureDt>2021-12-06<' in ddt, 'gifts or day of the return')
        need(re.search(r'WILLIAM KRISTOL</PersonNm>\s*<TitleTxt>DIRECTOR/PRESIDENT<', ddt) and re.search(r'REID HOFFMAN</PersonNm>\s*<TitleTxt>PRESIDENT/', afr), 'the presidents')
        need(len(re.findall('<RecipientTable>', afr)) == int(c['gifts on the list of American Future Republic for 2020']), 'the list of gifts')
        print(len(Q), 'quotations found in', len(S), 'papers.')
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    listed = {k: a for a, k in (x.split('  ', 1) for x in (ROOT/'MANIFEST.sha256').read_text().splitlines())}
    need(all(digest(ROOT/k) == a for k, a in listed.items()), 'MANIFEST.sha256')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
