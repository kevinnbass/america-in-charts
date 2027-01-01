"""count.py [--check] [--papers FOLDER] : holds every share, margin and count of the page, the limits and the card in words against the tables, draws the card again, and stops at the first thing that differs. With --papers it also reads the saved papers: the shares, the counts and every quotation."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from decimal import Decimal
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def text(p):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'), flags=re.S | re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    V, C, Q, F = (rows(n) for n in ('tables/votes.tsv', 'tables/counts.tsv', 'tables/quotations.tsv', 'sources.tsv'))
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    v = {(r['year'], r['answer']): Decimal(r['percent']) for r in V}
    need([(r['year'], r['measure'], r['answer']) for r in V] == [(y, m, x) for y, m in (('2012', 'Proposition 34'), ('2016', 'Proposition 62')) for x in ('no', 'yes')], 'the four rows')
    need(v['2012', 'yes'] == 100-v['2012', 'no'], '48 is what 52 leaves')
    gap = {y: v[y, 'no']-v[y, 'yes'] for y in ('2012', '2016')}
    need(all(g > 0 for g in gap.values()), 'no won both times')
    for y, day, m in (('2012', 'November 6, 2012', 'Proposition 34'), ('2016', 'November 8, 2016', 'Proposition 62')):
        need(f"| {day}, {m} | {v[y, 'no']}% | {v[y, 'yes']}% | {gap[y]} points |" in page, 'the row of '+y)
        need(f"{y}, {m}: No, keep the death penalty, {v[y, 'no']}%." in alt and f"{y}, {m}: Yes, end it, {v[y, 'yes']}%." in alt, 'the card in words, '+y)
        need(f"{y}, {m}: no, keep the death penalty, {v[y, 'no']} percent; yes, end it, {v[y, 'yes']} percent" in page, 'the picture text, '+y)
    need(f"**2012: {v['2012', 'no']} percent no. 2016: {v['2016', 'no']} percent no.**" in page, 'the line under the title')
    need(f"by {gap['2012']} points and by {gap['2016']}." in page and f"by {gap['2012']} points in 2012 and by {gap['2016']} in 2016." in limits, 'the margins')
    total = v['2016', 'no']+v['2016', 'yes']
    need(f'add up to {total}.' in limits and f'add up to {total}.' in alt, 'the sum of 2016')
    n = {r['year']: (int(r['no_votes']), int(r['yes_votes'])) for r in C}
    pct = {y: tuple(100*x/(no+yes) for x in (no, yes)) for y, (no, yes) in n.items()}
    need([round(x) for x in pct['2012']] == [v['2012', 'no'], v['2012', 'yes']] and f"{n['2012'][0]:,} no, {n['2012'][1]:,} yes" in page, 'the count of 2012')
    need(f"{n['2016'][0]:,} no and {n['2016'][1]:,} yes, give {pct['2016'][0]:.2f} and {pct['2016'][1]:.2f} percent" in limits, 'the count of 2016')
    need(all(abs(Decimal(x)-v['2016', k]) < Decimal('0.1') for x, k in zip(pct['2016'], ('no', 'yes'))), 'the two sources of 2016 agree')
    said = ' '.join(r['words'] for r in Q)
    for name, t in (('README.md', page), ('LIMITS.md', limits)):
        for x in re.findall(r'\u201c((?:[^\u201c\u201d]|\u201c[^\u201c\u201d]*\u201d)+)\u201d', t):
            need(x in said or x.lower() in ('no', 'yes'), f'{name}: quotation {x[:60]}')
        for link in re.findall(r'\]\((?!http)([^)#]+)\)', t):
            need((ROOT/link).is_file(), f'{name}: link {link}')
        for link in re.findall(r'\]\((http[^)]+)\)', t):
            need(link in {r['address'] for r in F}, f'{name}: address {link}')
    need(all(f"({r['address']})" in page for r in F), 'a source is missing on the page')
    if a.papers:
        P = a.papers
        for r in F:
            need(hashlib.sha256((P/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
        t = text(P/'cdcr_history.html')
        need(re.findall(r'On November 6, 2012, (\d+) percent of California voters voted against it', t) == [str(v['2012', 'no'])], 'the share of 2012')
        need(re.findall(r'Proposition 62 was defeated with ([\d.]+) percent voting .no. and ([\d.]+) percent voting .yes', t) == [(str(v['2016', 'no']), str(v['2016', 'yes']))], 'the shares of 2016')
        need(re.findall(r'certified results Yes No Total Votes: ([\d,]+) Total Votes: ([\d,]+) Percent of Vote: 48\.0% Percent of Vote: 52\.0%', text(P/'igs34.html')) == [(f"{n['2012'][1]:,}", f"{n['2012'][0]:,}")], 'the count of 2012')
        need(re.findall(r'Results Choice Votes % Yes ([\d,]+) 46\.85% No ([\d,]+) 53\.15%', text(P/'wiki_prop62.html')) == [(f"{n['2016'][1]:,}", f"{n['2016'][0]:,}")], 'the count of 2016')
        for r in Q:
            need(r['words'] in text(P/r['file']), 'quotation: '+r['words'][:60])
    try:
        from PIL import Image, ImageChops
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-IB', str(ROOT/'build/draw.py'), tmp+'/card.png'], check=True)
            p, q = (Image.open(x).convert('RGB') for x in (tmp+'/card.png', ROOT/'CARD.png'))
            need(p.size == q.size and ImageChops.difference(p, q).getbbox() is None, 'the card differs')
        card = 'card drawn again, pixel for pixel'
    except ImportError:
        card = 'card not drawn, Pillow is missing'
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print(f"shares {len(V)}, quotations {len(Q)}, {card}, papers {len(F) if a.papers else 'only with --papers'}")
    print('count: PASS')


if __name__ == '__main__':
    main()
