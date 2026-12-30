"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again in all 266 documents."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import zipfile
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
WORDS = ['Republican', 'Democrat', 'Trump', 'McConnell', 'Biden', 'COVID', 'zebra crossing']
RULES = ['capital or small letters, also inside a longer word']*5+['the same rule; a control that has to be found', 'the same rule; a control that must not be found']
TITLE = "# Biden's health department tested which Republican could get you vaccinated\n"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def pages(p):
    """the pages of a document as text; a web page counts as one page"""
    if p.suffix == '.pdf':
        return subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace').split('\f')
    if p.suffix == '.docx':
        with zipfile.ZipFile(p) as z:
            return [html.unescape(re.sub('<[^>]+>', '', re.sub('</w:p>|<w:br/>|<w:tab/>', ' ', z.read('word/document.xml').decode('utf-8'))))]
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)))
    return [s]


def text(p):
    return re.sub(r'\s+', ' ', ' '.join(pages(p)))


def times(w, s):
    return len(re.findall(re.escape(w), s, re.I))


def bare(s):
    return re.sub(r'\s+', '', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def column(s):
    """page 5 and 6 run on: the first argument is broken there, with the label beside it"""
    return s.replace('poll_argue_1:96%of', '').replace('5COVID-19vaccine.senators', 'COVID-19vaccine.')


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    A, B, Q, D, W = [table(n) for n in ('the_five_arguments', 'the_second_test', 'quotations', 'all_266_documents', 'what_was_counted')]
    need([r["the form's label"] for r in A] == ['96% of senators', 'McConnell', 'Trump', 'OWS', 'Republican doctors'], 'the five arguments')
    need([r['share of the people asked'] for r in B] == ['1/3']*3 and B[2]['what the group read first'] == 'nothing', 'the three groups')
    V = table('three_earlier_forms_with_democrats')
    need(len(V) == 3 and all(r['exact words'] in {q['exact words'] for q in Q if q['address'] == r['address']} for r in V), 'the three earlier forms')
    need(len(D) == 266 and len({r['number'] for r in D}) == 266, '266 documents')
    for r in W[:-1]:
        n = [int(d[r['words']]) for d in D]
        need([int(r['documents that have them']), int(r['times'])] == [sum(v > 0 for v in n), sum(n)], 'the words: '+r['words'])
    need(int(W[-1]['times']) == 0, 'the control')
    need([d['number'] for d in D if int(d['Republican'])] == ['132639001'], 'the one form')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    for r in W[:-1]:
        need(f"| {r['words']} | {int(r['documents that have them']):,} | {int(r['times']):,} |" in page, 'the count on the page: '+r['words'])
    known = bare(' '.join(r['exact words'] for r in Q))
    for s in re.findall(r'(?m)^> (.+)$', page):
        need(bare(s) in known, 'a quotation on the page that is not in the table: '+s[:60])
    for r in A:
        need(r['exact words'] in page and bare(r['exact words']) in known, 'argument '+r['argument'])
    for r in B[:2]:
        need(bare(r['what the group read first']) in known, 'group '+r['group'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            pp = pages(args.papers/r['file'])
            s = column(bare(''.join(pp[int(k)-1] for k in r['page of our print'].split(', ')) if r['page of our print'] else pp[0]))
            need(bare(r['exact words']) in s and bare(r['exact words'])+'zz' not in s, 'quotation: '+r['exact words'][:60])
        T = {p.stem: text(p) for p in sorted((args.papers/'whole_set').glob('*.txt'))}
        need(set(T) == {r['number'] for r in D}, 'the whole set')
        for r in D:
            need([int(r[w]) for w in WORDS[:-1]] == [times(w, T[r['number']]) for w in WORDS[:-1]], 'counted again: '+r['number'])
        need(not any(times(WORDS[-1], t) for t in T.values()), 'the control, counted again')
        print(len(Q), 'quotations found, 266 documents counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the picture differs: '+n)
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
    except (ValueError, KeyError, IndexError, AttributeError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
