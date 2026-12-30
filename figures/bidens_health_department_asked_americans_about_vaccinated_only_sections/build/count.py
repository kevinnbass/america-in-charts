"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, reads the lists again and counts the words again in all 266 documents."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import zipfile
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
WORDS = ['vaccinated-only', 'should be required to be fully vaccinated', 'private indoor and outdoor gatherings', 'to blame for where we are at', 'hard to empathize', 'personal choice', 'unconstitutional', 'COVID', 'zebra crossing']
RULES = ['capital or small letters, also inside a longer word']*7+['the same rule; a control that has to be found', 'the same rule; a control that must not be found']
FORMS = {'June 2021': '132638101', 'July 2021': '132639001', 'August 2021': '132640001'}
ORDERS = ['75N98020F00001', '75N98021F00001', '75N98022F00001']
TITLE = '# Biden\'s health department asked Americans about "vaccinated-only" sections\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def paragraphs(p):
    """a Word file's paragraphs, in order; a table's cell is a paragraph, too"""
    with zipfile.ZipFile(p) as z:
        s = z.read('word/document.xml').decode('utf-8')
    return [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', re.sub('<w:br/>|<w:tab/>', ' ', x)))).strip() for x in s.split('</w:p>')]


@lru_cache(None)
def text(p):
    if p.suffix == '.docx':
        with zipfile.ZipFile(p) as z:
            foot = [html.unescape(re.sub('<[^>]+>', '', z.read(n).decode('utf-8'))) for n in z.namelist() if re.fullmatch(r'word/(?:header|footer)\d*\.xml', n)]
        return re.sub(r'\s+', ' ', ' '.join(paragraphs(p)+foot))
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    else:
        s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)))
    return re.sub(r'\s+', ' ', s)


def options(p, stem):
    """the list of a question: {number: words}, out of the Word file"""
    q, out = [x for x in paragraphs(p) if x], {}
    for i, x in enumerate(q):
        m = re.fullmatch(re.escape(stem)+r'_(\d+)', x)
        if m:
            out[int(m[1])] = q[i+1]
    return out


def orders(p):
    A = {r['Award ID']: r for r in json.loads(p.read_text(encoding='utf-8'))['results']}
    return [[k, A[k]['Start Date'], f"{A[k]['Award Amount']:.2f}", f"{A[k]['Total Outlays']:.2f}", 'https://www.usaspending.gov/award/'+A[k]['generated_internal_id']] for k in ORDERS]


def times(w, s):
    return len(re.findall(re.escape(w), s, re.I))


def bare(s):
    return re.sub(r'\s+', '', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    P, S10, F15, R10, O, Q, D, C = [table(n) for n in ('the_places_on_three_forms', 'the_ten_statements_of_june', 'the_fifteen_statements_of_september', 'the_ten_restrictions_of_july_29', 'three_orders_to_fors_marsh', 'quotations', 'all_266_documents', 'what_was_counted')]
    need((len(S10), len(F15), len(R10)) == (10, 15, 10), 'the lists')
    need(len([r for r in P if r['June 2021'] == 'yes']) == 10, 'nine places and none of the above')
    need(sum(round(float(r['obligated in dollars'])*100) for r in O) == 91117428531, 'the three orders')
    need(len(D) == 266 and len({r['number'] for r in D}) == 266, '266 documents')
    for r in C[:-1]:
        n = [int(d[r['words']]) for d in D]
        need([int(r['documents that have them']), int(r['times'])] == [sum(v > 0 for v in n), sum(n)], 'the words: '+r['words'])
    need(int(C[-1]['times']) == 0, 'the control')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1000, 'headline or ALT')
    for r in C[:-1]:
        need(f"| {r['words']} | {int(r['documents that have them']):,} | {int(r['times']):,} |" in page, 'the count on the page: '+r['words'])
    for r in P:
        if r['June 2021'] == 'yes':
            need(r['words of the June form'] in page, 'the place on the page: '+r['words of the June form'])
    need('$911,174,285' in page, 'the sum on the page')
    known = bare(' '.join(r['exact words'] for r in Q))
    for s in re.findall(r'(?m)^> (.+)$', page):
        need(bare(s) in known, 'a quotation on the page that is not in the table: '+s[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            s = bare(text(args.papers/r['file']))
            need(bare(r['exact words']) in s and bare(r['exact words'])+'zz' not in s, 'quotation: '+r['exact words'][:60])
            if r['page of our print']:
                pp = subprocess.run(['pdftotext', '-raw', '-f', r['page of our print'].split(',')[0], '-l', r['page of our print'].split(',')[0], str(args.papers/(r['file'][:9]+'_print.pdf')), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
                need(bare(r['exact words'])[:20] in bare(pp), 'the page of: '+r['exact words'][:60])
        for col, i in FORMS.items():
            o = options(args.papers/(i+'.docx'), 'req_place')
            for r in P:
                need((int(r['number']) in o) == r[col].startswith('yes'), 'the places, read again: '+col+' '+r['number'])
                if r['number'] in o or int(r['number']) in o:
                    same = bare(o[int(r['number'])]).startswith(bare(r['words of the June form'] or r['words where they differ']))
                    need(same == (r[col] == 'yes') or r['June 2021'] == 'no', 'the words of a place: '+col+' '+r['number'])
        for tab, i, stem in ((S10, '132638101', 'require'), (F15, '132641501', 'frustrations'), (R10, '132639801', 'new_restrict')):
            o = options(args.papers/(i+'.docx'), stem)
            need({int(r['number']): r['exact words'] for r in tab} == o, 'the list, read again: '+stem)
        need(orders(args.papers/'usa_forsmarsh_awards.json') == [list(r.values()) for r in O], 'the orders, read again')
        T = {p.stem: re.sub(r'\s+', ' ', p.read_text(encoding='utf-8', errors='replace')) for p in sorted((args.papers/'whole_set').glob('*.txt'))}
        need(set(T) == {r['number'] for r in D}, 'the whole set')
        for r in D:
            need([int(r[w]) for w in WORDS[:-1]] == [times(w, T[r['number']]) for w in WORDS[:-1]], 'counted again: '+r['number'])
        need(not any(times(WORDS[-1], t) for t in T.values()), 'the control, counted again')
        print(len(Q), 'quotations found, 4 lists read again, 266 documents counted again.')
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
