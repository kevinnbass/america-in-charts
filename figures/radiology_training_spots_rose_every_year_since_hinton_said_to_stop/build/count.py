"""count.py [--check] [--papers FOLDER] : adds up the tables again, holds every number of the page, the limits and the card in words against them, draws the card again, and stops at the first thing that differs. With --papers it also reads the saved papers (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
KIND = {'Radiology-Diagnostic': 'diagnostic radiology', 'Interventional Radiology (Integrated)': 'interventional radiology', 'Radiology-Nuclear Med': 'radiology-nuclear medicine', 'GRAND TOTAL': 'all'}


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def text(p, page=None):
    if p.suffix == '.pdf':
        at = ['-f', str(page), '-l', str(page)] if page else []
        return subprocess.run(['pdftotext', '-layout', *at, str(p), '-'], check=True, capture_output=True, text=True).stdout
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'), flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def report(p, page, per):
    """{kind: [the numbers of its line]} of one page of a match report; per: 2 = Table 3 (number, percent), 3 = Table 7A (offered, U.S. seniors, all filled)"""
    out = {}
    for x in text(p, page).split('\n'):
        for k, n in KIND.items():
            if re.match(r'\W*'+re.escape(k), x):
                v = [float(q.replace(',', '')) for q in re.findall(r'\d[\d,]*(?:\.\d+)?', x.split(k, 1)[1])]
                need(len(v) == 5*per, f'{p.name} page {page}: {x.strip()[:60]}')
                out.setdefault(n, []).append(v)
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    S, T, O, Y, Q, F = (rows(n) for n in ('tables/spots.tsv', 'tables/spots_by_track.tsv', 'tables/with_the_osteopathic_match.tsv', 'tables/starting_pay.tsv', 'tables/quotations.tsv', 'sources.tsv'))
    need([r['year'] for r in S] == [str(y) for y in range(2016, 2027)], 'the years')
    n = {r['year']: {k: int(v) for k, v in r.items()} for r in S}
    for y, r in n.items():
        t = lambda kind, c: sum(int(q[c]) for q in T if q['year'] == y and q['specialty'] == kind)
        d, i = 'diagnostic radiology', 'interventional radiology'
        need((r['diagnostic'], r['interventional'], r['nuclear_not_counted']) == (t(d, 'offered'), t(i, 'offered'), t('radiology-nuclear medicine', 'offered')), 'kinds of '+y)
        need(r['spots'] == r['diagnostic']+r['interventional'] and r['filled'] == t(d, 'filled')+t(i, 'filled'), 'sum of '+y)
    up = lambda v: all(p < q for p, q in zip(v, v[1:]))
    R = list(n.values())
    tog = [int(r['together']) for r in O]
    need(all(int(o['together']) == int(o['osteopathic_match_diagnostic'] or 0)+n[o['year']]['spots'] == int(o['this_match'])+int(o['osteopathic_match_diagnostic'] or 0) for o in O), 'both matches')
    need(up([r['spots'] for r in R]) and up([r['filled'] for r in R]) and up([r['spots']+r['nuclear_not_counted'] for r in R]) and up(tog+[r['spots'] for r in R[5:]]), 'up every year')
    need(not up([r['diagnostic'] for r in R]) and [y for y in n if n[y]['diagnostic'] > n['2016']['diagnostic']][0] == '2023', 'diagnostic alone')
    need((min(r['nuclear_not_counted'] for r in R), max(r['nuclear_not_counted'] for r in R)) == (2, 4), 'nuclear medicine')
    A, Z = R[0], R[-1]
    pct = lambda p, q: round(100*(q/p-1))
    need((pct(A['spots'], Z['spots']), pct(tog[0], Z['spots']), pct(A['all_specialties'], Z['all_specialties'])) == (28, 25, 44), 'percent')
    need([round(100*r['spots']/r['all_specialties'], 1) for r in (A, Z)] == [3.8, 3.4], 'share')
    pay = {r['report_year']: int(r['average_starting_pay_dollars'])*321.9/float(r['consumer_prices_1982_84_is_100']) for r in Y}
    need([round(v, -3) for v in pay.values()] == [645000, 585000, 571000], 'pay after prices')
    known = {int(v) for r in S+T+O for v in r.values() if v.isdigit()} | {475000, 436000, 571000, 645000, 585000}
    for f in ('README.md', 'LIMITS.md', 'ALT.txt'):
        t = (ROOT/f).read_text(encoding='utf-8')
        for x in re.findall(r'(?<![\d,.])\d{1,3}(?:,\d{3})+(?![\d,])', re.sub(r'\(http[^)]*\)', '', t)):
            need(int(x.replace(',', '')) in known, f'{f}: {x} stands in no table')
        for link in re.findall(r'\]\((?!http)([^)#]+)\)', t):
            need((ROOT/link).is_file(), f'{f}: link {link}')
        for link in re.findall(r'\]\((http[^)]+)\)', t):
            need(link in {r['address'] for r in F}, f'{f}: address {link}')
    t = (ROOT/'README.md').read_text(encoding='utf-8')
    for r in R:
        need(f"| {r['year']} | **{r['spots']:,}** | {r['diagnostic']:,} | {r['interventional']:,} | {r['filled']:,} |" in t, f"the page's row of {r['year']}")
        need(re.search(rf"{r['year']}[^;0-9]* {r['spots']:,}[;.]|{r['year']},[^;]* {r['spots']:,}[;.]", (ROOT/'ALT.txt').read_text(encoding='utf-8')), f"the card in words, {r['year']}")
    if a.papers:
        P = a.papers
        for r in F:
            need(hashlib.sha256((P/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
        seen = 0
        for rep in ('2020', '2021', '2026'):
            for col, per in (('pdf_page_offered', 2), ('pdf_page_filled', 3)):
                for page in sorted({r[col] for r in T if r['report'] == rep}):
                    got = report(P/f'nrmp_{rep}.pdf', page, per)
                    for r in (r for r in T if r['report'] == rep and r[col] == page):
                        i = int(rep)-int(r['year'])
                        want = [int(r['offered'])] + ([int(r['filled'])] if per == 3 else [])
                        same = [q for q in T if q['year'] == r['year'] and q['specialty'] == r['specialty'] and q[col] == page]
                        v = got[r['specialty']][same.index(r)]
                        need([v[i*per]]+([v[i*per+2]] if per == 3 else []) == want, f"{r['year']} {r['specialty']} {r['track']}")
                        seen += 1
                    if 'all' in got:
                        for y in n:
                            if str(n[y]['report']) == rep:
                                need(got['all'][0][(int(rep)-int(y))*per] == n[y]['all_specialties'], 'all specialties of '+y)
        need(seen == 2*len(T), 'cells read')
        for r in O[:4]:
            m = re.search(r'Diagnostic Radiology \d+ (\d+) (\d+) ', text(P/f"aoa_match_{r['year']}.html"))
            need(m[2] == r['osteopathic_match_diagnostic'], 'osteopathic match of '+r['year'])
        for r in Y:
            q = text(P/r['paper'], r['pdf_page'])
            q = q[q.index(' Radiology '):]
            m = re.search(r'(?m)^ *'+re.escape(r['report_year'])+r'(?: \(All Positions\))?\s+\$[\d,]+\s+\$([\d,]+)', q)
            need(m[1].replace(',', '') == r['average_starting_pay_dollars'], 'pay of '+r['report_year'])
            need(re.search(rf"\b{r['calendar_year_of_the_prices']} +{re.escape(r['consumer_prices_1982_84_is_100'])}\b", text(P/'prices.html')), 'prices of '+r['calendar_year_of_the_prices'])
        for r in Q:
            need(r['words'] in re.sub(r'\s+', ' ', text(P/r['file'])), 'quotation: '+r['words'][:60])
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
    print(f"years {len(S)}, cells {len(T)}, quotations {len(Q)}, {card}, papers {len(F) if a.papers else 'only with --papers'}")
    print('count: PASS')


if __name__ == '__main__':
    main()
