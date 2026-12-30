"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words and the grant again."""
import argparse
import csv
import hashlib
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    """no spaces, no capitals, one kind of quotation mark, dash and dots"""
    s = unicodedata.normalize('NFKC', s)
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), ('−', '-'), ('–', '-')):
        s = s.replace(a, b)
    return re.sub(r'\s+', '', s).lower()


def grants(path):
    out = []
    root = ET.parse(path).getroot()
    tag = lambda e: e.tag.rsplit('}', 1)[-1]
    for g in root.iter():
        if tag(g) in ('GrantOrContributionPdDurYrGrp', 'GrantOrContriApprvForFutGrp'):
            v = {tag(e): (e.text or '').strip() for e in g.iter()}
            if v.get('BusinessNameLine1Txt') == 'STORY STRATEGY GROUP LLC':
                out.append((tag(g), v['Amt']))
    assets = [e.text for e in root.iter() if tag(e) == 'FMVAssetsEOYAmt'][0]
    return out, assets


def check(args):
    Q, C, G = [draw_card.table(n) for n in ('quotations', 'words_counted', 'the_grant')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# "We\'re adrift from traditional values" is on a slide about "toxic beliefs"\n') and len(alt) <= 1000, 'headline or ALT')
    need([r['exact words'] for r in Q if r['what'].startswith('belief ')] == re.findall(r'^\d\. "(.+)"$', page, re.M)[:5], 'the five beliefs')
    n = {(r['which'], r['word']): int(r['times']) for r in C}
    need(n['the report', 'toxic'] == 3 and n['the earlier report', 'Fox News'] == 1 and n['the earlier report', 'MSNBC'] == 0 and n['the report', 'MoveOn'] == 2 and n['the report', 'Hillary for America'] == 1, 'the words')
    for r in C:
        need(f"| {r['which']} | {r['pages']} | {r['word']} | {r['times']} |" in page, 'the page: '+r['word'])
    need(re.findall(r'^\| "(.+)" \| (above|below) zero \|$', page, re.M) == [(r['exact words'], r['what'].split()[0]) for r in Q if re.fullmatch('(above|below) zero .', r['what'])], 'the five bars')
    q = {r['what']: r['exact words'] for r in Q}
    need(all(q[k] in page for k in ('two videos', 'video on the system', 'the other video', 'democracy', 'why now', 'young man, his answer')), 'the new quotations')
    need([r['dollars'] for r in G] == ['725000', '725000'] and G[1]['assets at the end of the year, dollars'] == '4069471666' and '$725,000' in page and '$4,069,471,666' in page, 'the grant')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['file']: (args.papers/r['file']).read_text(encoding='utf-8') for r in Q}
        for r in Q:
            s = T[r['file']]
            if r['page of the PDF']:
                s = s.split('\f')[int(r['page of the PDF'])-1]
            # a quotation with dots in it is found piece by piece
            for part in r['exact words'].split('…'):
                need(flat(part) in flat(s) and flat(part)+'zz' not in flat(s), 'not on its page: '+part[:60])
        for r in C:
            P = [flat(x) for x in T[r['file']].split('\f')][:-1]
            need(len(P) == int(r['pages']) and sum(x.count(flat(r['word'])) for x in P) == int(r['times']), 'counted again: '+r['word'])
        new, assets = grants(args.papers/'irs_freedom_together_2024.xml')
        old, _ = grants(args.papers/'irs_jpb_2023.xml')
        need(new == [('GrantOrContributionPdDurYrGrp', '725000')] and old == [('GrantOrContriApprvForFutGrp', '725000')] and assets == '4069471666', 'the two tax returns')
        print(len(Q), 'quotations found on their pages,', len(C), 'word counts and the grant counted again.')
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
