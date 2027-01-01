"""count.py [--check] [--papers FOLDER] : counts every number of the page, the limits and the card in words again from the tables, draws the card again, and stops at the first thing that differs. With --papers it also reads the saved tables of the Education Department and holds every cell used here against them."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
GROUPS = ('professors', 'managers', 'other_professionals', 'assistants', 'nonprofessional_staff')
BOTH = 'managers_and_other_professionals'
# the lines of the two Digest tables, in the order of GROUPS, then the total
LINES = ('Faculty', 'Executive/administrative/managerial', 'Other professional', ('Instruction and research assistants', 'Graduate assistants'), 'Nonprofessional staff')


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return [{k: int(v) if re.fullmatch(r'\d+', v) and k != 'year' else v for k, v in r.items()} for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)]


def lines(p):
    """a saved table as lines of cells"""
    t = re.sub(r'(?i)</t[hd]>', '|', re.sub(r'\s+', ' ', p.read_text(encoding='utf-8', errors='replace')) if '222' not in p.name else p.read_text(encoding='utf-8', errors='replace'))
    t = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)</tr>', '\n', t)))
    return [[re.sub(r'[ .]+$', '', c).strip() for c in x.split('|')] for x in t.split('\n')]


def block(L, start, column, total):
    """the group lines under the line that begins with start, in one column, up to the nonprofessional staff"""
    i = next(k for k, c in enumerate(L) if c[0] == start and len(c) > column)
    out = dict.fromkeys(GROUPS, 0)
    for c in L[i+1:]:
        for g, name in zip(GROUPS, LINES):
            if c[0].startswith(name):
                out[g] = int(c[column].replace(',', ''))
        if c[0].startswith('Nonprofessional'):
            break
    out[total] = int(L[i][column].replace(',', ''))
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    J, P, K, F = (rows(n) for n in ('tables/full_time_jobs.tsv', 'tables/all_people_1976_and_2011.tsv', 'tables/faculty_by_rank_2011.tsv', 'sources.tsv'))
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for r in J+P:
        need(r['managers']+r['other_professionals'] == r[BOTH] and sum(r[g] for g in GROUPS) == r['all_staff'], f"the groups of {r['year']} add up to the printed total")
    need([r['year'] for r in J] == ['1976', *map(str, range(1991, 2012, 2))] and [r['year'] for r in P] == ['1976', '2011'], 'the falls')
    j, p = {r['year']: r for r in J}, {r['year']: r for r in P}
    first, last = j['1976'], j['2011']
    said = []

    def says(t, where, name):
        need(t in where, f'{name}: {t}')
        said.append(t)

    def added(t, g):
        return t['2011'][g]-t['1976'][g]
    says(f"**Fall 1976: {first['professors']:,} full-time jobs for professors, {first[BOTH]:,} for managers and other professionals. Fall 2011: {last['professors']:,} and {last[BOTH]:,}.**", page, 'page')
    says(f"added {added(j, 'professors'):,} full-time jobs for professors and {added(j, BOTH):,} for managers and other professionals. That is about two for one.", page, 'page')
    need(round(added(j, BOTH)/added(j, 'professors')) == 2, 'two for one')
    for g, name in (('professors', 'Professors (all faculty)'), (BOTH, 'Managers and other professionals'), ('managers', 'of them managers'), ('other_professionals', 'of them other professionals')):
        says(f'| {name} | {first[g]:,} | {last[g]:,} | {added(j, g):,} | +{100*added(j, g)/first[g]:.0f}% |', page, 'page')
    for r in J:
        gap = r['professors']-r[BOTH]
        need((gap > 0) == (int(r['year']) <= 1999), 'who is ahead in '+r['year'])
        says(f"| {r['year']} | {r['professors']:,} | {r[BOTH]:,} | {r['managers']:,} | {r['other_professionals']:,} | {'professors' if gap > 0 else 'managers and other professionals'}, by {abs(gap):,} |", page, 'page')
    for y in ('1976', '1991', '2001', '2011'):
        says(f"{y}: professors {j[y]['professors']:,}, managers and other professionals {j[y][BOTH]:,}.", alt, 'card in words')
        short = f"{y}: professors {j[y]['professors']:,}, managers and other professionals {j[y][BOTH]:,}" if y == '1976' else f"{y}: {j[y]['professors']:,} and {j[y][BOTH]:,}"
        says(short, page, 'picture text')
    q = p['2011']
    part = q['professors']-last['professors']
    need(round(100*part/q['professors']) == 50, 'half part time')
    share = [100*r['professors']/r['all_staff'] for r in (first, last)]
    says(f"colleges had {q['professors']:,} professors and {q[BOTH]:,} managers and other professionals in 2011.", page, 'page')
    says(f"{added(p, 'professors'):,} against {added(p, BOTH):,}", page, 'page')
    says(f"Of the {last[BOTH]:,} in 2011, {last['managers']:,} were managers and {last['other_professionals']:,} were other professionals.", page, 'page')
    says(f'{share[0]:.1f}% of all full-time jobs in 1976 and {share[1]:.1f}% in 2011', page, 'page')
    says(f"from {first['nonprofessional_staff']:,} to {last['nonprofessional_staff']:,}", page, 'page')
    need(first['nonprofessional_staff'] > first['professors'] > first[BOTH], 'the largest group of 1976')
    says(f"{last['nonprofessional_staff']:,} full-time jobs in 2011", alt, 'card in words')
    says(f"{q['professors']:,} to {q[BOTH]:,} people", alt, 'card in words')
    says(f"{q['professors']:,} professors to {q[BOTH]:,} in 2011", limits, 'limits')
    says(f"added {added(p, 'professors'):,} professors and {added(p, BOTH):,} managers and other professionals", limits, 'limits')
    says(f'{part:,} worked part time, half of them', limits, 'limits')
    says(f"managers held {last['managers']:,} of the {last[BOTH]:,} full-time jobs and other professionals {last['other_professionals']:,}", limits, 'limits')
    rank = {r['rank']: r['full_time_2011'] for r in K}
    top = sum(rank[x] for x in ('Professors', 'Associate professors', 'Assistant professors'))
    low = sum(rank[x] for x in ('Instructors', 'Lecturers', 'Other faculty'))
    need(top+low == rank['Total'] == last['professors'], 'the ranks add up to the faculty')
    says(f"{top:,} of the {rank['Total']:,} were professors, associate professors and assistant professors. The other {low:,}", limits, 'limits')
    says(f"{first['nonprofessional_staff']:,} full-time jobs in 1976 and {last['nonprofessional_staff']:,} in 2011", limits, 'limits')
    says(f"{first['assistants']:,} full-time", limits, 'limits')
    says(f'professors held {share[0]:.1f}% in 1976 and {share[1]:.1f}% in 2011', limits, 'limits')
    says(f"ahead by {j['1999']['professors']-j['1999'][BOTH]:,} in fall 1999 and behind by {j['2001'][BOTH]-j['2001']['professors']:,} in fall 2001", limits, 'limits')
    for name, t in (('README.md', page), ('LIMITS.md', limits), ('ALT.txt', alt)):
        for x in re.findall(r'\d+(?:,\d{3})+|\d+(?:\.\d+)?%', t):
            need(any(re.search(r'(?<![\d,.])'+re.escape(x), s) for s in said), f'{name}: {x} is counted nowhere')
        for link in re.findall(r'\]\((?!http|\.\./)([^)#]+)\)', t):
            need((ROOT/link).is_file(), f'{name}: link {link}')
        for link in re.findall(r'\]\((http[^)]+)\)', t):
            need(link in {r['address'] for r in F}, f'{name}: address {link}')
    need(all(f"({r['address']})" in page for r in F), 'a source is missing on the page')
    if a.papers:
        for r in F:
            need(hashlib.sha256((a.papers/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
        t222, t314, t315 = (lines(a.papers/r['file']) for r in F)
        for mine, column in ((first, 3), (p['1976'], 1)):
            need(all(mine[k] == v for k, v in block(t222, 'All institutions', column, 'all_staff').items()), 'table 222, fall 1976')
        years = next(c for c in t314 if '1991' in c and '2011' in c)
        for y in range(1991, 2012, 2):
            # the line of the years has one cell for the names before them, too
            need(all(j[str(y)][k] == v for k, v in block(t314, 'Full-time', years.index(str(y)), 'all_staff').items()), f'table 314.20, full time, {y}')
        need(all(q[k] == v for k, v in block(t314, 'All institutions', years.index('2011'), 'all_staff').items()), 'table 314.20, all people, 2011')
        i = next(k for k, c in enumerate(t315) if c[0] == '2011')
        need([(c[0], int(c[1].replace(',', ''))) for c in t315[i+1:i+8]] == list(rank.items()), 'table 315.20, fall 2011')
        words = ' '.join(c for x in t222+t314 for c in x)
        for x in re.findall(r'\u201c([^\u201d]+)\u201d', limits):
            if x != 'professors':
                need(x.lower().rstrip('.') in words.lower(), 'quotation: '+x[:60])
    try:
        from PIL import Image, ImageChops
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-IB', str(ROOT/'build/draw.py'), tmp+'/card.png'], check=True)
            x, y = (Image.open(f).convert('RGB') for f in (tmp+'/card.png', ROOT/'CARD.png'))
            need(x.size == y.size and ImageChops.difference(x, y).getbbox() is None, 'the card differs')
        card = 'card drawn again, pixel for pixel'
    except ImportError:
        card = 'card not drawn, Pillow is missing'
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print(f"falls {len(J)}, sentences and rows counted {len(said)}, {card}, papers {len(F) if a.papers else 'only with --papers'}")
    print('count: PASS')


if __name__ == '__main__':
    main()
