"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the grants again and looks up every quotation."""
import argparse
import csv
import gzip
import hashlib
import json
import re
import sys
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


def check(args):
    Q, C, G = [draw_card.table(n) for n in ('quotations', 'what_was_counted', 'the_424_grants')]
    rules = {r['what'].split(':')[0]: (set(r['what'].split('one of: ')[1].split(', ')), int(r['grants'])) for r in C if r['where'] == 'right before'}
    need(len(G) == 424 == len({r['award'] for r in G}) == int(C[1]['grants']), 'the 424 grants')
    for k, (words, n) in rules.items():
        need(sum(k in r['group on the card'].split('; ') for r in G) == n, 'the count: '+k)
    need([r['award'] for r in G if r['group on the card'] == 'Conservatives'] == ['SUK56024CA0015'], 'the one grant')
    need([rules[k][1] for k in ('Conservatives', 'Apolitical people', 'Liberals', 'Progressives', 'The left')] == [1, 1, 0, 0, 0], 'the sides')
    need(Q[0]['sum awarded'] == '$6,618.09' and Q[0]['sum paid in the record'] == '$0.00', 'the sum')
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A US embassy grant to work on "hawkish conservative audiences"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need('> '+Q[0]['exact words'] in page and all(r['address'] in page for r in Q) and page.count('$6,618.09') == 2, 'the quotation on the page')
    shown = [int(v) for v in re.findall(r'^\| .* \| (\d+) \|$', page, re.M)]
    need(sorted(shown) == sorted(n for _, n in rules.values()), 'the list on the page')
    need(f"{int(C[0]['grants']):,}" in page, 'all grants on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {}
        with gzip.open(args.papers/'state_grants.tsv.gz', 'rt', encoding='utf-8', newline='') as f:
            for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
                T.setdefault(r['award'], []).append(r['text'].lower())
        A = {k: ' ## '.join(v) for k, v in T.items() if any(re.search(r'\baudiences?\b', s) for s in v)}
        need(len(T) == int(C[0]['grants']) and set(A) == {r['award'] for r in G}, 'the grants, counted again')
        for k, (words, n) in rules.items():
            rx = re.compile(r'(?<![\w-])(?:'+'|'.join(map(re.escape, words))+r')\W*\s+audiences?\b')
            need(sum(bool(rx.search(s)) for s in A.values()) == n, 'counted again: '+k)
        need([k for k, s in A.items() if re.search(r'\bconservatives?\b', s)] == ['SUK56024CA0015'], 'conservatives, counted again')
        need(not any(re.search(r'\b(liberals?|progressives?|left[- ]wing|leftists?|right[- ]wing|republicans?|democrats?)\b', s) for s in A.values()), 'other sides, counted again')
        J = json.loads((args.papers/'award_SUK56024CA0015.json').read_text(encoding='utf-8'))
        need(J['description'] == Q[0]['exact words'] and J['total_obligation'] == 6618.09 and J['total_account_outlay'] == 0 and J['date_signed'] == Q[0]['day'], 'the record')
        need(J['awarding_agency']['office_agency_name'] == 'U.S. EMBASSY LONDON' and J['place_of_performance']['country_name'] == 'UNITED KINGDOM' and J['recipient']['recipient_name'] == 'MERIDIAN INTERNATIONAL CENTER', 'who and where')
        need(Q[0]['exact words'] in (args.papers/'award_page_rendered.html').read_text(encoding='utf-8'), 'the words on the public page')
        need(Q[1]['exact words'].lower() in A[Q[1]['document'].split()[1]], 'the second quotation')
        print(len(T), 'grants searched again,', len(A), 'with an audience,', len(Q), 'quotations found.')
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
    except (ValueError, KeyError, IndexError) as exc:
        sys.exit('count: FAIL: '+str(exc))
