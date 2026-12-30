"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and reads the gifts again."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).strip()


def side(s):
    if re.search(r'(?i)\b(right[- ]wing|far[- ]right|hard[- ]right)\b', s):
        return 'right'
    return 'left' if re.search(r'(?i)\b(left[- ]?wing|far[- ]left|hard[- ]left|radical left|leftist|antifa|marxis[mt])', s) else 'none'


def check(args):
    G, E, C, Q, L, S = [draw_card.table(n) for n in ('third_way_gifts_2024', 'all_417_gifts_with_the_word', 'what_was_counted', 'quotations', 'gifts_that_name_the_left_in_other_words', 'third_way_gifts_since_2017')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    n = {r['what']: int(r['number']) for r in C}
    need(all('extremis' in r['purpose as printed'].lower() and side(r['purpose as printed']) == r['side named'] for r in E), 'a side in the 417 gifts')
    k = [r['side named'] for r in E]
    need((len(E), k.count('right'), k.count('left')) == (n['gifts with the word'], n['of these, name the right'], n['of these, name the left']) == (417, 6, 0), 'the 417 gifts')
    need(len(L) == 22 and not any('extremis' in r['purpose as printed (first 300 characters)'].lower() for r in L), 'the left in other words')
    need(all(side(r['purpose as printed']) != 'left' for r in S) and sum('extremis' in r['purpose as printed'].lower() for r in S) == 1, "Third Way's gifts")
    need(sum(int(r['dollars']) for r in G if r['kind'] == 'moderate power') == 880000, 'moderate power')
    need(page.startswith('# Extremism "on both sides", they say. The $475,000 names one side.\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    for r in G:
        need(f"| {r['group']} | {int(r['dollars']):,} | {r['purpose as printed']} |" in page, 'gift on the page: '+r['group'])
    for r in C:
        need(f"| {r['what']} | {int(r['number']):,} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = clean((args.papers/r['file']).read_text(encoding='utf-8'))
            need(r['words'] in s and r['words']+'zz' not in s, 'quotation: '+r['words'][:60])
        got = []
        for e in ET.parse(args.papers/'202533159349301588.xml').getroot().iter():
            if e.tag.endswith('}RecipientTable'):
                v = {q.tag.split('}')[1]: (q.text or '').strip() for q in e.iter()}
                got.append((v['BusinessNameLine1Txt'], v['CashGrantAmt'], v['PurposeOfGrantTxt']))
        need(sorted(got) == sorted((r['group'], r['dollars'], r['purpose as printed']) for r in G), 'the ten gifts, read again')
        o = (args.papers/'202503219349306370.xml').read_text(encoding='utf-8')
        need('extrem' not in o.lower() and '<CYTotalRevenueAmt>2385000<' in o and round(475000/2385000*100, 1) == 19.9, "the receiver's return")
        need('extrem' in (args.papers/'202533159349301588.xml').read_text(encoding='utf-8').lower(), 'control for the word')
        print(len(Q), 'quotations found, the ten gifts read again.')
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
        sys.exit('count: FAIL — '+str(exc))
