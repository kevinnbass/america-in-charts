"""count.py [--check] [--papers FOLDER] : adds up the table, holds the page and the card against it, and stops at the first number that changed."""
import argparse, csv, hashlib, html, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def rows(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    papers = a.parse_args().papers
    T, Q, S = rows('tables/the_four_sums.tsv'), rows('tables/quotations.tsv'), rows('sources.tsv')
    D = {r['key']: int(r['dollars']) for r in T}
    two = D['foundation_1']+D['foundation_2']
    got = dict(times=round(D['fund']/D['arm'], 1), from_27_5=round(27.5e9/D['arm'], 1), two_foundations=two, with_the_arm=two+D['arm'], years_with_both=int(D['fund']/(two+D['arm'])))
    want = dict(times=173.4, from_27_5=170.3, two_foundations=1468951966, with_the_arm=1630470508, years_with_both=17)
    need(got == want, str(got))
    page, limits, alt = [(ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md', 'ALT.txt')]
    for r in T:
        line = next((x for x in page.splitlines() if x.startswith('|') and f"${int(r['dollars']):,}" in x), '')
        need(line and r['address'] in line and r['file in the IRS archive'] in line, 'row on the page: '+r['what'])
    for t in ('= 173.4 years', 'still 170.3', f'${two:,}', f"${two+D['arm']:,} a year", 'it is 17 years', '$157,745,235'):
        need(t in page, 'not on the page: '+t)
    for t in (f'${two:,}', 'covers 17 years', '170.3 years', '$157,745,235'):
        need(t in limits, 'not in the limits: '+t)
    need(f"${D['arm']/1e6:.0f} million" in alt and f'${two/1e9:.2f} billion' in alt, 'ALT.txt')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], 'changed: '+r['address'])
    with tempfile.TemporaryDirectory() as t:
        out = Path(t)/'card.png'
        subprocess.run([sys.executable, '-IB', str(ROOT/'build/draw.py'), str(out)], check=True)
        im = Image.open(out).convert('RGB')
    for name, w in (('CARD.png', im.width), ('preview1000.png', 1000), ('preview390.png', 390)):
        z = im if w == im.width else im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)
        with Image.open(ROOT/name) as saved:
            need(saved.size == z.size and ImageChops.difference(saved.convert('RGB'), z).getbbox() is None, 'the picture '+name)
    if papers:
        for r in S:
            if not r['address'].startswith('tables/'):
                need(digest(papers/r['file']) == r['sha256'], 'changed: '+r['file'])
        file = {r['file'].split('_')[-1][:18]: r['file'] for r in S if r['file'].endswith('.xml')}
        for r in T[1:]:
            x = (papers/file[r['file in the IRS archive'][:18]]).read_text(encoding='utf-8-sig')
            field = 'CYTotalExpensesAmt' if r['key'] == 'arm' else 'TotalExpensesDsbrsChrtblAmt'
            need(re.findall(f'<{field}>([^<]*)<', x) == [r['dollars']] and '<TaxPeriodEndDt>2025-12-31<' in x, 'the return: '+r['what'])
            if r['key'] == 'arm':
                need('<CYGrantsAndSimilarPaidAmt>157745235<' in x and '<PoliticalCampaignActyInd>0<' in x and 'OPEN SOCIETY ACTION FUND' in x, 'the arm')
        for r in Q:
            if not r['saved file'].endswith('.jpg'):           # the excerpt of the Financial Times is a picture: read it by eye
                x = html.unescape(re.sub(r'<[^<>]*>', ' ', (papers/r['saved file']).read_text(encoding='utf-8-sig')))
                need(r['exact words'] in ' '.join(x.split()), 'the quotation: '+r['what'])
        print('The papers agree. Read by eye:', sum(r['saved file'].endswith('.jpg') for r in Q), 'quotations in one picture.')
    f = ROOT/'MANIFEST.sha256'
    for x in f.read_text().splitlines():
        h, k = x.split('  ', 1)
        need(digest(ROOT/k) == h, 'changed: '+k)
    print('count: PASS', got)


main()
