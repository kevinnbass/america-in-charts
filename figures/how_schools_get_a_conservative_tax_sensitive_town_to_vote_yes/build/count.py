"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its source and counts the words again."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'))
        s = html.unescape(re.sub('<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'")


def papers(folder, Q, S, W, T):
    texts = {n: text(folder/n) for n in {r['saved file'] for r in Q}}
    for r in Q:
        s = texts[r['saved file']]
        need(r['exact words'] in s and r['exact words']+'zz' not in s, 'not in its source: '+r['exact words'][:60])
    c = texts['cliffordmoss_2026_case_studies.html']
    c = c[c.index('Read how CliffordMoss helped Fallbrook'):c.index('Do you like this page')]
    for r in W:
        need(len(re.findall(r'\b'+r['word'], c.lower())) == int(r['times on the page']), 'counted again: '+r['word'])
    f = texts['california_city_finance_2026.pdf']
    for r in S:
        need(r["the firm's words on the town or the mood"] in c and r["yes votes, the firm's figure"] in c, 'the firm on '+r['district'])
        name = r['district'].replace(' School District', ' SD')
        m = re.search(re.escape(name)+r'.*?([\d.]+%) PASS', f)
        need(m and m[1] == r['yes votes, California City Finance'], 'result: '+r['district'])
    for r in T:
        need(r['words of the source'] in texts['kpbs_san_diego_bonds.html'], 'the years')
    print(len(Q), 'quotations found,', len(W), 'words and', len(S), 'results counted again.')


def check(args):
    Q, S, W, T = [draw_card.table(n) for n in ('quotations', 'six_districts', 'words_counted', 'fallbrook_in_time')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# How schools get a "conservative, tax-sensitive" town to vote yes\n') and len(alt) < 1000, 'headline or ALT')
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q in r['exact words'] for r in Q), 'quoted on the page only: '+q[:60])
    n = {r['word']: int(r['times on the page']) for r in W}
    need((n['conservative'], n['liberal'], n['progressive']) == (2, 0, 0) and n['community'] > 0, 'the words')
    need(len(S) == 6 and [r['called conservative'] for r in S].count('yes') == 2 and all(r['called liberal or progressive'] == 'no' for r in S), 'the six districts')
    for r in W:
        need(f"| {r['word']} | {r['times on the page']} |" in page, 'count on the page: '+r['word'])
    for r in S:
        need(all(v in page for v in (r["yes votes, the firm's figure"], r['yes votes, California City Finance'])), 'result on the page: '+r['district'])
    money = [int(re.search(r'\$ ([\d,]+)', r['exact words'])[1].replace(',', '')) for r in Q if r['who says it'] == 'California City Finance']
    need(sum(money) == 301000000 and '$301 million' in page, 'the $301 million')
    need([(r['from'], r['to']) for r in T] == [('2002', '2030'), ('2030', '2063')] and all(r['to'] in r['words of the source'] for r in T), 'the years of Fallbrook')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, S, W, T)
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
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
