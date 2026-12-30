#!/usr/bin/env python3
"""Most of Congress had served in the military. By 2025: 18%: the count.
  python3 build/count.py --papers FOLDER   makes tables/*.tsv from the saved sources (needs pdftotext)
  python3 build/count.py --check           tests the main results in the tables and selected numbers in README.md and ALT.txt
  both together: makes the tables again and compares them with the saved ones
sources.tsv names the files that belong in FOLDER, with address and checksum."""
import csv, html, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
def text(p):
    if p.endswith('.pdf'): return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True, check=True).stdout
    s = re.sub(r'(?s)<(script|style).*?</\1>', ' ', read(p)); return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s)))
def rows(n): return list(csv.DictReader(open(f'{T}/{n}', encoding='utf-8'), delimiter='\t'))

# Congress: file of its profile, sentence that holds House count and delegates in it, Senate count
PROFILES = {114: ('crs_R43869.html', r'currently has (\d+) veterans \(including 3 female Members, as well as (\d) Delegate\); the Senate has (\d+)', 'January 2015 and later'),
            115: ('crs_R44762.html', r'has (\d+) veterans \(including 2 female Members, as well as (\d) Delegate\); the Senate has (\d+)', 'September 2018'),
            116: ('crs_R45583.html', r'had (\d+) veterans \(including 4 female Members, as wel+ as (\d) Delegate\); the Senate had (\d+)', 'January 2019'),
            117: ('crs_R46705.html', r'had (\d+) veterans \(including 4 female Members, as well as (\d) Delegate\); the Senate had (\d+)', 'January 2021'),
            118: ('crs_R47470.html', r'had (\d+) veterans \(including 5 female Members, as well as (\d) Delegates\); the Senate had (\d+)', 'January 2023'),
            119: ('crs_R48535.html', r'had (\d+) veterans \(including 7 female Members, as well as (\d) Delegate\); the Senate had (\d+)', 'January 2025')}
year = lambda c: 1945 + 2 * (c - 79)

def congress(D):
    t = text(f'{D}/crs_R42365.html'); t = t[t.index('Table 19. Military Service by Representatives and Senators, 79 th', t.index('No Christian denomination specified')):]
    out = [['congress', 'first_year', 'house_percent', 'senate_percent', 'source']]
    for c, h, s in re.findall(r'(\d+) (?:st|nd|rd|th) ([\d.]+)% ([\d.]+)%', t)[:35]: out.append([c, year(int(c)), h, s, 'CRS R42365, table 19, first day of the Congress'])
    for c, (f, pat, when) in PROFILES.items():
        h, d, s = map(int, re.search(pat, text(f'{D}/{f}')).groups())
        out.append([c, year(c), f'{100 * (h - d) / 435:.1f}', f'{s:.1f}', f'CRS {f[4:-5]}: House {h} with {d} delegate(s), so {h - d} of 435; Senate {s} of 100; {when}'])
    return out

def second(D):
    """the other long series: Vital Statistics on Congress, tables 1-8 and 1-11, line 'Veteran'"""
    def one(f):
        ys, vs = [], []
        for l in text(f'{D}/{f}').split('\n'):
            if re.match(r'\s*Occupation\s', l): ys += [int(x) for x in re.findall(r'(?:19|20)\d\d', l)]
            if re.match(r'\s*Veteran\s', l): vs += [int(x) for x in re.findall(r'\d+', l)]
        assert len(ys) == len(vs), (f, len(ys), len(vs)); return dict(zip(ys, vs))
    h, s = one('brookings_1_8_2024.pdf'), one('brookings_1_11_2024.pdf'); assert h.keys() == s.keys()
    # it counts at the end of the first session: in 1959 Alaska and Hawaii had joined, 437 and 100 seats
    hs, ss = (lambda y: 437 if y == 1959 else 435), (lambda y: 96 if y < 1959 else 100)
    return [['first_year', 'house_veterans', 'house_percent_of_seats', 'senate_veterans', 'senate_percent', 'senate_seats']] + [
        [y, h[y], f'{100 * h[y] / hs(y):.1f}', s[y], f'{100 * s[y] / ss(y):.1f}', ss(y)] for y in h]

