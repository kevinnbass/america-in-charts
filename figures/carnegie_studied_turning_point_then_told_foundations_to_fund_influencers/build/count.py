"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts everything again (needs pdftotext, from poppler)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'Carnegie studied Turning Point, then told foundations to fund influencers'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\xa0', ' ')).strip()


def web(p):
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    return flat(html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)</(p|h\d|li|div)>|<br[^>]*>', ' ', s))))


def pdf_pages(p):
    s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout
    return [flat(re.sub(r'(\w)[-\u00ad]\s*\n\s*(?=[a-z])', r'\1', k)) for k in s.split('\f')]


def grants(p):
    """every gift row that the return lists as paid in the year: name, purpose, dollars"""
    out = []
    for g in ET.parse(p).getroot().iter():
        if g.tag.endswith('}GrantOrContributionPdDurYrGrp'):
            v = {k.tag.split('}')[1]: (k.text or '').strip() for k in g.iter()}
            out.append((v.get('BusinessNameLine1Txt', ''), v.get('GrantOrContributionPurposeTxt', ''), int(v['Amt'])))
    return out


def recount(papers):
    P = pdf_pages(papers/'carnegie_guide.pdf')
    whole = ' '.join(P)
    a = whole.index('Tip 3. Support Creators')
    tip = whole[a:whole.index('Tip 4. Help Grantees', a)]
    G = grants(papers/'ford_990pf_2025.xml')
    C = [g for g in G if g[0] == 'CARNEGIE ENDOWMENT FOR INTERNATIONAL PEACE']
    M = [g for g in C if 'NEW MEDIA PILOT PROGRAM' in g[1]]

    def n(rx, s=whole):
        return len(re.findall(rx, s, re.I))
    g, f = "Carnegie's guide, all pages of the PDF with its notes", "Ford's return for 2025, gifts listed as paid in the year"
    return [
        (g, 'Turning Point or TPUSA', n(r'Turning Point|TPUSA'), 'every time one of the two names is printed'),
        (g, 'Mamdani', n(r'Mamdani'), 'every time the name is printed'),
        (g, 'Haidt', n(r'Haidt'), 'every time the name is printed'),
        (g, 'influencer or influencers', n(r'\binfluencers?\b'), 'the whole word, small or capital letters'),
        (g, 'disclosure and its forms', n(r'\bdisclos\w*'), 'every word that begins with disclos'),
        ('The guide, tip 3 for philanthropists', 'disclosure and transparency', n(r'\b(disclos|transparen)\w*', tip), 'from the heading of tip 3 to the heading of tip 4'),
        ('The guide, tip 3 for philanthropists', 'creator or creators, the control', n(r'\bcreators?\b', tip), 'the same passage, to show that the search finds words in it'),
        (g, 'case studies', sum('Case Study:' in k for k in P[5:]), 'pages after the contents with a heading Case Study'),
        (f, 'gift rows', len(G), 'one row a gift'),
        (f, 'gift rows to the Carnegie Endowment', len(C), 'the name exactly as CARNEGIE ENDOWMENT FOR INTERNATIONAL PEACE'),
        (f, 'dollars to the Carnegie Endowment', sum(g[2] for g in C), 'the sum of those rows'),
        (f, 'dollars for the new media pilot program', sum(g[2] for g in M), 'the one row with NEW MEDIA PILOT PROGRAM in its purpose'),
    ], P, C


def check(args):
    Q, N, F = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'ford_to_carnegie_2025')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and len(alt) < 1000, 'headline or ALT')
    need(all(r['exact words'] in page for r in Q), 'a quotation is missing on the page')
    need(all(f"| {r['what']} | {int(r['number']):,} |" in page for r in N), 'a number on the page')
    v = {r['what']: int(r['number']) for r in N}
    need(sum(int(r['dollars']) for r in F) == v['dollars to the Carnegie Endowment'] and len(F) == v['gift rows to the Carnegie Endowment'], "Ford's sum")
    need([int(r['dollars']) for r in F if 'NEW MEDIA PILOT PROGRAM' in r['purpose']] == [v['dollars for the new media pilot program']] and f"${v['dollars for the new media pilot program']:,}" in page, 'the new media grant')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        rows, P, C = recount(args.papers)
        need([(r['where'], r['what'], int(r['number']), r['rule']) for r in N] == rows, 'counted again')
        need([(r['purpose'], int(r['dollars'])) for r in F] == [(g[1], g[2]) for g in C], "Ford's rows, read again")
        T = {'carnegie_newmedia.html': web(args.papers/'carnegie_newmedia.html'), 'carnegie_2025.html': web(args.papers/'carnegie_2025.html'),
             'ford_990pf_2025.xml': ' '.join(g[0]+' '+g[1] for g in grants(args.papers/'ford_990pf_2025.xml'))}
        for r in Q:
            s = r['exact words']
            need(s in T[r['file']] and s+'zz' not in T[r['file']], 'not in the document: '+s[:60])
            if r['PDF page']:
                need(s in P[int(r['PDF page'])-1], f"not on PDF page {r['PDF page']}: "+s[:60])
        print(len(Q), 'quotations found,', len(N), 'counts made again.')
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
        sys.exit('count: FAIL — '+str(exc))
