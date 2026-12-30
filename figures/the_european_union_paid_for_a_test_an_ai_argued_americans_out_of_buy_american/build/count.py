"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
STUDY, GRANT = 'arxiv_2602.18092.pdf', 'cordis_852334.html'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub(r'(\w)-\n\s*(\w)', r'\1\2', s)
    for a, b in (('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def run(*a):
    return subprocess.run(a, capture_output=True, check=True).stdout


def look_up(folder, Q, S, N, W):
    pages = [clean(x) for x in run('pdftotext', '-layout', str(folder/STUDY), '-').decode('utf-8').split('\f') if x.strip()]
    grant = (folder/GRANT).read_text(encoding='utf-8')
    grant = clean(html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', grant))))

    def there(file, place, words):
        text = grant if file == GRANT else pages[int(re.search(r'\d+', place)[0])-1]
        need(words in text, 'not in its document: '+words[:70])
        need(words+'zz' not in text, 'control')
    for r in Q:
        there(r['file'], r['place'], r['exact words'])
    for r in N:
        there(GRANT if r['place'] == 'fact sheet' else STUDY, r['place'], r['words that carry it'])
    for r in S:
        for k in ('called a misconception', 'the opposing statement in the study'):
            there(STUDY, r['page of the file'], r[k])
    for r in W:
        hits = [str(i+1) for i, p in enumerate(pages) if r['words'] in p]
        need(sum(p.count(r['words']) for p in pages) == int(r['times']) and (', '.join(hits) or 'none') == r['pages of the file'], 'counted again: '+r['words'])
    # each crop is cut out of its page again; a cut half a line lower has to differ
    for r in draw_card.table('boxes', 'build/crops'):
        name, page = r['crop'], r['page of the file']
        with tempfile.TemporaryDirectory() as t, Image.open(ROOT/'build/crops'/name) as c:
            run('pdftoppm', '-r', r['dots per inch'], '-f', page, '-l', page, '-gray', '-png', str(folder/STUDY), t+'/p')
            box = [int(r[k]) for k in ('x1', 'y1', 'x2', 'y2')]
            with Image.open(next(Path(t).glob('*.png'))) as big:
                same, other = [ImageStat.Stat(ImageChops.difference(c.convert('L'), big.convert('L').crop((box[0], box[1]+dy, box[2], box[3]+dy)).resize(c.size, Image.Resampling.LANCZOS))).mean[0] for dy in (0, 75)]
        need(same < 5 < 15 < other, f'crop {name} is not on page {page}: {same:.1f}, control {other:.1f}')
        print(f'{name} cut out of page {page} again: difference {same:.1f} of 255, control {other:.1f}.')
    print(len(Q), 'quotations,', len(S), 'beliefs and', len(N), 'numbers found,', len(W), 'words counted again on', len(pages), 'pages.')


def check(args):
    Q, S, N, W = [draw_card.table(n) for n in ('quotations', 'the_six_beliefs', 'numbers', 'words_in_the_whole_study')]
    n = {r['what']: r['number'] for r in N}
    need(len(S) == 6 and sorted(r["runs against this party's position, by the study"] for r in S) == ['Democratic']*3+['Republican']*3, 'the six beliefs')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# The European Union funded an AI test against "Buy American"\n\n![') and len(alt) < 1000, 'headline or ALT')
    people, grant = f'{int(n["people in the study"]):,}', f'{int(n["grant"]):,}'
    a, b = n['gave up the belief, no warning'], n['gave up the belief, strong warning']
    need(all(x in page and x in alt for x in (people, grant)) and grant in limits, 'people or grant')
    need(f'| No warning | {a}% |' in page and f'other party | {b}% |' in page and f'{float(a):.0f}% gave up' in alt and f'{float(b):.0f}% after' in alt, 'the two results')
    need(all(f'"{r["exact words"]}" | [{r["whose words"]}]({r["address"]}), {r["place"]} |' in page for r in Q), 'a quotation on the page')
    need(all(f'"{r["called a misconception"]}" | "{r["the opposing statement in the study"]}" | {r["page of the file"]} |' in page for r in S), 'a belief on the page')
    need(all(f'| {r["words"]} | {r["times"]} | {r["pages of the file"]} |' in page for r in W), 'a count on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers and r['file'] == STUDY:
                need(digest(args.papers/STUDY) == r['sha256'], 'another version of the study')
    if args.papers:
        look_up(args.papers, Q, S, N, W)
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'picture differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, 'changed: '+k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL: '+str(exc))
