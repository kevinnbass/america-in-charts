"""count.py [--check] [--papers FOLDER] : holds every rate, count and quotation of the page, the limits and the card in words against the tables, draws the card again, and stops at the first thing that differs. With --papers it also reads the saved papers: the 37 rates and the surtax are counted out of them anew, and every quotation is looked up."""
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


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def text(p):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'), flags=re.S | re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).replace(' ,', ',').replace(' .', '.')


def papers(P, T, Q, F):
    for r in F:
        need(hashlib.sha256((P/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
    page = (P/'ca_ch04_2027.html').read_text(encoding='utf-8')
    found = {}
    for tr in re.findall(r'<tr>(.*?)</tr>', page, flags=re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.findall(r'<td>(.*?)</td>', tr, flags=re.S)]
        if len(c) == 6 and re.fullmatch(r'040[1-6]\.\d\d\.\d\d', c[0]) and 'over access commitment' in c[2].lower():
            found.setdefault(c[0], c)
    need(sorted(found) == [r['item'] for r in T], 'the items above the limits in chapter 4')
    order = text(P/'ca_surtax_order_2026_gazette.html')
    lists = {}
    for n in '123':
        m = re.search(r'SCHEDULE '+n+r' \(Subsection 1\(1\) and paragraph 2\(a\)\) Goods Subject to (\d+)% Surtax (.*?) SCHEDULE', order)
        need(f'set out in Schedule {n}, {m[1]}%' in order, 'schedule '+n)
        for k in re.findall(r'\d{4}\.\d\d\.\d\d', m[2]):
            lists[k] = m[1]
    need(not [k for k in lists if k[:4] in ('0401', '0403', '0405')] and lists['0406.10.10'] == '25', 'butter, milk and cream are on no list; cheese within the limits is')
    for r in T:
        c = found[r['item']]
        need((c[2], c[4]) == (r['goods'], r['general_rate_as_printed']), 'the line '+r['item'])
        us = re.search(r'UST ([\d.]+)% (but not less than \S+)', c[5])
        need(r['lower_american_rate_as_printed'] == (us[0][4:] if us else ''), 'the American rate of '+r['item'])
        need(r['percent_for_american_goods'] == re.match(r'[\d.]+', us[1] if us else c[4])[0], 'the percent of '+r['item'])
        need(r['surtax_percent'] == lists.get(r['item'], '0'), 'the surtax of '+r['item'])
    need(re.search(r'0405\.10\.10 00 \S.{60,90}- Butter - Within access commitment KGM [\d.]+.{1,3}/kg [A-Z, ]*\bUST\b[A-Z, ]*: Free', text(P/'ca_ch04_2027.html')), 'butter is free up to the limit')
    need(re.search(r'2105\.00\.92 Ice cream.{60,90}- Over access commitment 277%', text(P/'ca_ch21_2027.html')), 'ice cream')
    for r in Q:
        need(r['words'] in text(P/r['file']), 'quotation: '+r['words'][:60])


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    C, T, Q, F = (rows(n) for n in ('tables/rows_of_the_chart.tsv', 'tables/dairy_above_the_limits.tsv', 'tables/quotations.tsv', 'sources.tsv'))
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    by = {r['item']: r for r in T}
    rate = {r['goods']: r['percent'] for r in C}
    for r in C[:-1]:
        q = [by[k] for k in r['items'].split()]
        need({(x['percent_for_american_goods'], x['surtax_percent']) for x in q} == {(r['percent'], r['surtax_percent'])}, 'the bar '+r['goods'])
        floors = sorted({re.search(r'\$([\d.]+)/(kg|hl)', x['lower_american_rate_as_printed'] or x['general_rate_as_printed']).groups() for x in q}, key=lambda x: float(x[0]))
        floor = f'${floors[0][0]}/{floors[0][1]}' if len(floors) == 1 else f'${floors[0][0]} to ${floors[-1][0]}/{floors[0][1]}'
        name = r['goods']+(f' ({len(q)} lines of the tariff)' if len(q) > 2 else '')
        more = 'none' if r['surtax_percent'] == '0' else r['surtax_percent']+'%'
        need(f"| {name} | {r['percent']}% | {floor} | {more} |" in page.replace('**', ''), 'the row of '+r['goods'])
    for r in C:
        more = f" ({r['surtax_percent']}% surtax on top)" if r['surtax_percent'] not in ('', '0') else ''
        need(f"{r['goods']}{more}: {r['percent']}%." in alt, 'the card in words, '+r['goods'])
    need([k for k in by if k.startswith('0406')] == next(r for r in C if r['goods'].startswith('Cheese'))['items'].split(), 'every cheese')
    every = sorted((r['percent_for_american_goods'] for r in T), key=float)
    n, low, high, whey = len(every), every[1], every[-1], every[0]
    taxed = sum(r['surtax_percent'] != '0' for r in T)
    need((whey, high) == (rate['Powdered whey'], rate['Ghee and dehydrated butter']), 'the two ends')
    need(f'has {n} dairy rates above the limits. For American goods {n-1} of them lie between {low}% and {high}%. The {n}th is powdered whey, {whey}%.' in page, 'the count')
    need(f'All {n} regular rates for dairy above the limits in the tariff\'s chapter 4: {low}% to {high}%, but {whey}% for American powdered whey.' in alt, 'the foot in words')
    need(f'Of the {n} dairy rates above the limits, {taxed} carry it.' in page and f'The {n} are in chapter 4' in limits, 'the surtax count')
    general = re.match(r'[\d.]+', by['0404.10.22']['general_rate_as_printed'])[0]
    need(f'{whey}% where the general rate is {general}%' in page and f'{whey}%, where the general rate is {general}%' in limits, 'the whey')
    need([r['item'] for r in T if r['lower_american_rate_as_printed']] == ['0404.10.22'], 'only whey has a lower American rate')
    title = f"# Past a yearly limit, Canada's tariff on American butter is {rate['Butter']}%\n"
    need(page.startswith(title) and alt.startswith(title[2:]), 'the title')
    need(f"“entirely unjustified” is {C[-1]['percent']}%.**" in page, 'the line under the title')
    need(f"Ghee and dehydrated butter have {high}%." in limits and f"That anybody pays {rate['Butter']}%." in limits, 'the limits')
    said = [r['words'] for r in Q]
    for name, t in (('README.md', page), ('LIMITS.md', limits)):
        for x in re.findall(r'“([^“”]+)”', t):
            need(x in ('as announced', 'Over access commitment', 'over access commitment') or any(x in w for w in said), f'{name}: quotation {x[:60]}')
        for x in re.findall(r'^> (.+)$', t, flags=re.M):
            need(any(x in w for w in said), f'{name}: quotation {x[:60]}')
        for link in re.findall(r'\]\((?!http)([^)#]+)\)', t):
            need((ROOT/link).is_file(), f'{name}: link {link}')
        for link in re.findall(r'\]\((http[^)]+)\)', t):
            need(link in {r['address'] for r in F}, f'{name}: address {link}')
    need(all(f"({r['address']})" in page for r in F), 'a source is missing on the page')
    if a.papers:
        papers(a.papers, T, Q, F)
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
    print(f"dairy rates {n}, with surtax {taxed}, bars {len(C)}, quotations {len(Q)}, {card}, papers {len(F) if a.papers else 'only with --papers'}")
    print('count: PASS')


if __name__ == '__main__':
    main()
