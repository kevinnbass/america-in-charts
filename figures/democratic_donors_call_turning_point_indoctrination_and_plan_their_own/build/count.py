"""Checks the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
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
def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def bare(s):
    """the letters without tags and spaces, straight quotation marks"""
    s = html.unescape(re.sub('<[^>]+>', ' ', s)).translate(str.maketrans('\u2019\u2018\u201c\u201d', "''\"\""))
    return re.sub(r'\s+', '', s)


def cut(s, start, end):
    s = re.sub(r'\s+', ' ', s)
    return s[s.index(start):s.index(end)].lower()


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'money', 'what_was_counted')]
    usd = {r['what']: float(r['dollars'].strip('$').replace(',', '')) for r in G}
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Democratic donors call Turning Point indoctrination and plan their own\n') and len(alt) < 1000, 'headline or ALT')
    lines = page.splitlines()
    for r in Q:
        need(any(f"| {r['exact words']} | {r['day of the document']} |" in x and r['address'] in x for x in lines), 'quotation on the page: '+r['what'])
    for r in G:
        need(any(f"| {r['who got it']} | {r['when']} | {r['dollars']} |" in x and r['address'] in x for x in lines), 'money on the page: '+r['what'])
    need(all(f"| {r['what']} | {r['in the plan']} | {r['in the memo']} | {r['rule']} |" in lines for r in C), 'the counts on the page')
    need(usd['gift 3']+usd['gift 4'] == 650000 and 'gifts together: $650,000.' in page, 'the two gifts together')
    need(f"{usd['PAC, 2024 election']/1e6:.1f}" == '52.9' and f"{usd['PAC, since then']/1e6:.0f}" == '24' and 'The $52.9 million and the $24 million' in page, 'the PAC')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        read = lambda n: (args.papers/n).read_text(encoding='utf-8-sig')
        T = {'Plan to win the media war': 'mvp_media', '7 big questions for Democratic & progressive donors': 'mvp_seven'}
        web = {k: bare(read(v+'.html')) for k, v in T.items()}
        for r in Q:
            w = bare(r['exact words'])
            need(w in web[r['document']] and w+'zz' not in web[r['document']], 'quotation: '+r['exact words'][:60])
        need(all(bare(w) in web['Plan to win the media war'] for w in ('Updated November 19, 2025', 'EIN: 37-1697474', 'This is a joint website of Movement Voter Project and Movement Voter PAC.')), 'the head and foot of the plan')
        need(all(bare(w) in web['7 big questions for Democratic & progressive donors'] for w in ('DATE: April 25, 2025', 'Turning Point USA has a baseline budget of $100M in non-election years', 'PragerU , has a $72 million budget')), 'the memo')
        fec = [x.split('|') for x in read('fec_C00728360_totals.txt').splitlines() if x.startswith('C00728360|')]
        need([(x[5], x[26]) for x in fec] == [(f"{usd['PAC, 2024 election']:.2f}", '12/31/2024'), (f"{usd['PAC, since then']:.2f}", '11/23/2026')], 'the PAC in the rows of the FEC')
        for r in G[2:]:
            x = read(re.search(r'file (\d+)', r['document'])[1]+'_public.xml')
            hit = [b for b in re.findall('<RecipientTable>.*?</RecipientTable>', x, re.S) if re.search('<BusinessNameLine1Txt>'+re.escape(r['who got it'])+'<', b, re.I)]
            need(len(hit) == 1 and f"<CashGrantAmt>{usd[r['what']]:.0f}<" in hit[0] and r['what for, in the words of the document'] in hit[0] and f"<TaxYr>{r['when']}<" in x, 'gift: '+r['what'])
            need(('<EIN>371697474<' if r['who paid'].startswith('Movement') else '<EIN>522028955<') in x, 'who paid: '+r['what'])
        texts = cut(read('mvp_media.txt'), 'Updated November 19, 2025', 'Stay connected'), cut(read('mvp_seven.txt'), 'Dear friends and allies', 'Want posts emailed')
        for r in C[1:]:
            need([len(re.findall(re.escape(r['what'].lower()), x)) for x in texts] == [int(r['in the plan']), int(r['in the memo'])], 'counted again: '+r['what'])
        need([len(x.split()) for x in texts] == [int(C[0]['in the plan']), int(C[0]['in the memo'])], 'words in the documents')
        print(len(Q), 'quotations found,', len(G), 'sums found,', len(C)-1, 'words counted again.')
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
        sys.exit('count: FAIL: '+str(exc))
