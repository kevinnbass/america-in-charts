"""count.py --check [--papers FOLDER]: recounts every number of the page and stops at the first that differs; with the saved papers it looks up each quotation. --manifest writes MANIFEST.sha256."""
import argparse, csv, hashlib, html, json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL, '+what)


def table(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def text(p):
    if p.suffix == '.pdf':
        return subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    return html.unescape(re.sub(r'<[^>]+>', ' ', p.read_text(encoding='utf-8', errors='replace')))


QUOTES = {
 'announcement': ['The multi-billion-dollar facility is starting regular operations ahead of schedule and under budget', 'September 29, 2020'],
 'completed_2022': ['389 Salt Waste Processing Facility (SWPF) 900,000,000 2,260,000,000 11/30/2013 08/17/2020 No No Yes', '311,000,000 291,000,000 11/30/2019 06/04/2018 Yes', '479,400,000 1,107,000,000 09/30/2017 01/09/2015 No', '285,000,000 247,800,000', '159,000,000 127,000,000', '08/25/2022'],
 'completed_2023': ['900,000,000 2,260,000,000 11/30/2013 08/17/2020 No', '311,000,000 291,000,000', 'Projects that are under $50M or completed before 2015 are excluded'],
 'gao_2007': ['Salt Waste Processing Facility 440 680', 'Initial total'],
 'budget_2020': ['establishing a new Total Project Cost of $2,322,000,000', 'FY 2006 78,917 252,014 330,931 107,207 0 107,207 438,138', 'FY 2007 228,600 331,000 559,600 120,400 0 120,400 680,000', 'FY 2008 228,705 497,199 725,904 173,433 0 173,433 899,337', '08/12/2004 09/24/2007 09/22/2009 01/12/2009', 'resulting baseline total project cost was $1,339,548,586', 'an earlier rough order of magnitude estimate', 'approximately $53,000,000 of the $220,000,000', '10,819 276,507 287,326 22,674 N/A 22,674 310,000', 'On April 10, 2018, CD-1R/2/3 approved', 'was approved on March 23, 2018', '10 large vessels'],
 'dashboard_2020': ['05-D-405 Salt Waste Processing Facility (SWPF) $900,000,000 $2,322,000,000 Green', 'Project Budget'],
 'ig_plant': ['The SWPF was to be built by 2008 at a total project cost of $900 million', 'during seismic events', 'baseline for the SWPF was increased by nearly $1 billion'],
 'gao_2008': ['our analysis shows that 58 percent of the programs had to reset their baseline at least once', 'which has had to reset its baseline 10 times', 'We did not include in our analysis baselines resulting from passing through development or production milestones', 'tilt rotor aircraft'],
 'gao_2005': ['rebaselining shortens the period of performance reported and resets the measurement of cost growth to zero', 'decreased by 0.33 percent in the previous 4 months', 'cumulatively increased by 72 percent in the last 143 months'],
 'law_2006': ['as shown in the original Baseline Estimate for the program'],
 'crs_2016': ['prevents DOD from simply re-baselining a program to avoid a breach'],
 'sentinel_2026': ['traditional acquisition program baseline of $185 billion in 2020 dollars', '$77.7 billion'],
 'sludge_2011': ['that it will cost nearly $175 million to move the sludge from the K Basins to another facility', 'we have not examined in detail'],
 'sludge_2017': ['the performance baseline and start of construction was approved in June 2016', 'a cost overrun of $17.9 million was reset for completed workscope', 'it misrepresents the historical project performance', 'already occurred and construction was complete', 'associated with this project were unique'],
 'k25_2014': ['UCOR completed the work $225 million under the federal baseline budget'],
 'k25_2011': ['cost of $460 million', 'had grown to $622 million'],
 'hearing_2013': ['mate of $340 million to $1.2 billion'],
 'dashboard_2026': ['Project Dashboard - December 2026', '01-D-416 Waste Treatment and Immobilization Plant $5,781,000,000 $18,524,000,000 Red', '18-SC-12 Advanced Light Source Upgrade $590,000,000 $979,000,000 Green', 'Original Project', 'Project is expected to meet its performance baseline cost, schedule, or scope'],
 'baselines_2020': ['900,000,000 11/30/2013 2 $ 2,322,000,000', 'Rebaselines'],
 'prices': ['2005 87.490 195.3', '2020 113.814 258.8'],
 'builder_2020': ['2020 1177 1.8'],
 'builder_2005': ['2005 717'],
 'metrics_2026': ['(17/23)', 'within 110% of CD-2'],
 'medicare_2004': ['Table II.C18', '2013 26.0 121.3 15.2 1.0 163.5 160.8 1.0 161.8'],
 'medicare_2026': ['Table III.D3', '2013 9.9 51.0 8.8 0.0 69.7 69.3 0.4 69.7']}


def count(papers):
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    P = [int(r['million_dollars']) for r in table('tables/the_plant.tsv')]
    need(P == [440, 680, 900, 1340, 2322, 2260], 'the six numbers of the plant')
    need([r['value'] for r in json.loads((ROOT/'build/card.json').read_text())['bars']['rows']] == P, 'the bars of the card')
    need((f'{P[5]/P[0]:.1f}', f'{P[5]/P[2]:.1f}', f'{P[5]/P[4]:.0%}') == ('5.1', '2.5', '97%') and '5.1 times' in page, 'five times')
    need(P[5] < P[4], 'under the last budget')
    R = table('tables/finished_cleanup_projects.tsv')
    c = {}
    for r in R:
        a, b = float(r['approved_budget_million']), float(r['actual_cost_million'])
        k = 'no final cost' if b == 0 else 'under' if b < 0.99*a else 'over' if b > 1.01*a else 'on'
        need(k == r['result'], 'result of '+r['project'])
        c[k] = c.get(k, 0)+1
        need(f"| {r['project']} | {a:,.1f} |" in page, 'the page lacks '+r['project'])
    print('finished projects:', len(R), c)
    need(c == {'under': 56, 'over': 24, 'on': 11, 'no final cost': 1}, '56, 24, 11 and 1')
    need(sum(0 < float(r['actual_cost_million']) < float(r['approved_budget_million']) for r in R) == 58 and '58 if any saving' in limits, 'any saving')
    need('56 of 91' in page and '56 of 91' in limits, '56 of 91')
    M = table('tables/medicare_drug_benefit.tsv')
    f, s = (sum(float(r[k]) for r in M) for k in ('forecast_2004_billion', 'spent_billion'))
    print(f'drug benefit: forecast {f:.1f}, spent {s:.1f}, {s/f:.1%}')
    need((f'{f:.1f}', f'{s:.1f}') == ('950.8', '473.0') and 0.49 < s/f < 0.505, 'the drug benefit')
    E = table('tables/earlier_estimates.tsv')
    y = [r for r in E if r['in_the_56'] == 'yes']
    need([sum(r['budget_above_first_estimate'] == k for r in y) for k in ('yes', 'no', 'undecided')] == [1, 1, 1] and len(E) == 5, 'the five tested projects')
    for r in y:
        need(float(r['actual_million']) < 0.99*float(r['approved_budget_million']), 'one of the 56: '+r['project'])
    B = table('tables/projects_december_2026.tsv')
    for r in B:
        a, b = int(r['original_budget_dollars']), int(r['budget_dollars'])
        need(int(r['change_dollars']) == b-a and r['result'] == ('raised' if b > a else 'lowered' if b < a else 'same'), 'result of '+r['project'])
        need(b == a or f"| {r['project']} | {a/1e6:,.1f} | {b/1e6:,.1f} | {r['assessment']} |" in page, 'the page lacks '+r['project'])
    up = [r for r in B if r['result'] == 'raised']
    k = [sum(r['assessment'] == x for r in up) for x in ('Green', 'Yellow', 'Red')]
    print('projects under way, December 2026:', len(B), 'raised', len(up), 'green, yellow, red', k)
    need((len(B), len(up), sum(r['result'] == 'same' for r in B), k) == (56, 18, 38, [9, 4, 5]), '56, 18, 38 and 9, 4, 5')
    need([f'{2260/(440*x):.1f}' for x in (258.8/195.3, 113.814/87.490, 1177/717)] == ['3.9', '3.9', '3.1'], 'after inflation')
    need('$2.26 billion' in alt and '$440 million' in alt, 'ALT.txt')
    src = {r['source']: r for r in table('sources.tsv')}
    need(set(src) == set(QUOTES), 'a source without a quotation')
    for r in src.values():
        need(re.fullmatch('[0-9a-f]{64}', r['sha256_of_the_saved_copy']), 'a source without checksum')
    if papers:
        d = re.findall(r'\$([\d,]+)\s+\$([\d,]+)\s+(Green|Yellow|Red)', text(papers/src['dashboard_2026']['file']))
        need([(x.replace(',', ''), y.replace(',', ''), z) for x, y, z in d] == [(r['original_budget_dollars'], r['budget_dollars'], r['assessment']) for r in B], 'the 56 rows of the dashboard')
        n = 0
        for k, qs in QUOTES.items():
            p = papers/src[k]['file']
            need(hashlib.sha256(p.read_bytes()).hexdigest() == src[k]['sha256_of_the_saved_copy'], 'another copy of '+k)
            t = plain(text(p))
            for q in qs:
                need(plain(q) in t, f'{k} lacks: {q}')
                n += 1
        print(n, 'quotations and rows found in', len(QUOTES), 'papers')
        have = [(round(float(x.replace(',', ''))/1e6, 3), round(float(y.replace(',', ''))/1e6, 3)) for x, y in re.findall(r'(?<![\d,])(\d{1,3}(?:,\d{3}){2,3})\s+(\d{1,3}(?:,\d{3}){2,3}|0)(?![\d,])', text(papers/src['completed_2022']['file']))]
        need(len(have) == len(R), f'{len(have)} pairs of numbers on the list')
        want = [(round(float(r['approved_budget_million']), 3), round(float(r['actual_cost_million']), 3)) for r in R]
        need(sorted(have) == sorted(want), 'pairs that differ: '+str(sorted(set(have) ^ set(want))))
        print("all", len(R), "projects stand on the department's list with both numbers")


def files():
    return sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'MANIFEST.sha256' and '__pycache__' not in p.parts)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a.add_argument('--manifest', action='store_true')
    a = a.parse_args()
    lines = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n' for p in files())
    count(a.papers)
    if a.manifest:
        (ROOT/'MANIFEST.sha256').write_text(lines)
    elif a.check:
        need((ROOT/'MANIFEST.sha256').read_text() == lines, 'MANIFEST.sha256 differs')
    print('count: PASS')
