"""count.py --check [--papers FOLDER] : counts the projects, days and sums again, compares page and card, fails on any change."""
import argparse, csv, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
BIDEN, END = '2021-01-20', '2025-01-20'


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/'tables'/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return ' '.join(s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split())


a = argparse.ArgumentParser()
a.add_argument('--check', action='store_true')
a.add_argument('--papers', type=Path)
o = a.parse_args()
P, S, W = rows('the_35_projects.tsv'), rows('seven_contracts_outside_the_35.tsv'), rows('WHOLE.tsv')
need(len(W) == 1164 and len({r['award'] for r in W}) == 1164, 'awards')
c = Counter(r['first_reader'] for r in W)
need(c == {'abroad': 671, 'only names the word': 341, 'about it, unclear or no country': 89, 'about it and names Americans': 41, 'not about speech': 19, 'about it, a home agency, names no public': 3}, str(c))
Y = 'about it and names Americans'
both = {r['award']: r['first_day'] for r in W if r['first_reader'] == r['second_reader'] == Y}
need(both.keys() == {r['award'] for r in W if r['in_the_35'] == 'yes'}, 'marks of both readers')
need(sum(r['second_reader'] == Y for r in W) == 49, 'second reader')
parts = [x for r in P for x in r['award'].split(' + ')]
need(len(P) == 35 and len(parts) == 37 and set(parts) == set(both), 'projects')
for r in P:
    need(r['first_day'] == min(both[x] for x in r['award'].split(' + ')), 'first day '+r['award'])
under = sum(BIDEN <= r['first_day'] < END for r in P)
need(under == 33 and sum(r['first_day'] < BIDEN for r in P) == 2, 'days')
ob, paid = (sum(int(r[k]) for r in P) for k in ('obligated_usd', 'paid_usd'))
need((ob, paid) == (43929808, 34321087), f'sums {ob} {paid}')
need(sorted(r['award'] for r in W if r['second_reader'] == Y != r['first_reader'] and r['first_day'] < BIDEN) == ['1943370', '2026631', '2028012'], 'second reader, before 2021')
about = [r for r in W if r['first_reader'].startswith('about it')]
need(len(about) == 133 and sum(r['first_day'] < BIDEN for r in about) == 34, 'wider pile')
need(len(S) == 7 and not {r['award'] for r in S} & set(both), 'the seven contracts')
page = (ROOT/'README.md').read_text(encoding='utf-8')
for r in P+S:
    need(r['award'] in page and f"${int(r['obligated_usd']):,}" in page, 'page '+r['award'])
need(f'${ob:,}' in page and f'${paid:,}' in page, 'sums on the page')
if o.papers:
    for r in P+S:
        d = [json.loads((o.papers/'awards'/(x+'.json')).read_text()) for x in r['award'].split(' + ')]
        need(round(sum(x['total_obligation'] or 0 for x in d)) == int(r['obligated_usd']), 'register sum '+r['award'])
        need(round(sum(x.get('total_account_outlay') or 0 for x in d)) == int(r['paid_usd']), 'register paid '+r['award'])
        need(min(x['period_of_performance']['start_date'] for x in d) == r['first_day'], 'register day '+r['award'])
    for f, q in (('hjc_wh_report.txt', ('they called on us to delete the meme', "it shouldn't be removed as it's humorous/satirical and arguably true", 'is often-true content', 'significant incursion into traditional boundaries of free expression in the US')), ('dhs_oig_22_58.txt', ('malinformation is based on fact but used out of context to mislead, harm, or manipulate', 'does not yet have a unified strategy')), ('murthy_scotus.txt', ('we express no view as to whether', 'two States and five individual', 'We begin\u2014and end\u2014with standing', 'remand the case for further proceedings', 'would never accept something like this')), ('consent_decree_2026.txt', ('admission regarding any issues of law or fact', 'shall be limited to the Plaintiffs'))):
        t = plain((o.papers/f).read_text(encoding='utf-8', errors='replace'))
        for s in q:
            need(plain(s) in t, f+': '+s)
    for r in csv.DictReader((ROOT/'sources.tsv').open(encoding='utf-8', newline=''), delimiter='\t'):
        need(digest(o.papers/r['file']) == r['sha256'], 'paper '+r['file'])
    print('Sums, days and quotations stand in the papers.')
for link in re.findall(r'\]\((?!https:)([^)#]+)\)', page):
    need((ROOT/link).is_file(), 'link '+link)
import draw_card
for n, im in draw_card.pictures():
    with Image.open(ROOT/n) as s:
        need(s.size == im.size and ImageChops.difference(s.convert('RGB'), im).getbbox() is None, 'picture '+n)
for l in (ROOT/'MANIFEST.sha256').read_text().splitlines():
    h, n = l.split('  ', 1)
    need(digest(ROOT/n) == h, 'manifest '+n)
print(f'1,164 awards; 35 projects that both readers had, {under} begun under Biden, 2 before; ${ob:,} obligated, ${paid:,} paid.')
print('count: PASS')
