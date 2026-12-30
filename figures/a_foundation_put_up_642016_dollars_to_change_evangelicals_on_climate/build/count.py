"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the 49 descriptions again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
RULES = {'evangelical': (r'\bevangelicals?\b', 'evangelical, evangelicals'), 'conservative': (r'\bconservatives?\b', 'conservative, conservatives'),
         'liberal': (r'\bliberals?\b', 'liberal, liberals'), 'progressive': (r'\bprogressives?\b', 'progressive, progressives'),
         'Democrat': (r'\bdemocrat(?:s|ic)?\b', 'Democrat, Democrats, Democratic'), 'Republican': (r'\brepublicans?\b', 'Republican, Republicans'),
         'suburban women': (r'\bsuburban (?:women|mothers)\b', 'suburban women, suburban mothers'), 'climate': (r'\bclimate\b', 'climate (a control: the program must find it)')}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(s)
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u200b', '')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def strip(s):
    return clean(re.sub(r'<[^>]+>', '', re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S | re.I)))


def source(p):
    return p.read_text(encoding='utf-8', errors='replace')


def description(p):
    """the grant's own description, without the links to other grants under it"""
    s = source(p)
    return strip(s[s.index('<div class="post-wrapper">'):s.index('</article>')])


def database(folder):
    """the rows of the grant database whose program is Environmental Solutions"""
    out = []
    for r in re.findall(r'<tr>(.*?)</tr>', source(folder/'avdf_db.html'), re.S):
        t = [strip(x) for x in re.findall(r'<td>(.*?)</td>', r, re.S)]
        if len(t) == 6 and 'Environmental Solutions' in t[1]:
            out.append((t[0], t[2], t[3], t[5], re.search(r'href="([^"]+/grants/[^"]+)"', r)[1]))
    return out


def hits(text, word):
    return len(re.findall(RULES[word][0], text, re.I))


def saved(folder, address):
    return folder/'env'/(address.rstrip('/').rsplit('/', 1)[1]+'.html')


def dollars(s):
    return int(s.replace('$', '').replace(',', ''))


def check(args):
    Q, G, C, A, N = [draw_card.table(n) for n in ('quotations', 'the_three_grants', 'the_eight_campus_grants', 'all_49_grants', 'words_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A foundation put up $642,016 to change evangelicals on climate\n'), 'headline')
    need(len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'ALT')
    W = {r['key']: r['exact words'] for r in Q}
    need(len(W) == len(Q) and all(r['exact words'] in page for r in Q), 'a quotation is not on the page')
    need(sum(dollars(r['approved']) for r in G) == 642016 and len(G) == 3, 'the sum of the three grants')
    for r in G:
        need(f"| {r['receiver']} | {r['approved']} | {r['day approved']} |" in page and any(a['address'] == r['address'] and '$'+a['approved'] == r['approved'] for a in A), 'grant: '+r['approved'])
    need(len(C) == 8 and all(r['words of the document'] in W[r['quotation']] and f"| {r['campus']} | {r['grant']} |" in page for r in C), 'the campus grants')
    need(sum(dollars(r['grant']) for r in C) == 37643 and '$37,643' in page, 'the sum of the campus grants')
    need(len(A) == 49, '49 grants')
    for r in N:
        n = sum(int(a[r['word']]) > 0 for a in A)
        need(str(n) == r['descriptions with it'] and f"| {r['word']} | {n} |" in page, 'words on the page: '+r['word'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['address']: strip(source(args.papers/r['file'])) for r in S if not r['address'].startswith('tables/')}
        for r in Q:
            q = clean(r['exact words'])
            need(q in T[r['address']] and q+' zz' not in T[r['address']], 'quotation: '+r['key'])
        for r in C:
            need(r['campus'] in T[next(q['address'] for q in Q if q['key'] == r['quotation'])] and r['grant'] in T[next(q['address'] for q in Q if q['key'] == r['quotation'])], 'campus: '+r['campus'])
        need([tuple(a[k] for k in ('grant', 'receiver', 'approved', 'year', 'address')) for a in A] == database(args.papers), 'the 49 grants of the database')
        for a in A:
            d = description(saved(args.papers, a['address']))
            need(len(d) > 10 and all(int(a[w]) == hits(d, w) for w in RULES), 'words counted again: '+a['grant'])
        print(len(Q), 'quotations found, 49 descriptions counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as old:
            need(old.size == im.size and ImageChops.difference(old.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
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
