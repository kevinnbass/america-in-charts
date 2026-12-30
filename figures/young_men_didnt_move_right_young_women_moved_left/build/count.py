#!/usr/bin/env python3
"""Young men didn't move right. Young women moved left. Makes the tables from the saved sources and tests every number.
  python3 build/count.py                  writes tables/*.tsv
  python3 build/count.py --check          makes them again, compares them, counts the main numbers a second way, looks for each number in README.md and ALT.txt
  python3 build/count.py --papers FOLDER  compares the files in sources/ with the saved originals in FOLDER (list: sources.tsv)
Reads only this folder and FOLDER. Needs nothing but Python."""
import collections, csv, html, io, os, re, struct, sys, zipfile
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S, T = f'{ROOT}/sources', f'{ROOT}/tables'
read = lambda p: open(p, encoding='utf-8', errors='replace').read()

def chart(name, folder=S):
    """a chart file as the institute offers it for download: year -> list of numbers"""
    return {int(r[0]): [int(x) for x in r[1:]] for r in csv.reader(io.StringIO(read(f'{folder}/{name}')), delimiter='\t') if r and r[0].isdigit()}
MEN, WOMEN = chart('gallup_chart_WkW65_men.csv'), chart('gallup_chart_HFNS3_women.csv')          # conservative, moderate, liberal
PRRI = {k: chart(f'prri_chart_{v}.csv') for k, v in {('men', 'liberal'): '3Qhkf_men_liberal', ('men', 'conservative'): 'Re5my_men_conservative', ('women', 'liberal'): '0Yc71_women_liberal', ('women', 'conservative'): 'Kn9rB_women_conservative'}.items()}
PEW = {'men': {2020: (40, 50, 9), 2021: (38, 55, 7), 2022: (44, 48, 7), 2023: (44, 49, 8), 2024: (53, 45, 3), 2025: (52, 34, 13), 2026: (49, 44, 7)},
       'women': {2020: (34, 60, 5), 2021: (26, 71, 3), 2022: (32, 62, 6), 2023: (35, 60, 5), 2024: (44, 47, 9), 2025: (37, 58, 5), 2026: (27, 66, 7)}}   # Republican, Democrat (with leaners), neither
SPANS = ((1974, 1978), (1980, 1984), (1985, 1989), (1990, 1994), (1996, 2000), (2002, 2006), (2008, 2012), (2014, 2018), (2021, 2021), (2022, 2024))
GSS = [dict(r, year=int(r['year']), sex=int(r['sex']), view=int(r['polviews']), w=float(r['wtssps'])) for r in csv.DictReader(open(f'{S}/gss_answers_age_18_29.tsv'), delimiter='\t')]

def gss(a, b, sex, lo, hi):
    """percent, margin (95 percent, by stratum and sampling unit), answers"""
    x = [r for r in GSS if a <= r['year'] <= b and r['sex'] == sex]; W = sum(r['w'] for r in x); p = sum(r['w'] for r in x if lo <= r['view'] <= hi) / W
    u = collections.defaultdict(lambda: collections.defaultdict(float))
    for i, r in enumerate(x): u[r['year'], r['vstrat']][r['vpsu'] or f'answer {i}'] += r['w'] * ((lo <= r['view'] <= hi) - p) / W
    v = 0
    for s in u.values(): k = len(s); m = sum(s.values()) / k; v += k / (k - 1) * sum((t - m) ** 2 for t in s.values()) if k > 1 else m * m
    return 100 * p, 196 * v ** .5, len(x)

def tables():
    t = {}
    t['1_gallup_ages_18_29_1999_2023.tsv'] = [['year'] + [f'{s}_{k}' for s in ('men', 'women') for k in ('conservative', 'moderate', 'liberal')] + ['liberal_gap_women_minus_men']] + [[y, *MEN[y], *WOMEN[y], WOMEN[y][2] - MEN[y][2]] for y in sorted(MEN)]
    t['2_every_start_year_to_2023.tsv'] = [['start_year', 'men_conservative_change', 'men_liberal_change', 'women_conservative_change', 'women_liberal_change']] + [[y] + [f'{d[2023][k] - d[y][k]:+d}' for d in (MEN, WOMEN) for k in (0, 2)] for y in range(1999, 2023)]
    t['3_prri_ages_18_29_2013_2025.tsv'] = [['year', *('_'.join(k) for k in PRRI)]] + [[y, *(d[y][0] for d in PRRI.values())] for y in sorted(PRRI['men', 'liberal'])]
    t['4_general_social_survey_ages_18_29.tsv'] = [['surveys', 'sex', 'answers', 'liberal', 'liberal_margin', 'conservative', 'conservative_margin']] + [[f'{a}-{b}', n, gss(a, b, s, 1, 3)[2]] + [f'{x:.1f}' for q in ((1, 3), (5, 7)) for x in gss(a, b, s, *q)[:2]] for a, b in SPANS for s, n in ((1, 'men'), (2, 'women'))]
    t['5_pew_party_ages_18_29_2020_2026.tsv'] = [['year', 'men_republican_or_lean', 'men_democrat_or_lean', 'women_republican_or_lean', 'women_democrat_or_lean']] + [[y, *PEW['men'][y][:2], *PEW['women'][y][:2]] for y in PEW['men']]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

