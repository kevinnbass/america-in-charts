"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation, adds the money and counts the 72 summaries again (needs pdftotext and pdfimages)."""
import argparse
import csv
import hashlib
import html
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
RIGHT = re.compile(r"\b(?:conservatives?|conservatism|right[- ]wing(?:ers?)?|(?:far|radical|extreme|alt|hard|populist|christian|religious)[- ]right|republicans?|trump\w*|brexit\w*|evangelicals?|pro-life|traditionalists?)\b", re.I)
LEFT = re.compile(r"\b(?:liberals|progressives|left[- ]wing(?:ers?)?|(?:far|radical|extreme|hard|populist)[- ]left|leftists?|socialists?|communis\w+|antifa|anarchis\w+|marxis\w+)\b", re.I)
WIDER = re.compile(r"\banti-?gender\b|\banti-?feminis\w+|\bpopulis\w+", re.I)
CUTS = {'four_goals.png': (126, 461, 2215, 1275), 'targeted_line1.png': (1650, 766, 2207, 822), 'targeted_line2.png': (138, 824, 1210, 880)}
# the brochure is a picture without text: these were read by eye, and the page's picture is held by its hash
EYE = 'untwist_brochure_2023.pdf'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)
    s = html.unescape(re.sub('<[^>]+>', '', s))
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')


def money(t):
    """the project's EU contribution: the first sum behind the explanation of that line"""
    m = re.search(r'equal to the grant amount\.\s*€\s*([\d ]+,\d\d)', t)
    need(m, 'EU contribution')
    return float(m[1].replace(' ', '').replace(',', '.'))


def pages(pdf):
    t = subprocess.run(['pdftotext', str(pdf), '-'], check=True, capture_output=True, text=True).stdout
    return [re.sub(r'\s+', ' ', p) for p in t.split('\f')]


def summaries(folder):
    """every project of the three booklets, with the words that its own pages use for the right and for the left"""
    rows, outside = [], []
    for y in ('2021', '2022', '2023'):
        P = pages(folder/f'booklet_{y}.pdf')[5:]
        T = {}
        for p in P:
            ids = set(re.findall(r'\b101\d{6}\b', p))
            need(len(ids) < 2, 'two projects on one page')
            if ids:
                T.setdefault(ids.pop(), []).append(p)
            elif RIGHT.search(p) or LEFT.search(p):
                outside.append(p)
        for i, ps in T.items():
            s = ' '.join(ps)
            rows.append((y, i, *('; '.join(sorted({v.lower() for v in r.findall(s)})) for r in (RIGHT, LEFT, WIDER))))
    return rows, outside


def check(args):
    import draw_card
    Q, S, A = [draw_card.table(n) for n in ('quotations', 'eu_money', '72_democracy_projects')]
    five = [float(r['EU contribution in euros']) for r in S if r['EU call'] == '2021']
    need(len(five) == 5 and round(sum(five), 2) == 12471931.25, 'five projects, €12,471,931.25')
    need([r['EU contribution in euros'] for r in S if r['project'] in ('UNTWIST', 'YOU-DARE', 'EuLeSov')] == ['2697318.25', '2999642.50', '260347.92'], 'the sums')
    need(len(A) == 72 and len({r['number'] for r in A}) == 72 and [sum(r['call of'] == y for r in A) for y in ('2021', '2022', '2023')] == [17, 29, 26], '72 projects')
    need(sorted(r['project'] for r in A if r['right named with']) == ['DEMOCRAT', 'FIERCE', 'UNTWIST'] and not [r for r in A if r['left named with']], 'three for the right, none for the left')
    need(sum(bool(r['right named with'] or r['populist, anti-gender or anti-feminist']) for r in A) == 11, 'the wider rule')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# European Union: €2.7 million to win back voters from the right\n\n![') and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(r['exact words'].replace('""', '"') in page, 'on the page: '+r['exact words'][:60])
    for r in S:
        need('€{:,.2f}'.format(float(r['EU contribution in euros'])) in page, 'sum on the page: '+r['project'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {}
        eye = 0
        for r in Q:
            if r['file'] == EYE:
                eye += 1
                continue
            t = text.setdefault(r['file'], plain((args.papers/r['file']).read_text(encoding='utf-8')))
            need(r['exact words'] in t and r['exact words']+'zz' not in t, 'quotation: '+r['exact words'][:60])
        for r in S:
            need(abs(money(plain((args.papers/r['file']).read_text(encoding='utf-8')))-float(r['EU contribution in euros'])) < .001, 'money: '+r['project'])
        need(RIGHT.search('a far-right party') and LEFT.search('a far-left party'), 'control')
        rows, outside = summaries(args.papers)
        need(not outside, 'a hit outside the projects')
        need(rows == [(r['call of'], r['number'], r['right named with'], r['left named with'], r['populist, anti-gender or anti-feminist']) for r in A], 'the 72 summaries, counted again')
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(['pdfimages', '-png', '-f', '3', '-l', '3', str(args.papers/EYE), d+'/p'], check=True)
            whole = Image.open(d+'/p-000.png').convert('RGB')
            for n, box in CUTS.items():
                with Image.open(ROOT/'build/crops'/n) as c:
                    need(ImageChops.difference(c.convert('RGB'), whole.crop(box)).getbbox() is None, 'cut: '+n)
        print(f'{len(Q)-eye} quotations found by program; {eye} of the brochure were read by eye, its page is a picture. Three cuts match page 3. 72 summaries counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
