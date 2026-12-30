"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document and counts again."""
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
GIFT, ALL, REST, PART = 'dollars from Fair Fight Action', 'all gifts that the nonprofit received', 'dollars from everybody else', 'percent from Fair Fight Action'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(p):
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', s)))
    s = re.sub(r'\s+', ' ', s).translate({0x2019: "'", 0x201c: '"', 0x201d: '"', 0x200b: None})
    return re.sub(r'\s+([,.])', r'\1', s)


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'gifts_by_year', 'counted')]
    n = {r['what']: float(r['number']) for r in C}
    s, a = sum(int(r[GIFT]) for r in G), sum(int(r[ALL]) for r in G)
    need(s == n[GIFT+', 2020 to 2023'] and a == n[ALL+', 2020 to 2023'] and round(100*s/a, 1) == n[PART+', 2020 to 2023'], 'the sums')
    need(round(s/1e6, 1) == 13.5 and [r['year'] for r in G] == ['2020', '2021', '2022', '2023'], 'the title and the years')
    for r in G:
        need(int(r[ALL])-int(r[GIFT]) == int(r[REST]) and round(100*int(r[GIFT])/int(r[ALL]), 1) == float(r[PART]), 'the row '+r['year'])
        need(n.get(PART+' in '+r['year'], float(r[PART])) == float(r[PART]), 'the share '+r['year'])
    need(n['dollars after December 2021'] == sum(int(r[GIFT]) for r in G if r['year'] > '2021'), 'the later gifts')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Stacey Abrams's group gave $13.5 million to a nonprofit courting evangelicals\n") and len(alt) < 1100, 'headline or ALT')
    need(all(f'${s:,}' in x for x in (page, limits, alt)) and f"${int(n['dollars after December 2021']):,}" in limits, 'the sums in words')
    need(all(f"| {r['year']} | ${int(r[GIFT]):,} | ${int(r[ALL]):,} | {r[PART]}% | {r['purpose in the return']} |" in page for r in G), 'the years on the page')
    need(all(f"${int(r[GIFT]):,} of ${int(r[ALL]):,} in {r['year']}" in alt for r in G), 'the years in ALT')
    text = ' '.join(q['exact words'] for q in Q)
    body = page.split('\n', 1)[1].replace('"Bible"', 'BIBLE')
    text2 = text.replace('"Bible"', 'BIBLE')
    for w in re.findall(r'^> (.+)$', body, re.M)+re.findall(r'"([^"\n]{8,})"', re.sub(r'(?m)^>.*$', '', body)):
        need(w in text2, 'quotation on the page without a row: '+w)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = {r['document']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
    need({q['who says it']+', '+q['document'] for q in Q} == set(S), 'the documents')
    if args.papers:
        T = {}
        for k, r in S.items():
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
            T[r['file']] = clean(args.papers/r['file'])
        for q in Q:
            t = T[S[q['who says it']+', '+q['document']]['file']]
            need(q['exact words'] in t and q['exact words']+'zz' not in t, 'quotation: '+q['exact words'][:60])
        for r in G:
            y = r['year']
            b = [x for x in re.findall('<RecipientTable>.*?</RecipientTable>', T[f'fair_fight_action_990_{y}.xml']) if '<RecipientEIN>271017781<' in x]
            need(len(b) == 1 and f'<CashGrantAmt>{r[GIFT]}<' in b[0] and f"<PurposeOfGrantTxt>{r['purpose in the return']}<" in b[0], 'the gift of '+y)
            f, tag = ('2021', 'PY') if y == '2020' else (y, 'CY')
            need(f'<{tag}ContributionsGrantsAmt>{r[ALL]}<' in T[f'public_democracy_america_990_{f}.xml'], 'all gifts of '+y)
        for y in ('2021', '2022', '2023'):
            t = T[f'public_democracy_america_990_{y}.xml'].lower()
            need('evangelical' not in t and 'public democracy america' in t, 'the campaign in the return of '+y)
        print(len(Q), 'quotations found,', len(G), 'years counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, k = line.split('  ', 1)
        need(digest(ROOT/k) == h, k)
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
