"""count.py --check [--papers FOLDER] : holds every number and quotation of the page, the limits and the chart in words against the tables, draws the chart again, and stops at the first thing that differs. With --papers it also reads WIPO's two reports: all twenty numbers out of its sentences, five countries of each year a second way out of its country table, and every quotation. That needs pdftotext."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'build'))
TEN = ['United States', 'Japan', 'China', 'South Korea', 'Germany', 'Switzerland', 'United Kingdom', 'France', 'Canada', 'Netherlands']
WIPO = {'United States': 'a total of at least', 'South Korea': 'the Republic of Korea', 'United Kingdom': 'UK', 'Netherlands': 'Kingdom of the Netherlands'}
TABLE = {'United States': 'United States of America', 'South Korea': 'Republic of Korea'}
PAPER = {'2025': ('wipi2026.pdf', 11), '2024': ('wipi2025.pdf', 15)}        # year: report, page of the PDF with the sentences
COUNTRIES = {'2025': (56, 59), '2024': (58, 61)}                            # year: first and last page of the PDF with the country table


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def num(s):
    return int(s.replace(',', ''))


def pages(pdf, *how):
    r = subprocess.run(['pdftotext', *how, str(pdf), '-'], check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    return [re.sub(r'[ \x08]+', ' ', p) for p in r.stdout.split('\f')]


def printed(page):
    """{country: number} out of the two sentences that name the top ten"""
    t = re.sub(r'\s+', ' ', page)
    a, b = t.index('Focusing on abroad filings'), t.index('round out the top 10 rankings for abroad filings')
    t, out = t[a:b], {}
    for c in TEN:
        name = WIPO.get(c, c)
        m = re.search(re.escape(name)+(r' (\d{2,3},\d{3})' if c == 'United States' else r'\)? \((\d{2,3},\d{3})\)'), t)
        need(m, f'{c} in the sentences')
        out[c] = num(m[1])
    return out


def country_table(folder, year):
    a, b = COUNTRIES[year]
    return re.sub(r'\s+', ' ', ' '.join(pages(folder/PAPER[year][0], '-raw', '-f', str(a), '-l', str(b))))


def by_table(tab, country):
    """(all, at home) out of the country table: the row has total, resident, non-resident and change by office, then all by origin"""
    lead = re.escape(TABLE.get(country, country))
    got = {m.groups() for m in re.finditer(r'(?<!People.s )\b'+lead+r' ([\d,]+) ([\d,]+) ([\d,]+) [−–+]?[\d,]+ ([\d,]+) [−–+]?[\d,]+ ', tab)}
    need(len(got) == 1, f'{country}: {len(got)} different rows in the country table')
    g = got.pop()
    need(num(g[0]) == num(g[1])+num(g[2]), country+': the row adds up')
    return num(g[3]), num(g[1])


def papers(folder, T, Q):
    for r in rows('sources.tsv'):
        need(hashlib.sha256((folder/r['file']).read_bytes()).hexdigest() == r['sha256'], 'the copy of '+r['file'])
    text = {f: pages(folder/f) for f, _ in PAPER.values()}
    for year, (f, n) in PAPER.items():
        want = {r['country']: num(r['filed_abroad']) for r in T[year]}
        need(printed(text[f][n-1]) == want, f'the ten numbers of {year} in the sentences')
        tab = country_table(folder, year)
        for r in T[year]:
            if r['all_applications']:
                need(by_table(tab, r['country']) == (num(r['all_applications']), num(r['at_home'])), f'{r["country"]} {year} in the country table')
    flat = lambda s: re.sub(r'\s+', ' ', re.sub(r'(?<=[a-z])- ?\n', '', s))
    for q in Q:
        need(q['words'] in flat(text[q['file']][int(q['pdf_page'])-1]), 'quotation '+q['id'])
    print('papers: 20 numbers out of the sentences, 10 again out of the country tables,', len(Q), 'quotations')


def check(folder):
    T = {y: rows(f'tables/filed_abroad_{y}.tsv') for y in ('2025', '2024')}
    Q = {q['id']: q for q in rows('tables/quotations.tsv')}
    for y, t in T.items():
        need([r['country'] for r in t] == TEN, 'the ten countries of '+y)
        v = [num(r['filed_abroad']) for r in t]
        need(v == sorted(v, reverse=True), 'the order of '+y)
        for r in t:
            if r['all_applications']:
                need(num(r['all_applications'])-num(r['at_home']) == num(r['filed_abroad']), f'all less home, {r["country"]} {y}')
    a, b = ({r['country']: r for r in T[y]} for y in ('2025', '2024'))
    n = lambda c, t=a: num(t[c]['filed_abroad'])
    page, limits, alt = ((ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for c in TEN:
        need(f'| {c}{" (at least)" if c == "United States" else ""} | {n(c, b):,} | {n(c):,} |' in page, 'the row '+c)
        need(f'{c} {n(c):,}' in page and f'{c} {n(c):,}' in alt, c+' in words')
    for c in ('China', 'United States', 'Japan'):
        need(f'| {c} | {num(a[c]["all_applications"]):,} | {num(a[c]["at_home"]):,} | {n(c):,} |' in page, 'all and at home, '+c)
    us, cn, jp = n('United States'), n('China'), n('Japan')
    need(f'lead over China, {us-cn:,}, and more than its lead over Japan, {us-jp:,}.' in page and us-jp < 48300 < us-cn, 'the two leads')
    change = lambda c: f'{100*(n(c)/n(c, b)-1):+.1f}%'.replace('-', '–')
    need(f'{change("United States")} and {change("China")}.' in limits, 'the changes between the printed numbers')
    need(f'{100*cn/num(a["China"]["all_applications"]):.1f}%' == '7.1%', "the part of China's filed abroad")
    # no number on the page without a table, a quotation or a sum of this program
    known = {x for t in T.values() for r in t for x in (f'{num(r[k]):,}' for k in ('filed_abroad', 'all_applications', 'at_home') if r[k])}
    said = ' '.join(q['words'] for q in Q.values())
    known |= set(re.findall(r'\d[\d,.]*\d', said)) | {f'{us-cn:,}', f'{us-jp:,}', change('United States')[1:-1], change('China')[1:-1]}
    for f, t in (('README.md', page), ('LIMITS.md', limits), ('ALT.txt', alt)):
        t = re.sub(r'\]\([^)]*\)|`[^`]*`', ' ', t)
        for x in re.findall(r'\d{1,3}(?:,\d{3})+|\d+\.\d+(?=%|-fold)', t):
            need(x in known, f'{x} in {f} has no source')
        for x in re.findall(r'“([^”]+)”', t):
            need(x.rstrip('.') in said or x in ('Based in', 'United States of America'), f'quotation in {f}: {x}')
    from PIL import Image, ImageChops
    import draw
    im, card = draw.draw(), Image.open(ROOT/'CARD.png').convert('RGB')
    need(im.size == card.size and ImageChops.difference(im, card).getbbox() is None, 'the chart drawn again')
    print('page, limits, words and chart agree with the tables')
    if folder:
        papers(folder, T, list(Q.values()))
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check', action='store_true', required=True)
    p.add_argument('--papers', type=Path)
    check(p.parse_args().papers)
