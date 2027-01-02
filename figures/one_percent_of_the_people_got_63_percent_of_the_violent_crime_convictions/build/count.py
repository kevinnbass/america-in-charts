#!/usr/bin/env python3
"""1% of the people got 63% of the violent crime convictions: makes the tables from the study's own table.
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           makes the tables again and compares them, tests the study's table against itself, counts the
                                           main numbers a second way, looks for the Philadelphia numbers in the saved sentences, and
                                           compares with the count: README.md (every number above the first table, the first two tables,
                                           the line with the two sums, the chance number) and every number in ALT.txt and
                                           ALT__v2.txt. That is all.
  python3 build/count.py --papers FOLDER   compares the lines in sources/ with the saved papers (needs pdftotext; falk2014.pdf,
                                           ncj99854.pdf and ncj96012.pdf in FOLDER)
Reads only this folder."""
import csv, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
EVERYBODY = 2393765                                # born in Sweden in 1958-1980 and living there at 15 (figure 1 of the study)
num = lambda s: int(s.replace(',', ''))            # the journal prints 2,34,383 for 234,383

def study():
    """table 2 of the study: (convictions a person, people, people with that many or more, convictions of those people, the study's 'preventive potential')"""
    out = []
    for l in read(f'{S}/falk_2014_table_2.txt').split('\n'):
        m = re.match(r'(\d+)(?:.80)?\s+([\d,]+)\s+([\d,]+)\s+(\d\.\d\d)\s+([\d,]+)(.*)$', l)
        if m:
            rest = m[6].split(); prev = [x for x in rest if ',' in x]
            out.append((int(m[1]), num(m[2]), num(m[3]), num(m[5]), num(prev[0]) if prev else None, float(m[4])))
    assert [r[0] for r in out] == list(range(1, 26)), 'table 2 is not whole'
    return out

def rows1():
    return {r['row']: (int(r['people_3_to_10']), int(r['people_11_or_more'])) for r in csv.DictReader(open(f'{S}/falk_2014_table_1_rows.tsv', encoding='utf-8'), delimiter='\t')}

def after(n, st):
    """convictions that come after a person's n-th one: all of those with more than n, less n for each of them"""
    r = st[n]; return r[3] - n * r[2]               # st[n] is the row 'n + 1 or more'

def share_of_top(q, st):
    """share of the convictions held by the q most convicted people (between two steps everybody has the same number)"""
    for r, up in zip(reversed(st), [(0, 0, 0, 0)] + list(reversed(st))):
        if q <= r[2]: return up[3] + (q - up[2]) * (r[3] - up[3]) / (r[2] - up[2])
    return st[0][3]

def by_chance(q, total):
    """the q most convicted people if the same convictions fell on everybody at random (Poisson)"""
    m = total / EVERYBODY; p = [EVERYBODY * math.exp(-m) * m ** k / math.factorial(k) for k in range(12)]; got = left = 0; left = q
    for k in range(11, -1, -1): n = min(left, p[k]); got += n * k; left -= n
    return got

def groups(st):
    """the four bars of CARD__v2.png: (convictions a person, people, their convictions)"""
    return [('0', EVERYBODY - st[0][2], 0), ('1', st[0][1], st[0][3] - st[1][3]), ('2', st[1][1], st[1][3] - st[2][3]), ('3 or more', st[2][2], st[2][3])]

