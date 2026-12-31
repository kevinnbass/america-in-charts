"""count.py [--check] [--papers FOLDER] : counts the 88 emergencies again, by two rules, holds the numbers against the page, the limits and the card in words, and stops at the first that changed.
With --papers it also looks for every quotation in the saved papers."""
import argparse
import csv
import datetime as D
import hashlib
import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAY = D.date(2026, 12, 3)


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with (ROOT/p).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE if p.endswith('quotations.tsv') else csv.QUOTE_MINIMAL))


def words(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        s = html.unescape(re.sub(r'<[^>]+>', '', p.read_text(encoding='utf-8', errors='replace')))
    return re.sub(r'[^a-z0-9%.]', '', s.lower())


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    t = rows('tables/emergencies.tsv')
    need(len(t) == 92 and [int(r['no']) for r in t] == list(range(1, 93)), 'the register has 92 rows')
    n = dict(on=0, later=0, in_time=0, young=0)
    for r in t:                                                   # from the dates alone, without looking at the mark
        if r['mark'] == 'not a case of its own':
            continue
        s = D.date.fromisoformat(r['declared'])
        year = s.replace(year=s.year+1)
        need(year.isoformat() == r['one_year_later'], 'the year of row '+r['no'])
        end = D.date.fromisoformat(r['ended']) if r['ended'] else None
        k = 'young' if year > DAY else 'on' if end is None else 'later' if end > year else 'in_time'
        n[k] += 1
        need({'on': 'still on', 'later': 'ended later', 'in_time': 'ended within the year', 'young': 'first year not over'}[k] == r['mark'], 'the mark of row '+r['no'])
    need(n == dict(on=47, later=29, in_time=12, young=3), str(n))
    need(n['on']+n['later'] == 76 and sum(n.values())-n['young'] == 88, '76 of 88')
    oldest = min((r for r in t if r['mark'] == 'still on'), key=lambda r: r['declared'])
    need(oldest['declared'] == '1979-11-14', 'the oldest that is still on')
    p = rows('tables/patriot_act_sections.tsv')
    need(len(p) == 16 and sum(r['mark'] == 'became permanent' for r in p) == 14 and sorted(r['section'] for r in p if r['ended'] == '2020-03-15') == ['206', '215'], 'the 16 sections')
    c = rows('tables/other_measures_with_an_end_date.tsv')
    on_time = sum(r['mark'] == 'ended on time' for r in c)
    need((len(c), on_time) == (24, 4), 'the hand-picked list')
    page, limits, alt = ((ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for s in ('76 of them (86 percent) outlived that year. 47 are still on, 29 ended later and 12 ended in time', '## Still on: 47', '## Ended later than the one year: 29', '## Ended within the one year: 12', f'Below are the {len(c)} whose', f'{len(c)-on_time} of these outlived', f'{on_time} ended on time'):
        need(s in page, 'not on the page: '+s)
    need(round(100*76/88) == 86, 'the share')
    for s in ('76 of 88', '47 still on', '29 ended later', '12 ended in time'):
        need(s in alt, 'not in the card in words: '+s)
    need('12 of the 88' in limits and f'only {on_time} of them are printed' in limits, 'the limits')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    Q, S = rows('tables/quotations.tsv'), {r['file']: r for r in rows('sources.tsv')}
    need({r['file'] for r in Q} <= set(S), 'a quotation without its source')
    R = rows('tables/renewal_notices.tsv')
    need([(r['no'], r['declared']) for r in R] == [(r['no'], r['declared']) for r in sorted(t, key=lambda r: int(r['no'])) if r['mark'] == 'still on'], 'a renewal for each of the 47')
    for r in R:                                                   # within the 90 days before an anniversary, and that year isn't over on the day of the register
        d, s = D.date.fromisoformat(r['day']), D.date.fromisoformat(r['declared'])
        y = next(s.replace(year=k) for k in (d.year, d.year+1) if s.replace(year=k) >= d)
        need((y-d).days <= 90 and y.replace(year=y.year+1) > DAY, 'the renewal of row '+r['no'])
    if papers:
        for r in R:
            v, p = r['notice'].split(' FR ')
            need(hashlib.sha256((papers/'notices'/f'{v}_{p}.pdf').read_bytes()).hexdigest() == r['sha256'], 'changed: '+r['notice'])
        T = {}
        for f, r in S.items():
            need(hashlib.sha256((papers/f).read_bytes()).hexdigest() == r['sha256'], 'changed: '+f)
            if any(q['file'] == f for q in Q):
                T[f] = words(papers/f)
        for r in Q:
            need(re.sub(r'[^a-z0-9%.]', '', r['exact_words'].lower()) in T[r['file']], f"not in {r['file']}: {r['exact_words']}")
    print('count: PASS 76 of 88, 47 still on'+(f', {len(Q)} quotations found, {len(S)} papers unchanged' if papers else ''))


if __name__ == '__main__':
    main()
