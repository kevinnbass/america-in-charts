"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
RULES = {'Republican': (r'\brepublicans?\b', 'Republican, Republicans'), 'conservative': (r'\bconservatives?\b', 'conservative, conservatives'),
         'Democrat': (r'\bdemocrat(?:s|ic)?\b', 'Democrat, Democrats, Democratic'), 'liberal': (r'\bliberals?\b', 'liberal, liberals'),
         'progressive': (r'\bprogressives?\b', 'progressive, progressives'), 'legislator': (r'\blegislators?\b', 'legislator, legislators')}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(s)
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u200b', ''), ('\x07', '')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def squeeze(s):
    """letters and signs without the gaps: the PDF's headlines carry no spaces"""
    return clean(s).replace(' ', '')


def read(p):
    if p.suffix == '.pdf':
        return clean(subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True, text=True, check=True).stdout)
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'), flags=re.S | re.I)
    return clean(re.sub(r'<[^>]+>', '', s))


def article(p):
    """the article alone, without the menu and the list of other pages"""
    s = read(p)
    return s[s.index('Follow National Geographic photographer'):]


def sponsor(line, name):
    return re.search(r'(?:, |Reps\. |and )'+re.escape(name)+r'(?:,| and|$|\b)', line) is not None


def check(args):
    Q, N, F, V, C = [draw_card.table(n) for n in ('quotations', 'the_tour_in_numbers', 'the_five_lawmakers', 'the_votes', 'words_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Climate movie nights to "hold Republican representatives accountable"\n'), 'headline')
    need(len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'ALT')
    W = {r['key']: r['exact words'] for r in Q}
    need(len(W) == len(Q) and all(r['exact words'] in page for r in Q), 'a quotation is not on the page')
    digits = {'9': 'nine', 'over $2 million': '$2M+'}
    for r in N:
        need(r['words of the document'] in W[r['quotation']] and digits.get(r['number'], r['number']) in r['words of the document'], 'number: '+r['what'])
        need(f"| {r['what']} | {r['number']} |" in page, 'number on the page: '+r['what'])
    need(len(F) == 5 and all(r['lawmaker'] in W[r['quotation']] and 'a Republican' in W[r['quotation']] and r['party in the case study'] == 'Republican' for r in F), 'the five lawmakers')
    for r, k in zip(V, ('house1', 'senate', 'house2'), strict=True):
        need(re.findall(r'\d+', W[k]) == [r['yes'], r['no']] and f"| {r['day']} | {r['chamber']} | {r['yes']} | {r['no']} |" in page, 'the votes: '+r['day'])
    for r in C:
        need(f"| {r['word']} | {r['case study, whole']} | {r['article on the company, whole']} |" in page, 'words on the page: '+r['word'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['address']: read(args.papers/r['file']) for r in S if not r['address'].startswith('tables/')}
        B = {a: squeeze(s) for a, s in T.items()}
        for r in Q:
            need(squeeze(r['exact words']) in B[r['address']] and squeeze(r['exact words'])+'zz' not in B[r['address']], 'quotation: '+r['key'])
        need('Exposure Labs' in T['https://en.wikipedia.org/wiki/The_Social_Dilemma'], 'the company')
        case, art = read(args.papers/'coral.pdf'), article(args.papers/'sie.html')
        for r in C:
            rule = RULES[r['word']][0]
            need([len(re.findall(rule, s, re.I)) for s in (case, art)] == [int(r['case study, whole']), int(r['article on the company, whole'])], 'words counted again: '+r['word'])
        bill = read(args.papers/'h3659.html')
        need(set(re.findall(r'Nays-(\d+)', bill)) == {'0'}, 'a vote against')
        line = bill[bill.index('Sponsors:'):bill.index('Document Path')]
        for r in F:
            if r['chamber'] == 'House':
                need(sponsor(line, r['lawmaker'].split()[-1]) == (r['named among the sponsors of the 2019 act'] == 'yes'), 'sponsor: '+r['lawmaker'])
        print(len(Q), 'quotations found, the words counted again.')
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