# printed tables without readable text, read by eye from the page: veterans series Y 943 and again Y 957, adults series A 40 (thousands)
PRINTED = {1950: (19077, 104624), 1955: (21861, 109803), 1960: (22534, 116146), 1965: (21834, 124572), 1970: (27647, 135177)}
def adults(D):
    out = [['year', 'veterans_thousands', 'adults_thousands', 'percent', 'source']]
    for y, (v, a) in PRINTED.items(): out.append([y, v, a, f'{100 * v / a:.1f}', 'Census Bureau, Historical Statistics, series Y 943 and A 40'])
    b = text(f'{D}/census_c2kbr22.pdf'); assert '28.5 million' in b and '27.5 million in 1990' in b and '26.4 million' in b and '208.1 million civilians' in b
    p = text(f'{D}/census_statab1995_pop.pdf')
    def over18(y):
        l = re.search(rf'^\s*{y}, total \d . . .\s+(.*)$', p, re.M).group(1); n = [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', l)]
        assert n[0] > 200000 and n[17] + n[18] < n[2] + n[3] + n[4]; return n[0] - n[1] - n[17] - n[18]      # everybody, less under 5, 5-13 and 14-17
    for y, v in ((1980, 28500), (1990, 27500)): out.append([y, v, over18(y), f'{100 * v / over18(y):.1f}', 'Census Bureau, C2KBR-22 and Statistical Abstract 1995, table 14'])
    out.append([2000, 26400, 208100, f'{26400 / 2081:.1f}', 'Census Bureau, C2KBR-22'])
    t = text(f'{D}/crs_R42365.html'); out.append([2010, '', '', re.search(r'112 th 17\.9% 26\.3% ([\d.]+)%', t).group(1), 'CRS R42365, table 19, from the American Community Survey'])
    m = re.search(r'([\d.]+) million people 18 years and over, and of those, ([\d.]+) million, or ([\d.]+) percent, were veterans', text(f'{D}/census_veterans_history.html'))
    out.append([2021, int(float(m[2]) * 1000), int(round(float(m[1]) * 1000)), m[3], 'Census Bureau, American Community Survey 2021'])
    a = read(f'{D}/acsdt1y2025-b21001.dat').split('\n'); us = dict(zip(a[0].split('|'), next(x for x in a if x.startswith('0100000US')).split('|'))); v, n = int(us['B21001_E002']), int(us['B21001_E001'])
    out.append([2025, round(v / 1000), round(n / 1000), f'{100 * v / n:.1f}', 'Census Bureau, American Community Survey 2025, table B21001']); return out

def facts(D):
    f = [['fact', 'value', 'file', 'words_in_the_source']]
    def add(n, v, file, words): assert words in ' '.join(text(f'{D}/{file}').split()), (n, words); f.append([n, v, file, words])
    add('House members with service, 107th Congress, report of Dec. 6, 2002', 130, 'crs_RS20760.html', 'There are 130 (79 Republicans, 51 Democrats) Members of the House who have had some form of military service')
    add('Senators with service, 107th Congress', 38, 'crs_RS20760.html', 'In the Senate, 38 Members have had some form of military service')
    add('empty seats, 107th Congress, three in the House and one in the Senate', 4, 'crs_RS20760.html', 'There are three vacancies in the House, including one because of the expulsion of a Member on July 24, 2002. There is one vacancy in the Senate.')
    add('House vote on force against Iraq', 'Oct. 10, 2002', 'house_roll_2002_455.html', 'Oct 10, 2002, 03:05 PM | 107th Congress, 2nd Session Vote Question: On Passage To Authorize the Use of United States Armed Forces Against Iraq')
    add('Senate vote on force against Iraq', 'Oct. 11, 2002', 'senate_roll_107_2_237.html', 'Vote Date: October 11, 2002')
    add('members with an enlisted child, by Charles Rangel, Dec. 31, 2002', 1, 'rangel_blackcommentator.html', 'includes only one member who has a child in the enlisted ranks of the military')
    add('votes against the Tonkin Gulf Resolution, Aug. 7, 1964', 2, 'tonkin_archives.html', 'with only two Senators (Wayne Morse and Ernest Gruening) dissenting')
    add('veterans in office and disputes started, 1816 to 1992', '', 'gelpi_feaver_2002.html', 'the probability that the United States will initiate militarized disputes declines')
    add('draft votes, a son at or nearing draft age against only daughters in that age range, points less', '7 to 11', 'nokin_jpe_2023.pdf', 'a draft age son reduces proconscription voting by 7–11 percentage points')
    add('Draft support, youngest son one year above versus one below the upper cutoff, introduction estimate in points', 12.7, 'nokin_jpe_2023.pdf', '12.7 percentage points more likely to vote in favor of conscription 1 year after their son ages out of eligibility relative to 1 year before')
    add('votes unrelated to the draft, difference', 'none', 'nokin_jpe_2023.pdf', 'treated legislators do not vote differently on votes that are unrelated to the draft')
    add('draft votes, years covered', '1917 to 1974', 'nokin_jpe_2023.pdf', '248 roll call votes relating to conscription in the House and Senate from 1917 to 1974')
    add('the draft ended', 1973, 'crs_RS20760.html', 'the end of selective service in 1973'); return f

NAMES = {'1_congress_1945_2025.tsv': congress, '2_second_series_1953_2023.tsv': second, '3_adults_1950_2025.tsv': adults, '4_other_facts.tsv': facts}
def main():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    chk = '--check' in sys.argv
    if '--papers' in sys.argv:
        D = sys.argv[sys.argv.index('--papers') + 1]; os.makedirs(T, exist_ok=True)
        for n, fn in NAMES.items():
            x = '\n'.join('\t'.join(map(str, r)) for r in fn(D)) + '\n'
            if chk: ok('made again from the sources, same text: ' + n, read(f'{T}/{n}') == x)
            else: open(f'{T}/{n}', 'w', encoding='utf-8').write(x); print('wrote', n)
    if not chk: return 0
    c = {int(r['first_year']): (float(r['house_percent']), float(r['senate_percent'])) for r in rows('1_congress_1945_2025.tsv')}
    v = {int(r['first_year']): (float(r['house_percent_of_seats']), float(r['senate_percent'])) for r in rows('2_second_series_1953_2023.tsv')}
    a = {int(r['year']): float(r['percent']) for r in rows('3_adults_1950_2025.tsv')}; f = {r['fact']: r['value'] for r in rows('4_other_facts.tsv')}
    r5 = lambda x: int(x + .5)
    ok('every Congress from 1945 to 2025', sorted(c), list(range(1945, 2026, 2)))
    ok('1973 and 2025, House and Senate', [r5(x) for y in (1973, 2025) for x in c[y]], [74, 79, 18, 18]); ok('second series, 1973', [r5(x) for x in v[1973]], [74, 79])
    half = lambda s, k: next(y for y in sorted(s) if y > 1973 and s[y][k] < 50); ok('first Congress below half', [half(c, 0), half(c, 1)], [1989, 1999]); ok('second series: first year below half, House share in 1987', [half(v, 0), half(v, 1), v[1987][0]], [1987, 1999, 49.9])
    gap = lambda ys: round(max(abs(c[y][k] - v[y][k]) for y in ys for k in (0, 1)), 1); ok('largest gap between the two series: all years, since 1959', [gap(v), gap([y for y in v if y >= 1959])], [5.3, 3.0])
    ok('1964, 88th Congress', [r5(x) for x in c[1963]], [69, 69]); n = int(f['House members with service, 107th Congress, report of Dec. 6, 2002']) + int(f['Senators with service, 107th Congress']); m = 535 - int(f['empty seats, 107th Congress, three in the House and one in the Senate']); ok('107th Congress, fewer than one in three', (n, m, round(100 * n / m, 1), 3 * n < m), (168, 531, 31.6, True))
    n70 = next(r for r in rows('3_adults_1950_2025.tsv') if r['year'] == '1970'); ok('adults 1970 and 2025', [r5(100 * int(n70['veterans_thousands']) / int(n70['adults_thousands'])), r5(a[2025])], [20, 6]); whole = (c[2025][0] * 4.35 + c[2025][1]) / 5.35; ok('Congress against the country in 2025, times', round(whole / a[2025]), 3)
    ok('lowest since 1945: House, Senate', [[y for y in sorted(c) if c[y][k] == min(x[k] for x in c.values())] for k in (0, 1)], [[2021], [2021, 2023]]); all_ = {y: (h * 4.35 + s) / 5.35 for y, (h, s) in c.items()}; ok('never served, whole Congress, 1973 and 2025', [r5(100 - all_[y]) for y in (1973, 2025)], [25, 82])
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt')
    for y in (1945, 1973, 1989, 1999, 2013, 2021, 2025): ok(f'README row {y}', f'| {y} | {c[y][0]:.1f}% | {c[y][1]:.1f}% |' in R)
    for y in (1950, 1970, 1980, 1990, 2000, 2010, 2025): ok(f'README adults {y}', f'| {y} | {a[y]:.1f}% |' in R)
    h73, s73, h25, s25 = [r5(x) for y in (1973, 2025) for x in c[y]]; hh, sh = half(c, 0), half(c, 1); a70 = r5(100 * int(n70['veterans_thousands']) / int(n70['adults_thousands'])); a25 = r5(a[2025])
    key = {'opening': f'In 1973, {h73}% of the House and {s73}% of the Senate had served in the military. In 2025 it was {h25}% of each.', 'below half': f'The House fell below half in {hh}, the Senate in {sh}.',
           'line under the card': f'{h73}% of the House and {s73}% of the Senate in 1973, {h25}% and {s25}% in 2025; {a70}% of adults in 1970, {a25}% in 2025', '2002': f'{n} of {m} members had served',
           '1964': f'{r5(c[1963][0])}% had served', 'two votes': 'two votes against', 'sons': f"by {f['draft votes, a son at or nearing draft age against only daughters in that age range, points less']} points",
           'age limit': f"{f['Draft support, youngest son one year above versus one below the upper cutoff, introduction estimate in points']} percentage points"}
    for k, s in key.items(): ok('README, ' + k, s in R)
    for k, s in {'title': f'By 2025: {h25}%.', '1973': f'it was {s73}% of the Senate and {h73}% of the House, compared with {a70}% of adults in 1970', 'half': f'the House in {hh} and the Senate in {sh}, and end at {s25}% each in 2025', 'adults': f'ends at {a25}% of civilian adults'}.items(): ok('ALT, ' + k, s in A)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad
if __name__ == '__main__': sys.exit(1 if main() else 0)
