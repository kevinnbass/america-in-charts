"""count.py [--check] [--papers FOLDER] : holds every price of the page, the limits and the card in words against the tables, draws the card again, and stops at the first thing that differs. With --papers it also reads the saved papers: the World Bank's workbook cell by cell, and every quotation."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree
ROOT = Path(__file__).resolve().parents[1]
MONTHS = 'January February March April May June July August September October November December'.split()


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def text(p):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'), flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))


def workbook(p):
    """{month: dollars} of column E, Crude oil, WTI, of the sheet Monthly Prices, read from the workbook's own XML"""
    tag = lambda e: e.tag.split('}')[1]
    with zipfile.ZipFile(p) as z:
        xml = lambda n: ElementTree.fromstring(z.read(n))
        shared = [''.join(t.text or '' for t in e.iter() if tag(t) == 't') for e in xml('xl/sharedStrings.xml')]
        rid = next(v for e in xml('xl/workbook.xml').iter() if tag(e) == 'sheet' and e.get('name') == 'Monthly Prices' for k, v in e.attrib.items() if k.endswith('}id'))
        at = next(e.get('Target') for e in xml('xl/_rels/workbook.xml.rels') if e.get('Id') == rid)
        cell = {}
        for c in (e for e in xml('xl/'+at.removeprefix('/xl/')).iter() if tag(e) == 'c'):
            v = next((e.text for e in c if tag(e) == 'v'), None)
            if v is not None and re.fullmatch(r'[AE]\d+', c.get('r')):
                cell[c.get('r')] = shared[int(v)] if c.get('t') == 's' else v
    head = [int(k[1:]) for k, v in cell.items() if k[0] == 'E' and v == 'Crude oil, WTI']
    need(len(head) == 1 and cell[f'E{head[0]+1}'] == '($/bbl)', 'column E of the workbook')
    return {v: round(float(cell['E'+k[1:]]), 4) for k, v in cell.items() if k[0] == 'A' and re.fullmatch(r'(1999|2000)M\d\d', v)}


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    T, Q, F = (rows(n) for n in ('tables/oil.tsv', 'tables/quotations.tsv', 'sources.tsv'))
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    v = {r['code']: float(r['dollars_a_barrel']) for r in T}
    codes = [f'{y}M{m:02}' for y in (1999, 2000) for m in range(1, 13)]
    name = lambda c: f'{MONTHS[int(c[5:])-1]} {c[:4]}'
    need(list(v) == codes and all(r['month'] == name(r['code']) and r['on_the_card'] == ('yes' if int(r['code'][5:]) % 2 == 0 else 'no') for r in T), 'the months')
    for i, m in enumerate(MONTHS, 1):
        b = '**' if i % 2 == 0 else ''
        need(f"| {m} | {b}{v[f'1999M{i:02}']:.1f}{b} | {b}{v[f'2000M{i:02}']:.1f}{b} |" in page, "the page's row of "+m)
    for c in codes:
        if int(c[5:]) % 2 == 0:
            need(re.search(name(c)+r'(?: \(by the 12th it had reached \$36\))? \$'+f'{v[c]:.0f}'+r'\.', alt), 'the card in words, '+name(c))
    words = lambda x: ', '.join(x[:-1])+' and '+x[-1]
    above = [name(c)[:-5] for c in codes if v[c] > 30]
    need(all(c[:4] == '2000' for c in codes if v[c] > 30) and len(above) == 5 and f'Five monthly averages of 2000 are above $30: {words(above)}.' in page, 'months above $30')
    fell = [c for p, c in zip(codes, codes[1:]) if v[c] < v[p]]
    need(f"The average fell in {words([name(c)[:-5] for c in fell if c < '2000'])} 1999 and in {words([name(c)[:-5] for c in fell if c > '2000'])} 2000." in limits, 'months that fell')
    top = max(codes, key=v.get)
    need(f'the highest monthly average of the two years was ${v[top]:.1f}, in {name(top)}.' in limits and f"The average of that month was ${v['2000M10']:.0f}," in limits, 'highest month')
    need(f"The average price of March 1999 was ${v['1999M03']:.1f}." in limits and f"The real average for March 1999 was ${v['1999M03']:.0f}." in alt and f"averaged ${v['1999M02']:.0f} in February 1999" in limits, 'February and March 1999')
    need(f"averaged ${v['1999M02']:.0f} a barrel that February. It averaged ${v['1999M04']:.0f} in April, ${v['1999M12']:.0f} in December and ${v['2000M10']:.0f} in October 2000. By October 12, 2000 it had reached $36" in page, 'the sentence of the page')
    said = ' '.join(r['words'] for r in Q)
    for n, t in (('README.md', page), ('LIMITS.md', limits)):
        for x in re.findall(r'\u201c([^\u201d]+)\u201d', t):
            need(x in said or x.lower() in said.lower() or x in ('may', 'Real average') or x in ' '.join(r['paper'] for r in F), f'{n}: quotation {x[:60]}')
        for link in re.findall(r'\]\((?!http)([^)#]+)\)', t):
            need((ROOT/link).is_file(), f'{n}: link {link}')
        for link in re.findall(r'\]\((http[^)]+)\)', t):
            need(link in {r['address'] for r in F}, f'{n}: address {link}')
    need(all(f"({r['address']})" in page for r in F), 'a source is missing on the page')
    if a.papers:
        P = a.papers
        for r in F:
            need(hashlib.sha256((P/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
        need(workbook(P/'worldbank_CMO-Historical-Data-Monthly.xlsx') == v, 'the prices of the workbook')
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
    print(f"months {len(T)}, quotations {len(Q)}, {card}, papers {len(F) if a.papers else 'only with --papers'}")
    print('count: PASS')


if __name__ == '__main__':
    main()
