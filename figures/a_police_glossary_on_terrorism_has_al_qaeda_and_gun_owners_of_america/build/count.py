"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and counts words and money again."""
import argparse
import csv
import difflib
import hashlib
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'A police book on terrorism: Al Qaeda, and Gun Owners of America'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    """the scan's text layer without the specks at the margin; words broken at a line's end are joined"""
    s = re.sub(r'[■•\u2022]', ' ', s)
    s = re.sub(r'(?m)^\s*(?:II|III|NI|IN|N|U|I|1+)(?:\s{2,}|\s*$)', ' ', s)
    s = re.sub(r'-\s*\n\s*(?=[a-z])', '-', s)
    return re.sub(r'\s+', ' ', s).replace('\u2013', '-')


def check(args):
    Q, N, A = [draw_card.table(n) for n in ('quotations', 'right_and_left_counted', 'awards_to_the_training_program')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    kinds = Counter((r['side'], r['word']) for r in N)
    need(kinds == {('right', 'right-wing'): 16, ('right', 'far right'): 2, ('right', 'extreme right'): 1, ('left', 'leftist'): 6, ('left', 'left-wing'): 2, ('left', 'left wing(s)'): 1}, 'the words counted')
    rows = re.findall(r'(?m)^\| (Right|Left) \| .* \| (\d+) \|$', page)
    need([sum(int(n) for s, n in rows if s == k) for k in ('Right', 'Left')] == [19, 9] and '19 times and a word for the left 9 times' in page and '19 to 9' in alt, 'the words on the page')
    table = re.findall(r'(?m)^\| \[(.+?)\]\((\S+?)#page=(\d+)\) \| (\d+) \| "(.+)" \|$', page)
    have = {(r['entry'].lower(), r['page of the PDF'], r['page of the book'], r['words']) for r in Q}
    need(len(table) == 9 and all((e.lower(), p, b, w) in have for e, _, p, b, w in table), 'a quotation on the page')
    sums = [sum(float(r[k]) for r in A) for k in ('counted since 2009', 'counted without the twins')]
    need([f'${v:,.2f}' for v in sums] == ['$21,501,408.49', '$18,501,408.49'] and all(f'${v:,.2f}' in page for v in sums), 'the money')
    own = {r['award']: float(r['total on the award page']) for r in A}
    need(own['2007MUBXK002'] == 4750000 and '$4,750,000' in page and '$4,750,000' in limits and '$4.75 million' in alt, 'the grant of the book')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        P = args.papers
        raw = (P/'slatt_terms_aclu.txt').read_text(encoding='utf-8', errors='replace').split('\f')
        T = [clean(p) for p in raw]
        web = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', (P/'omb_16614.html').read_text(encoding='utf-8', errors='replace'))))
        for r in Q:
            w = r['words'].replace('\u2013', '-')
            t = T[int(r['page of the PDF'])-1] if r['page of the PDF'] else web
            if w not in t:   # small print: the text layer misreads a few letters
                need(r['entry'] == 'Grant notice', 'not in its document: '+w)
                n = len(w)
                best = max(difflib.SequenceMatcher(None, w, t[i:i+n], autojunk=False).ratio() for i in range(0, max(1, len(t)-n+1), 4))
                need(best > .9, 'not in its document: '+w)
            need(w+'zz' not in t, 'control')
        # counted a second way: every "wing", "leftist", "far right", "extreme right" of the entries, page by page
        S, two = {'right': Counter(), 'left': Counter()}, r'right(?=-| wing)[- ]wing|(?:far|extreme) right(?! wing)'
        for i in range(5, 86):
            S['right'][str(i+1)] = len(re.findall(two, T[i], re.I))
            S['left'][str(i+1)] = len(re.findall(r'left[- ]wing|leftist', T[i], re.I))
        for k in S:
            need(+S[k] == Counter(r['page of the PDF'] for r in N if r['side'] == k), k+', counted again')
        need(sum('left-wing' in T[i] for i in range(5)) == 1 and not any(re.search(two, T[i], re.I) for i in range(5)), 'the introduction')
        books = {k: {int(r['page of the book']) for r in N if r['side'] == k} for k in S}
        index = ' '.join(T[87:105])
        for word, side, pages in (('Right-Wing', 'right', [9, 13, 14, 17, 20, 29, 48, 60, 63, 77, 83, 84, 92]), ('Leftist', 'left', [25, 33, 73, 93]), ('Left-Wing', 'left', [65])):
            need(word+' '+str(pages[0]) in index and set(pages) <= books[side], 'the index, '+word)
        for r in A:
            f = P/('award_ASST_NON_'+r['award']+'_015.json')
            j = json.loads((f if f.exists() else P/'usaspending_2018.json').read_text(encoding='utf-8'))
            need(j['fain'] == r['award'] and j['total_obligation'] == float(r['total on the award page']) and 'TRAINING' in j['description'], r['award'])
        def moves(k):
            return json.loads((P/k).read_text(encoding='utf-8'))['results']
        m = [x for x in moves('tx_ASST_NON_15PBJA22GK01580SLAT_015.json') if x['action_date'] == '2024-09-27']
        need([x['federal_action_obligation'] for x in m] == [2e6, 2e6], 'the twins of 2024')
        m = [x['transaction_obligated_amount'] for x in moves('fund_ASST_NON_15PBJA22GK01580SLAT_015.json') if x['transaction_obligated_amount']]
        need(m == [2e6]*3, 'the accounts of the Justice Department')
        m = [x for x in moves('tx_ASST_NON_2013TRBX0001_015.json') if x['federal_action_obligation'] == 1e6]
        need([x['modification_number'] for x in m] == ['02', '02'], 'the twins of 2015')
        print(len(Q), 'quotations found,', len(N), 'words and', len(A), 'awards counted again.')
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
