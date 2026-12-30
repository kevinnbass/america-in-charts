"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, reads the question on politics again on all eight forms and counts the words again."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
ANSWERS = ['Very liberal', 'Somewhat liberal', 'Neutral', 'Somewhat conservative', 'Very conservative', 'Prefer not to answer']
WORDS = ['conservative', 'liberal', 'movable middle', 'COVID', 'zebra crossing']
RULES = ['capital or small letters, also inside a longer word']*3+['the same rule; a control that has to be found', 'the same rule; a control that must not be found']
ORDERS = ['75N98020F00001', '75N98021F00001', '75N98022F00001']


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def name(i):
    return i+('.docx' if i in ('132637601', '132639501', '132639601', '132644301') else '.pdf')


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def pages(p):
    """the pages of a document as text; a Word file and a web page count as one page"""
    if p.suffix == '.pdf':
        r = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, check=True)
        return r.stdout.decode('utf-8', 'replace').split('\f')
    if p.suffix == '.docx':
        with zipfile.ZipFile(p) as z:
            s = z.read('word/document.xml').decode('utf-8')
        return [html.unescape(re.sub('<[^>]+>', '', re.sub('</w:p>|<w:br/>|<w:tab/>', ' ', s)))]
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)))
    return [s]


def text(p):
    return re.sub(r'\s+', ' ', ' '.join(pages(p)))


def bare(s):
    return re.sub(r'\s+', '', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def politics(p):
    """number of the question, its page, and the order behind each of the six answers"""
    for k, s in enumerate(pages(p), 1):
        m = re.search(r'(\d+)\.\s+When it comes to overall public policy from the federal\s+government', s)
        if m:
            rest = ' '.join(pages(p)[k-1:k+1])
            rest = re.sub(r'\s+', ' ', rest[rest.index(m.group(0)):])
            out = {}
            for a in ANSWERS:
                out[a] = re.search(re.escape(a)+r' \[ \] > (TERMINATE|CONTINUE)', rest).group(1)
            return int(m.group(1)), k, out
    raise ValueError('no question on politics: '+p.name)


def orders(p):
    J = {r['Award ID']: r for r in json.loads(p.read_text(encoding='utf-8'))['results']}
    return [[i, J[i]['Start Date'], f"{J[i]['Award Amount']:.2f}", f"{J[i]['Total Outlays']:.2f}", 'https://www.usaspending.gov/award/'+J[i]['generated_internal_id']] for i in ORDERS]


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    F, G, D, W, Q, M = [table(n) for n in ('the_question_on_eight_forms', 'groups_planned_in_three_rounds', 'all_266_documents', 'what_was_counted', 'quotations', 'three_orders_to_fors_marsh')]
    stop = [[a for a in ANSWERS if r[a] == 'TERMINATE'] for r in F]
    need(len(F) == 8 and sum(int(r['groups']) for r in F) == 18, 'eight forms, 18 groups')
    need(stop == [ANSWERS[:3]+ANSWERS[5:], ANSWERS[3:]]+[[]]*6, 'who is sent off')
    need([sum(int(r['groups']) for r in G if r['round'].startswith(m)) for m in ('May', 'July', 'November')] == [18]*3, 'three rounds of 18')
    need([sum(int(r['groups']) for r in G if r['politics'] == p) for p in ('conservative', 'neutral or liberal', 'a mix')] == [8, 3, 43], 'politics of the 54 groups')
    need(len(D) == 266 and len({r['number'] for r in D}) == 266, '266 documents')
    for r in W[:4]:
        n = [int(d[r['words']]) for d in D]
        need([int(r['documents that have them']), int(r['times'])] == [sum(v > 0 for v in n), sum(n)], 'the words: '+r['words'])
    need(int(W[4]['times']) == 0, 'the control')
    need(round(sum(float(r['obligated in dollars']) for r in M), 2) == 911174285.31, 'the three orders')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Biden\'s COVID campaign wanted conservatives in the room. Liberal? "TERMINATE"\n') and len(alt) < 1000, 'headline or ALT')
    for r in W[:4]:
        need(f"| {r['words']} | {int(r['documents that have them']):,} | {int(r['times']):,} |" in page, 'the count on the page: '+r['words'])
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
        P = args.papers
        with ThreadPoolExecutor(3) as ex:
            list(ex.map(lambda r: pages(P/r['file']), [r for r in S if not r['address'].startswith('tables/')]))
        for r in Q:
            p = P/r['file']
            s = bare(pages(p)[int(r['page'])-1] if p.suffix == '.pdf' else pages(p)[0])
            need(bare(r['exact words']) in s and bare(r['exact words'])+'zz' not in s, 'quotation: '+r['exact words'][:60])
        for r in F:
            q, k, ans = politics(P/name(r['address'].split('=')[1]))
            need([r['question'], r['page']]+[r[a] for a in ANSWERS] == [str(q), str(k)]+[ans[a] for a in ANSWERS], 'the form: '+r['form'])
        for r, v in zip(M, orders(P/'usa_forsmarsh_awards.json')):
            need(list(r.values()) == v, 'the order '+r['order'])
        T = {p.stem: text(p) for p in sorted((P/'whole_set').glob('*.txt'))}
        need(set(T) == {r['number'] for r in D}, 'the whole set')
        for r in D:
            need([int(r[w]) for w in WORDS[:4]] == [len(re.findall(w, T[r['number']], re.I)) for w in WORDS[:4]], 'counted again: '+r['number'])
        need(not any(WORDS[4] in t for t in T.values()), 'the control, counted again')
        print(len(Q), 'quotations found, eight forms read again, 266 documents counted again.')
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
    except (ValueError, KeyError, AttributeError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
