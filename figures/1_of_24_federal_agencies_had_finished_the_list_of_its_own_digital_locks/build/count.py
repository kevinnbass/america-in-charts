"""count.py [--check] [--papers FOLDER] : holds the page, the limits and the card in words against tables/ and stops at the first number that changed. With --papers it also checks the sum of every saved paper and looks for every quotation in it (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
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
        s = html.unescape(re.sub(r'<[^>]+>', '', p.read_text(encoding='utf-8', errors='replace')))
    return re.sub(r'\s+', ' ', s)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    M = {r['step']: {k: int(v) for k, v in r.items() if v.isdigit()} for r in rows('tables/marks.tsv')}
    for k, m in M.items():
        need(m['finished']+m['partly']+m['minimally']+m['not_at_all'] == m['agencies'] == 24, 'the marks do not add up to 24: '+k)
        need('| '+' | '.join(str(m[c]) for c in ('finished', 'partly', 'minimally', 'not_at_all', 'agencies'))+' |' in page, 'not on the page: '+k)
    need([M[k]['finished'] for k in ('list', 'bill', 'tests')] == [1, 0, 0], 'finished')
    need(M['list']['partly']+M['list']['minimally'] == 22, 'part of the list')
    for r in rows('tables/marks.tsv'):
        need(f"{r['finished']} of 24 {r['on_the_card']}" in alt, 'not in the card in words: '+r['step'])
    need('22 agencies had part of the list, 21 part of the bill, and 1 had begun' in alt and '22 of the 24 agencies had part of the list, 21 had part of the bill' in limits, 'the small print')
    for r in rows('tables/timeline.tsv'):
        need(r['when'] in alt and r['on_the_card'] in alt, 'date not in the card in words: '+r['when'])
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    Q = rows('tables/quotations.tsv')+rows('tables/timeline.tsv')
    S = {r['file']: r for r in rows('sources.tsv')}
    need({r['file'] for r in Q} <= set(S), 'a quotation without its source')
    if papers:
        T = {}
        for f, r in S.items():
            need(hashlib.sha256((papers/f).read_bytes()).hexdigest() == r['sha256'], 'changed: '+f)
            T[f] = words(papers/f)
        for r in Q:
            need(r['exact_words'] in T[r['file']], f"not in {r['file']}: {r['exact_words']}")
    print(f'count: PASS 1, 0 and 0 of 24'+(f', {len(Q)} quotations found in {len(S)} papers' if papers else ''))


if __name__ == '__main__':
    main()
