"""count.py [--check] [--papers FOLDER] : recounts tables/ and holds page, limits and the card in words against it; stops at the first number that changed.
With --papers it also checks the sum of every saved paper, reads the 72 program tables out of the report again and looks for every quotation (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import statistics
import subprocess
from pathlib import Path
from read_report import programs
ROOT = Path(__file__).resolve().parent.parent
PAGES = {'jec_1968_p1.pdf': (213, 222), 'nixon_v_fitzgerald.pdf': (1, 12), 'gao_chaplain2018.pdf': (1, 12), 'nasa_gao26.pdf': (109, 110)}


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def words(p):
    if p.suffix == '.pdf':
        a, b = PAGES[p.name]
        s = subprocess.run(['pdftotext', '-f', str(a), '-l', str(b), str(p), '-'], capture_output=True, text=True, check=True).stdout
        s = re.sub(r'(\w)-\n(\w)', r'\1\2', s)
    else:
        s = html.unescape(re.sub(r'<[^>]+>', '', p.read_text(encoding='utf-8', errors='replace')))
    return re.sub(r'\s+', ' ', s)


def side(x):
    return 'low' if x >= 1.1 else 'high' if x <= 0.9 else 'close'


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    P = rows('tables/programs.tsv')
    two = [r for r in P if r['change_million']]
    J = [r for r in two if float(r['change_million'])]
    need((len(P), len(two), len(J)) == (72, 45, 44), 'the number of programs')
    f, t = ([float(r[c]) for r in J] for c in ('first_price_million', 'later_price_million'))
    for r, x, y in zip(J, f, t):
        need(abs(y-x-float(r['change_million'])) < 0.051, 'change of '+r['program'])
    d = [y-x for x, y in zip(f, t)]
    up, down = sum(x for x in d if x > 0)/1000, -sum(x for x in d if x < 0)/1000
    s = [side(y/x) for x, y in zip(f, t)]
    kept = sum(x for x, r in zip(d, J) if x > 0 and r['units_bought'] in ('same', 'fewer'))/1000
    U = [side(float(r['unit_price_later_million'])/float(r['unit_price_first_million'])) for r in J if r['unit_price_first_million']]
    E = [100*y/x-100 for x, y, r in zip(f, t, J) if r['units_bought'] == 'same']
    e = [side(1+x/100) for x in E]
    A = rows('tables/nasa_2026.tsv')
    near = sum(abs(float(r['growth_percent'])) < 10 for r in A)
    got = dict(up=round(up, 1), down=round(down, 1), rose=sum(x > 0 for x in d), fell=sum(x < 0 for x in d), low=s.count('low'), high=s.count('high'), close=s.count('close'),
               kept=round(kept, 1), unit=(len(U), U.count('low'), U.count('high'), U.count('close')), same=(len(E), e.count('low'), e.count('high'), e.count('close'), round(statistics.median(E), 1)), nasa=(len(A), near))
    want = dict(up=196.1, down=10.6, rose=34, fell=10, low=28, high=5, close=11, kept=171.1, unit=(43, 24, 6, 13), same=(14, 5, 2, 7, 3.7), nasa=(18, 13))
    need(got == want, f'counted {got}')
    need(0.87 < kept/up < 0.90, 'nearly nine in ten')
    v = next(r for r in P if r['program'] == 'V-22')
    need(round(float(v['change_million'])/1000) == 17 and v['units_first'] == '913' and v['units_later'] == '458', 'V-22')
    for w in ('$196.1 billion', '$10.6 billion', '$171.1 billion', '28 of the 44', '24 of 43'):
        need(w in page, 'not on the page: '+w)
    for w in ('By 2008, 34 of 44 Pentagon price tags had gone up', '10 gray bars', '$196 billion in raises', '$11 billion in cuts', '$171 billion'):
        need(w in alt, 'not in the card in words: '+w)
    need(f"{got['same'][0]} programs" in limits and '13 of 18' in limits, 'the limits')
    for r in J:
        need(f"| {r['program']} | {float(r['first_price_million'])/1000:.1f} | {float(r['later_price_million'])/1000:.1f} |" in page, 'row on the page: '+r['program'])
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    Q, S = rows('tables/quotations.tsv'), {r['file']: r for r in rows('sources.tsv')}
    need({r['file'] for r in Q} <= set(S), 'a quotation without its source')
    if papers:
        T = {}
        for n, r in S.items():
            need(hashlib.sha256((papers/n).read_bytes()).hexdigest() == r['sha256'], 'changed: '+n)
            T[n] = words(papers/n)
        for r in Q:
            need(r['exact_words'] in T[r['file']], f"not in {r['file']}: {r['exact_words']}")
        for r, g in zip(P, programs(papers/'gao08467.htm'), strict=True):
            if r['change_million']:
                need((r['first_day'], r['first_price_million'], r['later_day'], r['later_price_million']) == g['total'][:4], 'the report says otherwise: '+r['program'])
                need((r['units_first'], r['units_later']) == (g['quantity'][1], g['quantity'][3]), 'units: '+r['program'])
                if float(r['change_million']):
                    need(abs(float(g['total'][4])-float(r['change_percent'])) < 1, 'the report\'s own percentage: '+r['program'])
            else:
                need(not (g['total'][1] and g['total'][3]), 'two prices after all: '+r['program'])
    print('count: PASS 44 programs, 34 up by $196.1 billion, 10 down by $10.6 billion; 13 of 18 at NASA'+(f', {len(Q)} quotations found in {len(S)} papers' if papers else ''))


if __name__ == '__main__':
    main()
