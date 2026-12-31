"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts words and payments again."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
from datetime import date
from decimal import Decimal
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
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'")


def web(s):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s)
    return re.sub(r'\s+([.,])', r'\1', flat(html.unescape(re.sub('<[^>]+>', ' ', s))))


def check(args):
    Q, H, P, C = [draw_card.table(n) for n in ('quotations', 'how_304_were_found', 'payments_to_the_company', 'what_was_counted')]
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith('# A federal grant helped pay Fox News viewers to watch CNN\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    Z = {r['what']: r['exact words'] for r in Q}
    need(len(Z) == len(Q) == 34 and all('| "'+r['exact words']+'" |' in page for r in Q), 'the quotations on the page')
    n = [int(r['people']) for r in H]
    words = (Z['the voters'], Z['who answered'].replace(', ', ','), Z['who was asked again'].replace(', ', ','), Z['who agreed'], Z['how many were paid'])
    need(len(n) == 5 and all(f'{k:,}' in w for k, w in zip(n, words)), 'the steps to 304')
    need(all(f"| {r['step']} | {int(r['people']):,} | {r['page of the PDF']} |" in page for r in H), 'the steps on the page')
    inside = [r for r in P if date(2020, 8, 31) <= date.fromisoformat(r['day']) <= date(2020, 9, 25)]
    need([r for r in P if r['in the four weeks of the study'] == 'yes'] == inside and len(inside) == 4 and len(P) == 33, 'the days of the payments')
    a, b = [sum(Decimal(r['dollars']) for r in z) for z in (inside, P)]
    need((a, b) == (Decimal('3776500.84'), Decimal('41373627.28')) and f'${a:,}' in page and f'${b:,}' in page, 'the sums of the payments')
    need(sum(Decimal(r['dollars']) for r in P if r['purpose'] == 'polling') == 35000, 'the polling')
    need((date(2020, 11, 3)-date(2020, 9, 25)).days == 39, '39 days')
    need(all(f"| {r['where']} | {r['word']} | {r['times']} | {r['pages of the PDF']} |" in page for r in C), 'the counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        s = subprocess.run(['pdftotext', str(args.papers/'osf_jrw26.pdf'), '-'], check=True, capture_output=True, text=True).stdout
        study = [flat(p) for p in s.split('\f')][:80]
        award = json.loads((args.papers/'nsf_award_1917993.json').read_text(encoding='utf-8'))['response']['award'][0]
        need(award['fundsObligatedAmt'] == '666276' and award['date'] == '09/05/2019' and award['awardeeName'] == 'Yale University', 'the grant')
        T = {'abstract': web(award['abstractText']), 'report': web(award['projectOutComesReport'])}
        for k, f in (('Yale News', 'yale_news.html'), ('AdExchanger', 'adexchanger_biden.html')):
            T[k] = web((args.papers/f).read_text(encoding='utf-8', errors='replace'))
        for r in Q:
            m = re.fullmatch(r'page (\d+) of the PDF', r['place'])
            t = study[int(m[1])-1] if m else T[next(k for k in T if k in r['document'])]
            w = r['exact words']
            need((w in t or w in re.sub(r'(\w)- (\w)', r'\1\2', t)) and w+'zz' not in t, 'quotation: '+r['what'])
        where = {'the study, 80 pages': study, 'the report on the grant': [T['report']], 'the abstract of the grant': [T['abstract']]}
        for r in C:
            low = r['word'] == 'client'
            need(sum((p.lower() if low else p).count(r['word']) for p in where[r['where']]) == int(r['times']), 'the words, counted again: '+r['word'])
        with (args.papers/'fec_biden_for_president_to_bully_pulpit_2020.tsv').open(encoding='utf-8', newline='') as f:
            raw = sorted((r['transaction_dt'][6:]+'-'+r['transaction_dt'][:2]+'-'+r['transaction_dt'][3:5], Decimal(r['transaction_amt']), r['image_num']) for r in csv.DictReader(f, delimiter='\t'))
        need(raw == sorted((r['day'], Decimal(r['dollars']), r['image number']) for r in P), 'the payments, compared again')
        t = web((args.papers/'nsf_report_your_outcomes.html').read_text(encoding='utf-8', errors='replace'))
        need('Final annual reports. Project outcomes report for the general public.' in t, 'the kinds of reports')
        print(len(Q), 'quotations found, 80 pages and 33 payments counted again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the picture differs: '+name)
    O = draw_card.table('who_was_offered_pay')
    need([int(r['people']) for r in O] == [n[-1], 0] and [r['exact words'] for r in O] == [Z['who was offered the pay'], Z['one direction only']], 'the two bars of the third card')
    need(304+459 == n[-2] and 'n = 304 ' in O[0]['exact words'] and 'n = 459 ' in O[0]['exact words'], 'the two groups')
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([sys.executable, '-IB', str(ROOT/'build/card_v3/draw.py'), t+'/out.png'], check=True)
        im = Image.open(t+'/out.png').convert('RGB')
    for name, w in (('CARD__v3.png', im.width), ('preview390__v3.png', 390), ('preview1000__v3.png', 1000)):
        z = im if w == im.width else im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)
        with Image.open(ROOT/name) as saved:
            need(saved.size == z.size and ImageChops.difference(saved.convert('RGB'), z).getbbox() is None, 'the picture differs: '+name)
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
    except (ValueError, KeyError, StopIteration) as exc:
        sys.exit('count: FAIL — '+str(exc))