BAD = 0
def ok(what, a, b=True):
    global BAD; good = a == b; BAD += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')

def check():
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    ok('Gallup men 1999, 2023: conservative, moderate, liberal', [MEN[1999], MEN[2023]], [[33, 42, 24], [29, 44, 25]]); ok('Gallup women 1999, 2023', [WOMEN[1999], WOMEN[2023]], [[26, 45, 29], [21, 37, 40]])
    a, b = chart('gallup_chart_jCyze_men_liberal.csv'), chart('gallup_chart_3A4sY_women_liberal.csv'); ok("second chart of Gallup, same liberals in every year", all(a[y][0] == MEN[y][2] and b[y][0] == WOMEN[y][2] for y in MEN) and len(a) == len(MEN) == 25)
    q = {r['key']: r['words'] for r in csv.DictReader(open(f'{S}/sentences.tsv', encoding='utf-8'), delimiter='\t')}
    for k, w in {'gallup_gap': '(40% of women vs. 25% of men)', 'gallup_men': '(up one point since 1999)', 'gallup_men_2023': '44% for moderates, 29% for conservatives and 25% for liberals', 'gallup_school': 'up eight points among women who have attended or graduated from college, and nine points among young women with no college experience',
                 'gallup_issues_women': '63% of the issues reviewed. This increased to 78% in 2008-2016 and 87% in 2017-2024', 'gallup_issues_men': '47% of the issues reviewed. This increased to 57% in 2008-2016 before sliding back to 50% in 2017-2024', 'prri_2025': '(33% vs. 23%, respectively) and less likely to identify as liberal (25% vs. 40%, respectively)',
                 'vote_2024': 'young men preferred Trump by a 14-point margin: 56% to 42%', 'vote_2026': '59% supported a Democratic House candidate and 37% a Republican', 'ces': 'the average size of the ideology gap between women and men is essentially flat over time'}.items(): ok('sentence of the source: ' + k, w in q.get(k, ''))
    ch = lambda y, d, k: d[2023][k] - d[y][k]; E = range(1999, 2016)
    ok('start years 1999 to 2015: liberal men change by', [min(ch(y, MEN, 2) for y in E), max(ch(y, MEN, 2) for y in E)], [-3, 2]); ok('conservative men change by', [min(ch(y, MEN, 0) for y in E), max(ch(y, MEN, 0) for y in E)], [-7, 0]); ok('liberal women change by', [min(ch(y, WOMEN, 2) for y in E), max(ch(y, WOMEN, 2) for y in E)], [6, 13])
    ok('first year with more than a third of the women liberal', min(y for y in WOMEN if WOMEN[y][2] > 100 / 3), 2015); ok('most liberal women', max(v[2] for v in WOMEN.values()), 44)
    ok('PRRI 2013 and 2025: men liberal, men conservative, women liberal, women conservative', [d[y][0] for y in (2013, 2025) for d in PRRI.values()], [31, 31, 34, 25, 25, 33, 40, 23])
    r = lambda a, b, s, *k: round(gss(a, b, s, *k)[0]); C, L = (5, 7), (1, 3)
    ok('General Social Survey, conservative men: 1974-78, 1985-89, 1996-2000, 2014-18, 2022-24', [r(a, b, 1, *C) for a, b in ((1974, 1978), (1985, 1989), (1996, 2000), (2014, 2018), (2022, 2024))], [20, 34, 31, 24, 37])
    ok('liberal men and women 2022-24', [r(2022, 2024, 1, *L), r(2022, 2024, 2, *L)], [26, 44]); ok('answers of men 2014-18, 2022-24', [gss(a, b, 1, *C)[2] for a, b in ((2014, 2018), (2022, 2024))], [571, 448])
    alt = collections.defaultdict(float)                                                        # second way: plain weighted sums, for 2022-24 with the survey's other weight
    for x in GSS:
        g = '70s' if x['year'] <= 1978 else '80s' if 1985 <= x['year'] <= 1989 else '10s' if 2014 <= x['year'] <= 2018 else '20s' if x['year'] >= 2022 else ''
        if g and x['sex'] == 1: w = float(x['wtssnrps']) if g == '20s' else x['w']; alt[g] += w; alt[g, 'c'] += w * (x['view'] in (5, 6, 7))
    ok('conservative men a second way', [round(100 * alt[g, 'c'] / alt[g]) for g in ('70s', '80s', '10s', '20s')], [20, 34, 24, 37])
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt')
    for w in ('| Men | liberal | 24% | 25% |', '| Men | conservative | 33% | 29% |', '| Women | liberal | 29% | 40% |', '| Women | conservative | 26% | 21% |', '56%', '59%', '63%', '87%', '47%', '50%'): ok('README has ' + w, w in R)
    for a, b in SPANS:
        if (a, b) in ((1974, 1978), (1985, 1989), (1996, 2000), (2014, 2018), (2022, 2024)): v = [r(a, b, s, *k) for s in (1, 2) for k in (L, C)]; ok(f'README row {a}', ' | '.join(f'{x}%' for x in v) in next((l for l in R.split('\n') if l.startswith(f'| {a}')), ''))
    for y in (2020, 2024, 2026): ok(f'README Pew row {y}', ' | '.join(f'{x}%' for s in ('men', 'women') for x in PEW[s][y][:2]) in next((l for l in R.split('\n') if l.startswith(f'| {y} |')), ''))
    ok('ALT has the four ends', all(w in A for w in ('24%', '25%', '29%', '40%', '33%', '44%')))

