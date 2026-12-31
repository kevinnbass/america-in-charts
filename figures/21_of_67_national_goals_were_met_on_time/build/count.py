"""count.py [--papers FOLDER ...] : counts tables/WHOLE.tsv again, holds the numbers of the page, the limits and the card in words against it, and stops at the first that changed."""
import argparse
import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path, nargs='*', default=[])
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    t = rows(ROOT/'tables'/'WHOLE.tsv')
    v = lambda k, party=None: sum(r['verdict'] == k and (party is None or r['party_of_the_president_then'] == party) for r in t)
    judged = [r for r in t if r['verdict'] != 'not judged']
    got = dict(found=len(t), judged=len(judged), met=v('met on time'), late=v('late'), missed=v('missed'), open=v('not judged'),
               d=sum(r['party_of_the_president_then'] == 'D' for r in judged), d_met=v('met on time', 'D'),
               r=sum(r['party_of_the_president_then'] == 'R' for r in judged), r_met=v('met on time', 'R'))
    want = dict(found=80, judged=67, met=21, late=20, missed=26, open=13, d=42, d_met=13, r=25, r_met=8)
    need(got == want, str({k: (got[k], want[k]) for k in want if got[k] != want[k]}))
    need(len({r['no'] for r in t}) == len(t), 'a row stands twice')
    for r in t:
        need(r['exact_words'] and r['address_of_the_words'].startswith('http'), 'no words or address in row '+r['no'])
        need(1961 <= float(r['x_set']) < float(r['x_due']) <= 2026, 'dates of row '+r['no'])
        need((r['verdict'] == 'late') == bool(r['x_reached']), 'year reached in row '+r['no'])
        need(not r['x_reached'] or float(r['x_reached']) > float(r['x_due']), 'late but not after the due day: row '+r['no'])
        need(r['verdict'] == 'not judged' or r['official_measure'] and r['address_of_the_measure'].startswith('http'), 'judged without a paper: row '+r['no'])
    early_and_gone = [r for r in t if r['verdict'] == 'met on time' and 'GONE ON THE DAY' in r['note']]
    need(len(early_and_gone) == 2, 'met early and gone')
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for s in ('21 were met on time, 20 came late and 26 were missed', '31 percent on time', '80 were found', '| Democrat | 42 | 13 | 31% |', '| Republican | 25 | 8 | 32% |'):
        need(s in page, 'not on the page: '+s)
    need([round(100*x) for x in (21/67, 13/42, 8/25, 22/68, 34/80+1e-9, 21/80, 19/67, 21/62, 26/88)] == [31, 31, 32, 32, 43, 26, 28, 34, 30], 'a share')
    for s in ('41 of the 67', '22 of 68 (32 percent)', '34 of 80 (43 percent)', '21 of 80 (26 percent)', '19 of 67 (28 percent)', '21 of 62 (34 percent)', '26 of 88 (30 percent)'):
        need(s in limits, 'not in the limits: '+s)
    for s in ('Of 67 national goals with a date, 21 were met on time', '20 amber', '26 red', '13 more'):
        need(s in alt, 'not in the card in words: '+s)
    for k, n in (('Met on time', 21), ('Came late', 20), ('Missed', 26), ('Not judged', 13)):
        part = page.split(f'## {k}: {n}\n')[1].split('\n## ')[0]
        need(sum(x.startswith('| ') for x in part.splitlines())-2 == n, 'rows on the page: '+k)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    seen = 0
    for r in rows(ROOT/'sources.tsv') if papers else ():
        f = next((d/r['file'] for d in papers if (d/r['file']).is_file()), None)
        need(f, 'no paper '+r['file'])
        need(hashlib.sha256(f.read_bytes()).hexdigest() == r['sha256'], 'changed: '+r['file'])
        seen += 1
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print('count: ok', got, 'papers', seen)


if __name__ == '__main__':
    main()
