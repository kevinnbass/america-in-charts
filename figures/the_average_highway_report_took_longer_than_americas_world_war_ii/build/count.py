"""Recounts the page from its tables and holds README, LIMITS, ALT and the card's words against it. Success ends with count: PASS.
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER   (also reads CEQ's own table, with openpyxl, and looks up the quotations; PDFs need pdftotext)
python3 -IB build/count.py --manifest   (writes MANIFEST.sha256 anew)"""
import argparse, csv, hashlib, html, re, statistics, subprocess
from datetime import date
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
WAR = (date(1945, 9, 2)-date(1941, 12, 7)).days
NOROAD = 'Convention Center|Cross Harbor|Sammamish Master|Portageville|75th Street Corridor|River Valley Intermodal'
TIER = r'\btier\b|programmatic'
UPDATE = 'updated information|revised to update|extending the planning|study'


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL, '+what)


def table(n):
    with (ROOT/'tables'/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def row(n, q):
    d = [r['d'] for r in q]
    return f"| {n} | {len(d):,} | {statistics.mean(d)/365:.1f} | {statistics.median(d)/365:.1f} | {sum(x <= 365 for x in d)} | {sum(x > WAR for x in d)} |"


def plain(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def text(p):
    if p.suffix == '.pdf':
        return subprocess.run(['pdftotext', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    return html.unescape(re.sub(r'<[^>]+>', ' ', p.read_text(encoding='utf-8', errors='replace')))


def count(papers):
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    R = table('statements.tsv')
    for r in R:
        r['d'] = (date.fromisoformat(r['final_statement'])-date.fromisoformat(r['first_notice'])).days
        need(r['d'] == int(r['days']) and f"{r['d']/365:.2f}" == r['years'], 'days of '+r['title'][:50])
        need('2010-01-01' <= r['final_statement'] <= '2024-12-31', 'a day outside 2010 to 2024')
    F = [r for r in R if r['agency'] == 'FHWA']
    by = lambda a: [r for r in R if r['agency'] == a]
    yr = lambda a, b, Q: [r for r in Q if a <= int(r['final_statement'][:4]) <= b]
    out = lambda p: [r for r in F if not re.search(p, r['title'], re.I)]
    hw = sorted(F, key=lambda r: r['d'])
    one, seen = [], set()
    for r in hw:
        if (r['first_notice'], r['state']) not in seen:
            seen.add((r['first_notice'], r['state']))
            one.append(r)
    lines = [row('All', R), row('Highway Administration', F), row('Forest Service', by('USFS')), row('Bureau of Land Management', by('BLM')),
             row('Army Corps of Engineers', by('USACE')), row('National Park Service', by('NPS')), row('Energy Regulatory Commission', by('FERC')),
             row('Nuclear Regulatory Commission', by('NRC'))]
    for a, b, n in ((2010, 2016, 'Obama'), (2017, 2020, 'Trump'), (2021, 2024, 'Biden')):
        lines += [row(f'{a} to {b} ({n})', yr(a, b, R)), row(f'Highways, {a} to {b} ({n})', yr(a, b, F))]
    lines += [row('All 160', F), row('Without six that are no roads', out(NOROAD)), row('Without first and second stages ("tiers")', out(TIER)),
              row('Without updates and studies', out(UPDATE)), row('Without all of these', out(NOROAD+'|'+TIER+'|'+UPDATE)),
              row('Several reports from one notice counted once, the fastest', one), row('Without the two longest', hw[:-2])]
    for s in lines:
        print(s)
        need(s in page, 'the page lacks: '+s)
    mean = statistics.mean(r['d'] for r in F)/365
    need((len(R), len(F), WAR, sum(r['d'] <= 365 for r in R), sum(r['d'] <= WAR for r in F)) == (1903, 160, 1365, 118, 39), 'the main numbers')
    need(f'{WAR/365:.1f}' == '3.7' and f'{mean:.1f}' == '6.9', 'the two numbers of the title')
    need(date.fromordinal(date(1941, 12, 7).toordinal()+round(mean*365)).strftime('%Y-%m') == '1948-10', 'October 1948')
    for y, m in ((2019, '3.6'), (2024, '2.2')):
        need(f"{statistics.median(r['d'] for r in yr(y, y, R))/365:.1f}" == m, f'median of {y}')
    need(len(F)-len(out(NOROAD)) == 6 and len(F)-len(out(TIER)) == 20 and len(F)-len(out(UPDATE.replace('|study', ''))) == 5, 'odd reports')
    h = next(r for r in F if 'Havelock' in r['title'])
    need((h['first_notice'], h['final_statement'], h['years'], hw[-1]['years']) == ('1992-10-08', '2015-12-11', '23.19', '23.24'), 'Havelock')
    need(sum(r['d'] < WAR for r in F) == 38 and '38 less, one the same 1,365 days' in page, '38 faster and one the same')
    X4 = [r['d'] for r in R if r['agency'] in ('USACE', 'BLM') and re.search('I-12 to Bush|Hampstead Bypass|US-275|Northern Corridor - Highway', r['title'])]
    need(len(X4) == 4 and f"{(sum(r['d'] for r in F)+sum(X4))/164/365:.1f}" == '6.8', 'four roads of other agencies')
    need(sum(date.fromisoformat(r['first_notice']).weekday() > 4 for r in F) == 3, 'three weekend dates')
    need(next(r for r in F if 'Tappan' in r['title'])['years'] == '0.81', 'Tappan Zee')
    for r in F:
        need(f"| {r['years']} | {r['state']} | {r['first_notice']} | {r['final_statement']} |" in page, 'the page lacks a highway: '+r['title'][:50])
    start = lambda r: '2009-01-20' if r['final_statement'] < '2017' else '2017-01-20' if r['final_statement'] < '2021' else '2021-01-20'
    need(f"{sum(r['first_notice'] < start(r) for r in F)} of the 160 had been started before" in limits, 'started before')
    P, S = table('permit_against_building.tsv'), {}
    for r in P:
        S.setdefault(r['list'], [0, 0, 0])[('for', 'against', 'unclear').index(r['permit_longer_than_building'])] += 1
    for k, v in S.items():
        need(f'| {k} | {v[0]} | {v[1]} | {v[2]} |' in page, 'list '+k)
    t = [sum(v[i] for v in S.values()) for i in range(3)]
    print('permit against building:', len(P), 'cases, for', t[0], 'against', t[1], 'undecided', t[2])
    need(t == [4, 11, 18], 'the six lists')
    L = table('seven_power_lines.tsv')
    need(len(L) == 7 and sum(r['finished'] == 'yes' for r in L) == 3, 'three of seven lines')
    need('1,743 by all other agencies' in alt and '39 of the 160' in alt, 'ALT.txt')
    src = {r['source']: r for r in table('../sources.tsv')}
    for r in src.values():
        need(re.fullmatch('[0-9a-f]{64}', r['sha256_of_the_saved_copy']), 'a source without checksum')
    for r in L:
        for s in r['source'].split('; '):
            need(s in src, 'unknown source '+s)
    if papers:
        Q = {'forty': ['even large complex energy projects would require only about 12 months for the completion of the entire EIS process', 'some proposals should be given more time'],
             'forty_withdrawn': ['This guidance has been withdrawn'],
             'court': ['caused litigation-averse agencies to take ever more time and to prepare ever longer EISs for future projects', 'Some courts have strayed'],
             'ceq_length': ['for final EISs, the average document length was 661 pages', '447'],
             'ceq_2025': ['agencies completed 118 EISs in 1 year or less', 'the median time from NOI to final EIS was 2.2 years', 'the median time was 3.6 years', 'approximately 99%'],
             'law': ['Approved January 1, 1970'],
             'law2026': ['is filed not later than 150 days after', 'shall not exceed 180 days', 'without vacatur or issuance of an injunction', 'Not later than 45 days after the date on which the lead agency publishes an environmental impact statement', 'be carried out, including during the time prescribed'],
             'law2026_signed': ['On Thursday, December 3, 2026, the President signed into law'], 'law2026_votes': ['249 to 176', '62 to 33'],
             'havelock': ['fully opened to traffic on Dec. 19, 2025', 'approximately 10 miles'], 'seven_lines': ['accelerate the permitting and construction of seven proposed electric transmission lines'],
             'sunzia_2023': ['Management Plan Amendment on May 16, 2023'], 'sunzia_start': ['September 1, 2023', 'groundbreaking of the SunZia Transmission Project'],
             'sunzia_senate': ['June 18, 2026', 'Going Fully Online'], 'tappan_2011': ['Rescinded Notice of Intent', 'December 23, 2002', 'approximately 30 miles of Interstate 287'],
             'sr_tdworld': ['transmission line on May 11'], 'hrlc_tdworld': ['fully energized on Sept. 16'], 'b2h_oregon': ['scheduled to finish before the end of 2027'],
             'twe_wecc26': ['planned to be placed in service in 2031'], 'pacificorp_wecc26': ['2036 (earliest)'], 'cascade_gt': ['has scrapped the 210 mile'],
             'havelock_report': ['Corridor Selection Committee', 'August 27, 1998', 'FHWA determines a DEIS is appropriate NEPA documentation on December 8'], 'havelock_decision': ['endorsed the selection of Alternative 3 as the Preferred Alternative', 'the Selected Alternative'],
             'havelock_suit': ['on December 16, 2016, the Federal Highway Administration', 'on December 29, 2016, Plaintiff filed suit'], 'sunzia_timeline': ['dismissed the application and allowed SunZia to resubmit', 'In December 2020, SunZia amended its application'],
             'war_end': ['September 2, 1945'], 'war_start': ['December 7, 1941'], 'missed2026': ['December 2, 2026']}
        n = 0
        for s, qs in Q.items():
            f = next(papers.glob(s+'.*'))
            need(hashlib.sha256(f.read_bytes()).hexdigest() == src[s]['sha256_of_the_saved_copy'], 'another copy of '+s)
            t = plain(text(f))
            for q in qs:
                need(plain(q) in t, f'{s} lacks: {q}')
                n += 1
        import openpyxl
        it = openpyxl.load_workbook(papers/'ceq_data.xlsx', read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True)
        next(it)
        X = sorted((r[1], ' '.join(r[0].split()), str(r[3].date()), str(r[5].date())) for r in it if r[0])
        need(X == sorted((r['agency'], r['title'], r['first_notice'], r['final_statement']) for r in R), "the table differs from CEQ's")
        print("CEQ's own table is the same in all", len(X), 'rows;', n, 'quotations found')


def files():
    return sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'MANIFEST.sha256' and '__pycache__' not in p.parts)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a.add_argument('--manifest', action='store_true')
    a = a.parse_args()
    m = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n' for p in files())
    if a.manifest:
        (ROOT/'MANIFEST.sha256').write_text(m, encoding='utf-8')
    else:
        need((ROOT/'MANIFEST.sha256').read_text(encoding='utf-8') == m, 'a file differs from MANIFEST.sha256')
        count(a.papers)
    print('count: PASS')