def plain(p):
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', read(p)); return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\u2019', "'").replace('\u2013', '-'))

def stata(raw, want):
    """chosen columns of the survey's own Stata file (release 118)"""
    m = raw[:2000]; k = struct.unpack('<H', m[m.index(b'<K>') + 3:][:2])[0]; n = struct.unpack('<Q', m[m.index(b'<N>') + 3:][:8])[0]; mp = struct.unpack('<14Q', m[m.index(b'<map>') + 5:][:112])
    ty = struct.unpack(f'<{k}H', raw[mp[2] + 16:][:2 * k]) if raw[mp[2]:mp[2] + 16] == b'<variable_types>' else None
    nm = [raw[mp[3] + 10 + j * 129:mp[3] + 10 + (j + 1) * 129].split(b'\0')[0].decode().lower() for j in range(k)]; z = {65526: ('d', 8), 65527: ('f', 4), 65528: ('i', 4), 65529: ('h', 2), 65530: ('b', 1), 32768: ('8s', 8)}; o, off = 0, []
    for t in ty: off.append(o); o += z[t][1] if t in z else t
    c = [(w, '<' + z[ty[nm.index(w)]][0], off[nm.index(w)]) for w in want]; lim = {'b': 100, 'h': 32740, 'i': 2147483620, 'f': 1.7e38, 'd': 8.9e307}
    for i in range(n):
        b = mp[9] + 6 + i * o; d = {w: struct.unpack_from(f, raw, b + q)[0] for w, f, q in c}; yield {w: (None if d[w] > lim[f[1]] else d[w]) for w, f, q in c}

def papers(F):
    for n in sorted(os.listdir(S)):
        if n.endswith('.csv'): ok('same bytes as the saved original: ' + n, open(f'{S}/{n}', 'rb').read() == open(f'{F}/{n}', 'rb').read())
    for r in csv.DictReader(open(f'{S}/sentences.tsv', encoding='utf-8'), delimiter='\t'): ok(f"sentence stands on the saved page {r['file']}: {r['key']}", r['words'] in plain(f"{F}/{r['file']}"))
    p = read(f'{F}/pew_npors.html')
    for s, n in (('men', 'Men 18-29'), ('women', 'Women 18-29')):
        x = next(x for x in re.findall(r'(?s)<table.*?</table>', p) if f'>{n}</caption>' in x); g = [[int(v) for v in re.findall(r'>(\d+)</t[hd]>', row)] for row in re.findall(r'(?s)<tr>.*?</tr>', x)]
        ok(f'Pew table {n}, all years', {r[0]: tuple(r[1:]) for r in g if r}, PEW[s])
    raw = zipfile.ZipFile(f'{F}/GSS_stata.zip').read('GSS_stata/gss7224_r3a.dta'); got = []
    for d in stata(raw, ('year', 'age', 'sex', 'polviews', 'wtssps', 'wtssnrps', 'vstrat', 'vpsu')):
        if d['age'] is not None and 18 <= d['age'] <= 29 and d['sex'] and d['polviews']: got.append((d['year'], d['sex'], d['polviews'], round(d['wtssps'], 6)))
    ok('General Social Survey: answers taken again from the raw file', sorted(got) == sorted((r['year'], r['sex'], r['view'], r['w']) for r in GSS)); print(len(got), 'answers')

if __name__ == '__main__':
    if '--check' in sys.argv: check()
    elif '--papers' in sys.argv: papers(sys.argv[sys.argv.index('--papers') + 1])
    else:
        os.makedirs(T, exist_ok=True)
        for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
        print('tables written'); sys.exit(0)
    print('CHECK OK' if not BAD else f'{BAD} BAD'); sys.exit(1 if BAD else 0)
