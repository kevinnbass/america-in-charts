"""count.py [--check] [--papers FOLDER] : counts tables/WHOLE.tsv, holds the page, the limits and the card in words against it and stops at the first number that changed. With --papers it also checks the sum of every saved paper, looks for every quotation in it (needs pdftotext) and takes the company counts since 2007 from the Census Bureau's files again."""
import argparse
import csv
import hashlib
import html
import io
import re
import subprocess
import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def words(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        s = html.unescape(re.sub(r'<[^>]+>', ' ', p.read_text(encoding='utf-8', errors='replace')))
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+', ' ', s)


def census(papers, code, year):
    if code == '325':
        z = zipfile.ZipFile(papers/f'cbp{year[2:]}us.zip')
        t = csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), 'latin-1'))
        return next(r['est'] for r in t if r['naics'] == '325///' and r['lfo'] == '-')
    with (papers/f'susb{year}.txt').open(encoding='latin-1', newline='') as f:
        return next(r['FIRM'] for r in csv.DictReader(f) if r['NAICS'].strip() == code and r['ENTRSIZE'] in ('01', '1') and r.get('STATE', '00') in ('00', '0'))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    W = rows('tables/WHOLE.tsv')
    law = [r for r in W if r['result'] == 'law']
    n = (len(W), len(law), len({r['law_or_bill'] for r in law}))
    need(n == (21, 14, 13), f'asks, asks that became law, laws: {n}')
    need('**21 times between 1903 and 2023' in page and '14 of the asks ended in a law, 13 laws in all' in page, 'the first lines of the page')
    need('at least 13 federal laws' in alt and '21 marks' in alt, 'the card in words')
    need(sum(r['how_much'] == 'one part' for r in W) == 4 and 'In four rows' in limits and 'in four rows' in page, 'asks for one part')
    k = sum(r['kind'] == 'association' for r in W)
    need(f'In {k} of the 21 rows an association' in limits, f'associations: {k}')
    C = [r for r in law if r['number_before']]
    for r in C:
        p = (int(r['number_after'])/int(r['number_before'])-1)*100
        need(f'{p:+.0f}' == r['change_percent'], 'change: '+r['label'])
        need(('held or grew' if p >= 0 else 'fell') == r['count_mark'], 'mark: '+r['label'])
        need(f"| {int(r['number_before']):,} ({r['year_before']}) | {int(r['number_after']):,} ({r['year_after']}) | {r['change_percent']}% |" in page, 'not on the page: '+r['label'])
    up = sum(r['count_mark'] == 'held or grew' for r in C)
    need((len(C), up, len(C)-up) == (11, 8, 3), f'counts: {len(C)}, held or grew {up}')
    need('For 11 of the 14' in page and 'In 8 the number' in page and 'In 8 of 11 rows' in limits, 'the counts in words')
    firms = [r for r in C if 'plants' not in r['unit']]
    need((len(firms), sum(r['count_mark'] == 'held or grew' for r in firms)) == (9, 6) and 'In the nine rows' in page, 'companies, not plants')
    for r in W:
        need(f"{r['year']} {r['label']}" in alt and r['exact_words'] in page and r['address'] in page, 'not shown: '+r['label'])
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    Q = W+rows('tables/quotations.tsv')
    S = {r['file']: r for r in rows('sources.tsv')}
    need({r['file'] for r in Q} <= set(S), 'a quotation without its source')
    if papers:
        for f, r in S.items():
            need(hashlib.sha256((papers/f).read_bytes()).hexdigest() == r['sha256'], 'changed: '+f)
        T = {f: words(papers/f) for f in {r['file'] for r in Q}}
        for r in Q:
            need(r['exact_words'] in T[r['file']], f"not in {r['file']}: {r['exact_words']}")
        need('a made-up sentence about the railroads' not in T['parsons1906.html'], 'the control')
        for r in C:
            m = re.search(r'NAICS (\d+)', r['count_paper'])
            if m:
                for e in ('before', 'after'):
                    v = census(papers, m[1], r['year_'+e])
                    need(v == r['number_'+e], f"{r['label']} {r['year_'+e]}: the file has {v}")
    print('count: PASS 21 asks, 14 became law, 13 laws; 8 of 11 held or grew'+(f'; {len(Q)} quotations found' if papers else ''))


if __name__ == '__main__':
    main()
