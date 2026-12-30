"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and counts the words again."""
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


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pages(pdf, *how):
    s = subprocess.run(['pdftotext', *how, str(pdf), '-'], check=True, capture_output=True, text=True).stdout
    return [re.sub(' [•o] ', ' ', re.sub(r'\s+', ' ', p).replace('\u2019', "'")) for p in s.split('\f')]


def check(args):
    Q, M, S, N = [draw_card.table(n) for n in ('quotations', 'mailers_per_home', 'what_was_sent', 'words_in_the_whole_report')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Whitmer\'s commission: 1.3 million mailers to "conservative households"\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    Z = {r['what']: r['exact words'] for r in Q}
    need(len(Z) == len(Q) == 23 and all(r['exact words'] in page for r in Q), 'the quotations on the page')
    sb, uw = M
    need(f"{int(sb['mailers']):,} direct mailers sent to {int(sb['homes']):,} {sb['whom, in the words of the report']}" in Z['sent: mail'], 'the mailers of the conservative homes')
    need(f"{int(uw['mailers']):,} direct mailers were sent to {int(uw['homes']):,} households" == Z['United Ways: mail'], 'the mailers of the United Ways')
    for r in M:
        need(f"{int(r['mailers'])/int(r['homes']):.2f}" == r['mailers per home'], 'mailers per home: '+r['campaign'])
        need(f"| {int(r['mailers']):,} | {int(r['homes']):,} | {r['mailers per home']} |" in page, 'the campaign on the page: '+r['campaign'])
    sent = ' '.join(v for k, v in Z.items() if k.startswith('sent: '))
    for r in S:
        need(re.search(r'(?<![\d,])'+re.escape(r['number in the report'])+r'(?![\d,])', sent) and f"| {r['what']} | {r['number in the report']} |" in page, 'what was sent: '+r['what'])
    for r in N:
        need(f"| {r['letters']} | {r['times']} | {r['pages of the file']} |" in page, 'the count on the page: '+r['letters'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        ways = [pages(args.papers/'mi_pmc_report.pdf', *how)[:222] for how in ((), ('-layout',))]
        need(all(len(p) == 222 for p in ways), '222 pages')
        for r in Q:
            on = [p[int(r['page of the file'])-1] for p in ways]
            need(any(r['exact words'] in p for p in on) and not any(r['exact words']+'zz' in p for p in on), 'quotation: '+r['what'])
        for r in N:
            for p in ways:
                hits = [(i, len(re.findall(r['letters'], s, re.I))) for i, s in enumerate(p, 1)]
                need(sum(n for _, n in hits) == int(r['times']) and (', '.join(str(i) for i, n in hits if n) or '-') == r['pages of the file'], 'the words, counted again: '+r['letters'])
        need('at risk for a resurgence of COVID-19 due to low vaccination rates' in ways[0][33] and '6,748,106 peer-to-peer text messages' in ways[0][35], 'the points against')
        w = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', (args.papers/'wiki_calley.html').read_text(encoding='utf-8'))))
        need(all(s in w for s in ('63rd Lieutenant Governor of Michigan In office January 1, 2011 – January 1, 2019', 'president of the Small Business Association of Michigan', 'Party Republican')), 'the president of the association')
        print(len(Q), 'quotations found, 222 pages counted again in two ways.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the picture differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, 'manifest: '+k)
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
