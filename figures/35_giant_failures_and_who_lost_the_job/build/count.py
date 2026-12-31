"""count.py [--check] [--papers FOLDER] : counts tables/WHOLE.tsv again, holds the numbers of the page, the limits and the card in words against it, and stops at the first that changed. With --papers it checks every saved paper against its checksum."""
import argparse
import csv
import hashlib
import re
from pathlib import Path
LATER = {'23', '37', '38'}  # removed by papers opened after the two readings
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    t = rows(ROOT/'tables'/'WHOLE.tsv')
    n = lambda m, p=None: sum(r['mark'] == m and p in (None, r['president_then']) for r in t)
    got = dict(all=len(t), removed=n('removed'), unclear=n('unclear'), quiet=n('nobody on record'), said=sum(r['said_outright_that_nobody_was_fired'] == 'yes' for r in t), left_out=len(rows(ROOT/'tables'/'LEFT_OUT.tsv')))
    want = dict(all=35, removed=12, unclear=5, quiet=18, said=4, left_out=5)
    need(got == want, f'{got} is not {want}')
    need(len({r['no'] for r in t}) == 35, 'a row stands twice')
    for r in t:
        need(r['mark'] != 'removed' or r['no'] in LATER or r['first_reader'] == 'removed' and r['second_reader'] == 'removed', 'both readers: row '+r['no'])
        need(r['said_outright_that_nobody_was_fired'] == 'no' or r['mark'] == 'nobody on record' and r['deciding_words'] and r['fate_address'], 'said outright: row '+r['no'])
        need(r['mark'] == 'nobody on record' or r['deciding_words'] and r['fate_address'].startswith('http'), 'no paper: row '+r['no'])
        need(all(r[k].startswith('http') for k in ('size_address', 'report_address')) and 2001 <= int(r['year_public']) <= 2024, 'address or year: row '+r['no'])
    page, limits, alt = ((ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for title, m in (('Somebody removed: 12', 'removed'), ('Unclear: 5', 'unclear'), ('No removal on record: 18', 'nobody on record')):
        part = page.split(f'## {title}\n')[1].split('\n## ')[0]
        need(sum(x.startswith('| **') for x in part.splitlines()) == n(m), 'rows on the page: '+title)
    need('it is 17 of 35' in limits and 'it is 11 of 35' in limits and n('removed')+n('unclear') == 17, 'the other counts')
    need(sum(r['moved_to_another_government_post'] == 'yes' and r['mark'] == 'removed' for r in t) == 7 and 'In seven of the 12' in page, 'moved to another post')
    need('In four of the 18' in page and 'For the other 14' in page and 'For 14 of the 18' in limits and 'Four of the gray ones' in alt, 'said outright, in words')
    need(all(r['short_name'] in alt for r in t), 'a failure is missing in the card in words')
    need(all(f"| {r['size_in_words']} ([paper]({r['size_address']}))" in page for r in t), 'a size on the page is not the one in the table')
    need(round(100*6/7200, 2) == 0.08 and round(0.5/(100*6/7200)) == 6, 'the rate')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page):
        need((ROOT/link).is_file(), 'local link '+link)
    s = rows(ROOT/'sources.tsv')
    known = {r['address'] for r in s}
    need(all(r[k] in known for r in t for k in ('size_address', 'report_address', 'fate_address') if r[k]), 'an address without a paper')
    for r in s if a.papers else ():
        f = a.papers/r['file']
        need(f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print('count: ok', got, 'papers', len(s) if a.papers else 'not looked at')


if __name__ == '__main__':
    main()