def tables():
    st = study(); all_ = st[0][3]; pc = lambda a, b=all_: f'{100 * a / b:.2f}'; t = {}
    t['1_people_and_convictions.tsv'] = [['convictions_a_person', 'people', 'people_with_that_many_or_more', 'percent_of_everybody', 'convictions_of_those_people', 'percent_of_all_convictions']] + [
        ['0', EVERYBODY - st[0][2], EVERYBODY, '100.00', all_, '100.00']] + [
        [r[0] if r[0] < 25 else '25 to 80', r[1], r[2], f'{100 * r[2] / EVERYBODY:.3f}', r[3], pc(r[3])] for r in st]
    t['2_top_shares.tsv'] = [['the_most_convicted', 'people', 'percent_of_all_convictions', 'percent_if_the_same_convictions_fell_by_chance']] + [
        [f'{p}%', round(EVERYBODY * p / 100), pc(share_of_top(EVERYBODY * p / 100, st)), pc(by_chance(EVERYBODY * p / 100, all_))] for p in (0.1, 0.5, 1, 2, 3, 4)]
    n3 = [st[k][2] for k in range(3)]
    t['3_first_second_third.tsv'] = [['which_conviction_of_the_person', 'convictions', 'percent_of_all_convictions']] + [
        [w, c, pc(c)] for w, c in zip(('first', 'second', 'third', 'fourth or later'), n3 + [after(3, st)])]
    t['4_if_everybody_stopped_after.tsv'] = [['stopped_after_conviction_number', 'people_stopped', 'of_them_with_no_further_conviction_by_2004', 'convictions_prevented', 'percent_of_all_convictions', 'the_study_prints', 'percent_the_study_prints']] + [
        [n, st[n - 1][2], st[n - 1][1], after(n, st), pc(after(n, st)), st[n - 1][4], pc(st[n - 1][4])] for n in range(1, 11)]
    r1 = rows1(); a = sum(r1['all'])
    t['5_the_one_percent.tsv'] = [['of_the_people_with_three_or_more', 'people', 'percent']] + [[k, sum(v), pc(sum(v), a)] for k, v in r1.items()]
    t['6_philadelphia_1958.tsv'] = [['what', 'number', 'percent']] + [['boys in the study', 13160, ''], ['boys with five or more offenses on file by 17', 982, pc(982, 13160)],
        ['their share of all recorded offenses', 9240, 61], ['their share of the homicides', '', 61], ['their share of the rapes', '', 75], ['their share of the robberies', '', 73], ['their share of the aggravated assaults', '', 65]]
    t['7_four_groups.tsv'] = [['violent_convictions_a_person', 'people', 'percent_of_the_people', 'convictions', 'percent_of_the_convictions']] + [
        [k, n, f'{100 * n / EVERYBODY:.4f}', c, f'{100 * c / all_:.4f}'] for k, n, c in groups(st) + [('all', EVERYBODY, all_)]]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def check():
    bad = 0
    def ok(what, a, b=True):
        nonlocal bad; good = a == b; bad += not good; print('OK  ' if good else 'BAD ', what, '' if a is True else a, '' if good else f'wanted {b}')
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    st = study(); all_ = st[0][3]
    ok('people add up from below in every row', all(a[2] - b[2] == a[1] for a, b in zip(st, st[1:])))
    ok('convictions add up from below in every row', all(a[3] - b[3] == a[0] * a[1] for a, b in zip(st, st[1:])))
    ok("the study's percent of everybody is ours, cut or rounded", all(abs(100 * r[2] / EVERYBODY - r[5]) < .01 for r in st))
    ok("the study's 'preventive potential' is the whole count of those with one more, their first ones too", all(a[4] == b[3] for a, b in zip(st, st[1:])))
    # a second way: a list with one entry a person
    people = [k for k, n in ((r[0], r[1]) for r in st[:-1]) for _ in range(n)]; top = st[-1]
    ok('second way: people with three or more', sum(k >= 3 for k in people) + top[1], 24342)
    ok('second way: their convictions', sum(k for k in people if k >= 3) + top[3], 148168)
    ok('second way: after the third', sum(k - 3 for k in people if k > 3) + top[3] - 3 * top[1], 75142); ok('first way', after(3, st), 75142)
    ok('first, second, third and later make all', st[0][2] + st[1][2] + st[2][2] + after(3, st), all_)
    r1 = rows1(); ok('table 1: men and women make all', tuple(map(sum, zip(r1['male'], r1['female']))), r1['all'])
    ages = [sum(v) for k, v in r1.items() if k.startswith('first')]; ok('table 1: three ages make all', sum(ages), 24342)
    ok('table 1: groups as in table 2', r1['all'], (st[2][2] - st[10][2], st[10][2]))
    p = lambda a, b=all_: f'{round(100 * a / b)}%'
    chance = p(by_chance(EVERYBODY / 100, all_)); f = lambda n: f'{n:,}'
    R = read(f'{ROOT}/README.md'); A = read(f'{ROOT}/ALT.txt'); A2 = read(f'{ROOT}/ALT__v2.txt').strip(); alt2 = A2.replace('"', "'")
    ok('README: the card with bars has the words of ALT__v2.txt', f'![{alt2}](CARD__v2.png)' in R)
    head = re.sub(r'\]\([^)]*\)', ']', R.split('| Violent convictions a person')[0].replace(alt2, ''))      # without the addresses of the links
    numbers = lambda t: re.findall(r'\d[\d,.]*\d%?|\d%?', t); T3, V, C, N = p(st[2][2], EVERYBODY), p(st[2][3]), p(after(3, st)), p(EVERYBODY - st[0][2], EVERYBODY); M = f'{EVERYBODY / 1e6:.1f}'
    ok('README, every number above the first table, in order', numbers(head), [T3, V, '1958', '1980', '15', M, '1973', '2004', f(st[2][2]), T3, f(st[2][3]), f(all_), V, '2004', N, C, p(st[0][2]), '568', T3, V, p(st[0][2], EVERYBODY), N])
    two = next((l for l in R.split('\n') if l.startswith('**The two sums:**')), '')
    ok('README, the line with the two sums, in order', numbers(two), [C, f(st[3][3]), '3', f(st[3][2]), f(after(3, st)), f(all_), p(st[2][4]), f(st[2][4]), f(all_), f(st[3][2])])
    def row(name, want):
        l = next((l for l in R.split('\n') if l.startswith('| ' + name + ' |')), ''); ok('README row ' + name, [c.strip() for c in l.split('|')[2:-1]], want)
    row('None', [f(EVERYBODY - st[0][2]), f'{100 * (EVERYBODY - st[0][2]) / EVERYBODY:.1f}%', '0', '0%'])
    for n, lo, hi in (('1', 1, 2), ('2', 2, 3), ('3 to 10', 3, 11), ('11 to 80', 11, None)):
        a, b = st[lo - 1], (st[hi - 1] if hi else (0, 0, 0, 0)); q, c = a[2] - b[2], a[3] - b[3]; row(n, [f(q), f'{100 * q / EVERYBODY:.1f}%', f(c), f'{100 * c / all_:.1f}%'])
    for n in (1, 2, 3): row(('First', 'Second', 'Third')[n - 1], [f(st[n - 1][2]), f(st[n - 1][1]), f(after(n, st)), p(after(n, st)), p(st[n - 1][4])])
    ok('README: chance', f'{chance} of the convictions' in R)
    sent = read(f'{S}/philadelphia_1958_sentences.txt'); ok('Philadelphia: numbers are in the sentences', all(x in sent for x in ('982', '7.5 percent', '9,240', '61 percent of all', '61 percent of homicides', '75 percent of rapes', '73 percent of robberies', '65 percent of aggravated', '13,160')))
    ok('ALT, every number in order', numbers(A), [T3, V, '1958', '1980', '15', M, T3, V, f'{100 * st[0][2] / EVERYBODY:.1f}%', N, C, '1973', '2004', '2014', '2', C])
    G = groups(st); one = lambda a, b: f'{100 * a / b:.1f}%' if a else '0%'
    ok('the four groups make all people and all convictions', (sum(g[1] for g in G), sum(g[2] for g in G)), (EVERYBODY, all_))
    ok('ALT__v2, every number in order', numbers(A2), [T3, V, N, '1973', '2004', M, '1958', '1980', '15'] + [x for k in (3, 2, 1, 0) for x in (one(G[k][1], EVERYBODY), one(G[k][2], all_))] + [C, '2014', '2'])
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

