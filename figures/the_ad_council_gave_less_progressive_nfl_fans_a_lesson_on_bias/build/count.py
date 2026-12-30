"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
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
TITLE = 'The Ad Council gave "less progressive" NFL fans a lesson on bias'
RULES = {'conservative': ({'conservative', 'conservatives'}, 'the whole words conservative, conservatives'),
         'progressive': ({'progressive', 'progressives'}, 'the whole words progressive, progressives'),
         'forcing, forced': ({'forcing', 'forced', 'force', 'forces'}, 'the whole words force, forces, forced, forcing'),
         'bias': ({'bias', 'biases', 'biased', 'unbiased'}, 'the whole words bias, biases, biased, unbiased'),
         'inclusion, inclusive': ({'inclusion', 'inclusive'}, 'the whole words inclusion, inclusive')}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    """the words of a saved page, without its tags"""
    s = re.sub(r'<(script|style|noscript)\b.*?</\1>', ' ', s, flags=re.S | re.I)
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\u2019', "'")
    return re.sub(r' ([,.;:)])', r'\1', re.sub(r'\s+', ' ', s))


def told(kind, s):
    """only the release itself (p), or the entry's own three parts (s, t)"""
    a, z = ('Feb. 14, 2017 /PRNewswire/', ' SOURCE ') if kind == 'p' else (' Objectives Most Americans', 'site visits were new visitors')
    need(s.count(a) == 1, 'start of the document')
    i = s.index(a)
    return s[i:s.index(z, i)]


def words(s, n):
    return sum(w in RULES[n][0] for w in re.findall(r'[a-z]+', s.lower()))


def check(args):
    Q, C = [draw_card.table(n) for n in ('quotations', 'what_was_counted')]
    need(len(Q) == len({r['what'] for r in Q}) == 27 and [r['words'] for r in C] == list(RULES), 'rows')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n\n![') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['who wrote it']} | \"{r['exact words']}\" | [{r['document']}]({r['address']}), {r['place']} | {r['day written or opened']} |" in page for r in Q), 'the quotations on the page')
    need(all('| '+' | '.join(r.values())+' |' in page for r in C), 'the counts on the page')
    need(set(re.findall(r'\d+,\d{3}', page+limits+alt)) == {'60,000'}, 'a number in words')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    files = {r['document']: r['file'] for r in S}
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {d: clean((args.papers/f).read_text(encoding='utf-8')) for d, f in files.items() if not d.startswith('Table, ')}
        for r in Q:
            s = T[r['document']]
            need(r['exact words'] in s and r['exact words']+'zz' not in s, 'quotation: '+r['exact words'][:60])
        cols = [k for k in C[0] if k not in ('words', 'rule')]
        for col, mark in zip(cols, ('Ad Council, press', 'Shorty Social Good', 'Shorty Awards, 10th')):
            d = next(x for x in T if x.startswith(mark))
            s = told('p' if 'press' in mark else 's', T[d])
            for r in C:
                n = len(re.findall(r'\b(?:'+'|'.join(RULES[r['words']][0])+r')\b', s, re.I))
                need(str(n) == r[col] == str(words(s, r['words'])), f"counted again: {r['words']}, {col}: {n}")
        print(len(Q), 'quotations found,', len(C), 'groups of words counted again in three documents.')
    for link in re.findall(r'\]\((?!<?https?:)([^)#]+)[^)]*\)', page+limits):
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
