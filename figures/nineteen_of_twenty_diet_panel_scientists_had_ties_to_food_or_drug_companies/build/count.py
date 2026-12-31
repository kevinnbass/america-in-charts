"""count.py [--check] [--papers FOLDER] : holds the page, the limits and the card in words against tables/ and stops at the first number that changed. With --papers it also checks the sum of every saved paper, finds every quotation in it and counts the member tables of 1995 to 2010 again (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
WANT = {'1995': (3, 11), '2000': (7, 11), '2005': (11, 13), '2010': (9, 13), '2020': (19, 20)}


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def raw(p, layout=False):
    if p.suffix == '.pdf':
        return subprocess.run(['pdftotext']+(['-layout'] if layout else [])+[str(p), '-'], capture_output=True, text=True, check=True).stdout
    return html.unescape(re.sub(r'<[^>]+>', ' ', p.read_text(encoding='utf-8', errors='replace')))


def flat(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u200b', ''), ('\u00ad', '-')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def tables(s):
    """members without a tie up to the year of the panel, from the law journal's four tables"""
    cut = [m.start() for m in re.finditer(r'(?i)table [1-4]: potential conflicts', s)]
    need(len(cut) == 4, f'tables of the law journal: {len(cut)}')
    out = {}
    for y, a, b in zip(('1995', '2000', '2005', '2010'), cut, cut[1:]+[len(s)]):
        t = s[a:b]
        none = len(re.findall(rf'(?:{y} or earlier|during, and after {y}): *None', t)) if y != '2010' else len(re.findall(r'(?m)\S {2,}None\.\s*$', t))
        out[y] = none
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    P = rows('tables/PANELS.tsv')
    need({r['year']: (int(r['with_a_tie']), int(r['members'])) for r in P} == WANT, 'the five panels')
    for r in P:
        need(f"{r['year']}, {r['with_a_tie']} of {r['members']}" in alt, 'card in words: '+r['year'])
        need(f"| {r['year']} | {r['with_a_tie']} of {r['members']} |" in page, 'page: '+r['year'])
    S = rows('tables/SCENES.tsv')
    F = {r['file']: r for r in rows('sources.tsv')}
    need({r['file'] for r in S} <= set(F), 'a quotation without its source')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if papers:
        for f, r in F.items():
            need(hashlib.sha256((papers/f).read_bytes()).hexdigest() == r['sha256'], 'changed: '+f)
        T = {f: flat(raw(papers/f)) for f in {r['file'] for r in S}}
        for r in S:
            need(r['exact_words'] in T[r['file']], f"not in {r['file']}: {r['exact_words']}")
        need('a made-up sentence about the pyramid' not in T['nestle1993.pdf'], 'the control')
        for y, none in tables(raw(papers/'herman2010.pdf', True)).items():
            need(WANT[y][1]-none == WANT[y][0], f'{y}: {none} members without a tie in the table')
    print('count: PASS 3 of 11, 7 of 11, 11 of 13, 9 of 13, 19 of 20'+(f'; {len(S)} quotations found, four member tables counted again' if papers else ''))


if __name__ == '__main__':
    main()
