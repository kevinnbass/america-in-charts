"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# An immigration campaign had pastors read a script on Christian radio\n'
PLAN, RETURN = 'nif_memo_20170119.pdf', 'nif_2013.xml'
MEMBER = 'named as a member of the coalition by The Christian Post'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').strip()


def pages(p):
    if p.suffix == '.pdf':
        return [clean(s) for s in subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout.split('\f')]
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    return [clean(html.unescape(re.sub(r'<[^>]+>', '', s)))]


def papers(folder, Q, G, V, N):
    T = {f: pages(folder/f) for f in {r['saved file'] for r in Q}}
    for r in Q:
        s, w = T[r['saved file']][0 if r['page'] == '-' else int(r['page'])-1], r['exact words']
        need(w in s and w+'zz' not in s, 'quotation: '+w[:60])
    x = (folder/RETURN).read_text(encoding='utf-8')
    found = sorted((re.search(r'<BusinessNameLine1>(.*?)<', g)[1], re.search(r'<CashGrantAmt>(\d+)<', g)[1], re.search(r'<PurposeOfGrantTxt>(.*?)<', g)[1]) for g in re.findall(r'(?s)<RecipientTable>.*?</RecipientTable>', x))
    need(found == sorted((r['to'], r['dollars'], r['purpose']) for r in G), 'the grants in the tax return')
    members = next(r['exact words'] for r in Q if r['what'] == 'who was in the coalition').upper()
    need(all((r['to'] in members) == (r[MEMBER] == 'yes') for r in G), 'who is a member')
    plan = ' '.join(T[PLAN]).lower()
    for r in N:
        if r['what was counted'] == 'the plan of 2017':
            need(plan.count(r['words']) == int(r['times']), 'counted again: '+r['words'])
    print(len(Q), 'quotations found in their documents; words and grants counted again.')


def check(args):
    Q, G, V, N = [draw_card.table(n) for n in ('quotations', 'grants_2013', 'polls_2013', 'whole_set')]
    said = {r['what']: r['exact words'] for r in Q}
    members = [r for r in G if r[MEMBER] == 'yes']
    n = {r['words']: int(r['times']) for r in N}
    need(n['grants listed'] == len(G) and n['of them to groups named as members of the coalition'] == len(members) == 4, 'the number of grants')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    for r in V:
        a, b = r['February 2013, opposed (percent)'], r['February 2014, opposed (percent)']
        need(f'from {a}% in wave 1 to {b}% in wave 3' in said[r['quotation']], 'the polls: '+r['who'])
        need(f"| {r['who']} | {a}% | {b}% |" in page, 'the polls on the page')
    need(all(f"| {r['what was counted']} | {r['words']} | {r['times']} |" in page for r in N), 'the counts on the page')
    need(all(f"| ${int(r['dollars']):,} |" in page for r in members) and f"| Together | ${sum(int(r['dollars']) for r in members):,} |" in page, 'the money on the page')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(q in said.values(), 'quoted on the page only: '+q[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, G, V, N)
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
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