def papers(folder):
    def flat(s):
        s = s.replace('\u2019', "'").replace('\u2013', '-').replace('\u2014', '-'); return re.sub(r'[^a-z0-9]', '', s.lower())
    pdf = lambda n, lay=False, *a: subprocess.run(['pdftotext', *(['-layout'] if lay else []), *a, os.path.join(folder, n), '-'], capture_output=True, text=True, check=True).stdout
    bad = 0
    def ok(w, g): nonlocal bad; bad += not g; print('OK  ' if g else 'BAD ', w)
    t = pdf('falk2014.pdf', True); ok('table 2, line for line', all(l in t for l in read(f'{S}/falk_2014_table_2.txt').split('\n')))
    fl = flat(pdf('falk2014.pdf')); ok('the size of the study', '2393765' in fl)
    for l in read(f'{S}/falk_2014_sentences.txt').strip().split('\n'): ok('study, ' + l[:70], flat(l.split(' | ', 1)[1]) in fl)
    raw = pdf('falk2014.pdf'); r = csv.DictReader(open(f'{S}/falk_2014_table_1_rows.tsv', encoding='utf-8'), delimiter='\t')
    ok('table 1, every number', all(f'{int(v):,}' in raw for x in r for k, v in x.items() if k != 'row'))
    two = flat(pdf('ncj99854.pdf')), flat(pdf('ncj96012.pdf'))
    for l in read(f'{S}/philadelphia_1958_sentences.txt').strip().split('\n'):
        a, b = l.split(' | ', 1); want = flat(b); src = two[0] if a.startswith('1985') else two[1]; words = [flat(w) for w in b.split()]
        hit = want in src
        if not hit: hit = sum(w in src for w in words) / len(words) > .97; a += ' (the scan reads some letters wrong: compared word by word)'
        ok(a + ' ' + b[:50], hit)
    print('PAPERS OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
    print('tables written')
