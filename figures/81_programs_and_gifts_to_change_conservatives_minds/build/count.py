"""count.py [--papers FOLDER] : counts tables/WHOLE.tsv again, holds every number of the page and the card against it, and stops at the first that changed."""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GIFT = 'gift on a tax return'


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    t = rows(ROOT/'tables'/'WHOLE.tsv')
    c = {k: [r for r in t if r['counted_as'] == k] for k in ('for', 'left', 'unclear', 'against', 'same gift')}
    right = [r for r in c['for'] if r['kind_of_payer'] == GIFT]
    left = [r for r in c['left'] if r['kind_of_payer'] == GIFT]
    usd = lambda x: round(sum(float(r['dollars']) for r in x))
    payers = lambda x: len({r['payer_in_the_count'] for r in x})
    got = dict(rows=len(t), counted=len(c['for']), programs=len(c['for'])-len(right), gifts_right=len(right), gifts_left=len(left), payers=payers(c['for']),
               givers_right=payers(right), givers_left=payers(left), dollars_right=usd(right), dollars_left=usd(left), left_in_all=len(c['left']),
               unclear=len(c['unclear']), against=len(c['against']), same_gift=len(c['same gift']),
               federal=payers([r for r in c['for'] if r['kind_of_payer'] == 'federal']), states=payers([r for r in c['for'] if r['kind_of_payer'] == 'state']))
    want = dict(rows=211, counted=81, programs=30, gifts_right=51, gifts_left=24, payers=50, givers_right=23, givers_left=13, dollars_right=7178900, dollars_left=8273600,
                left_in_all=25, unclear=84, against=11, same_gift=10, federal=5, states=2)
    need(got == want, str({k: (got[k], want[k]) for k in want if got[k] != want[k]}))
    need(len({r['no'] for r in t}) == len(t), 'a row stands twice')
    for r in right+left:                                       # both readings carry each counted gift, except the ones that the first search missed
        s = 'right' if r['counted_as'] == 'for' else 'left'
        need(r['second_reader'] == s and r['first_reader'] in (s, 'not in the first list') and r['what_the_dollars_are'] == 'paid', 'reading of row '+r['no'])
    need(sum(r['first_reader'] == 'not in the first list' for r in right+left) == 15, 'the fifteen added gifts')
    more = [r for r in c['unclear'] if r['first_reader'] == 'not in the first list' and r['second_reader'] == 'right']
    need((len(more), usd(more)) == (13, 390500) and (len(right)+13, usd(right)+390500) == (64, 7569400), 'the gifts for the right with one reader')
    walton = [r for r in left if r['who_did_it'] == 'Education Reform Now Inc']
    need((len(walton), usd(walton), usd(left)-usd(walton)) == (2, 6900000, 1373600), 'the two gifts to Education Reform Now')
    evan = [r for r in right if not re.search('conservative|republican|right', r['exact_words_that_decide'], re.I)]
    need((len(evan), usd(evan)) == (13, 1515500), 'the gifts that name only evangelicals')
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    limits = (ROOT/'LIMITS.md').read_text(encoding='utf-8')
    alt = (ROOT/'ALT.txt').read_text(encoding='utf-8')
    for s in ('81 programs and gifts', '50 payers', '51 gifts', '$7,178,900', '$8,273,600', '$6,900,000', '$7,569,400', '24 gifts from 13 givers', '| 211 |', '| 84 |', '| 25 |', '| 11 |', '| 10 |'):
        need(s in page, 'not on the page: '+s)
    for s in ('$7,569,400', '$8,273,600', '$1,373,600', '$1,515,500'):
        need(s in limits, 'not in the limits: '+s)
    need('81 programs and gifts aimed at the right, 7 from governments' in alt and '23 squares' in alt and '51 squares' in alt and '$6.9 million' in alt, 'the card in words')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for r in rows(ROOT/'sources.tsv'):
        f = ROOT/'tables'/r['file'] if r['address'].startswith('tables/') else papers/r['file'] if papers else None
        if f:
            need(hashlib.sha256(f.read_bytes()).hexdigest() == r['sha256'], 'changed: '+r['file'])
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'changed: '+f)
    print('count: PASS', got)


sys.dont_write_bytecode = True
main()
