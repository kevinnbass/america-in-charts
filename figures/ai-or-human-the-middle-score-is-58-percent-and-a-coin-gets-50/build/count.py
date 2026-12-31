#!/usr/bin/env python3
"""Counts the share of right guesses in every test of tables/1_tests.tsv and the middle score of all.

python3 build/count.py                 prints the counts and writes tables/3_counts.tsv
python3 build/count.py --check         counts again and compares with tables/1_tests.tsv, tables/3_counts.tsv,
                                       ALT.txt and README.md (what it covers there stands in "How to check"); ends with 1 on any difference
python3 build/count.py --papers FOLDER looks up each passage of tables/2_passages.tsv in the saved papers (needs pdftotext)

How a share is made from what the paper gives (column what_the_paper_gives):
  given X             the paper's own overall share
  right A of B        A right answers of B
  human X ai Y        share right on texts by people and on texts by AI: the average of the two, so that a coin gets 50
  mean X Y ...        several equal groups: their plain average (numbers below 1 are shares of 1)
  weighted XxN ...    several groups: average weighted by N readers
The middle score is the median. With an even number of tests it is the average of the two in the middle.
"""
import csv, html, os, random, re, statistics, subprocess, sys
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T1, T2, T3 = (os.path.join(ROOT, 'tables', n) for n in ('1_tests.tsv', '2_passages.tsv', '3_counts.tsv'))


def rows(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def share(text):
    kind, *v = text.split()
    if kind == 'given':
        return F(v[0])
    if kind == 'right':
        return F(100 * int(v[0]), int(v[2]))
    if kind == 'human':
        return (F(v[0]) + F(v[2])) / 2
    if kind == 'mean':
        x = [F(a) * (100 if F(a) < 1 else 1) for a in v]
        return sum(x) / len(x)
    if kind == 'weighted':
        q = [tuple(F(b) for b in a.split('x')) for a in v]
        return sum(a * b for a, b in q) / sum(b for _, b in q)
    raise SystemExit('unknown form: ' + text)


def shown(x, places=1):
    """Rounded, a half goes up."""
    n = int(x * 10 ** places + F(1, 2))
    return f'{n // 10 ** places}.{n % 10 ** places}' if places else str(n)


def counts(tests):
    out = []

    def add(name, some):
        s = sorted(share(t['what_the_paper_gives']) for t in some)
        out.append((name, len(s), shown(statistics.median(s)), sum(a < 50 for a in s), sum(a == 50 for a in s),
                    sum(a > 50 for a in s), sum(a >= 70 for a in s), shown(s[0]), shown(s[-1])))

    def many(t, col, n):
        return t[col].isdigit() and int(t[col]) >= n

    add('all tests', tests)
    for k in dict.fromkeys(t['kind'] for t in tests):
        add(k, [t for t in tests if t['kind'] == k])
    for y in sorted({t['year'] for t in tests}):
        add(y, [t for t in tests if t['year'] == y])
    add('whole paper read', [t for t in tests if t['read'] == 'paper'])
    add('summary read', [t for t in tests if t['read'] == 'summary'])
    add('at least 100 answers listed', [t for t in tests if many(t, 'answers', 100)])
    add('10 readers or more', [t for t in tests if many(t, 'readers', 10)])
    add('100 readers or more', [t for t in tests if many(t, 'readers', 100)])
    add('without Casal', [t for t in tests if t['key'] != 'casal'])
    return out


def middle(tests):
    return statistics.median(share(t['what_the_paper_gives']) for t in tests)


def spread(tests):
    """How far the middle score moves when the tests are drawn again at random, 20,000 times: the middle 95 percent."""
    s, r = [float(share(t['what_the_paper_gives'])) for t in tests], random.Random(1)
    m = sorted(statistics.median(r.choices(s, k=len(s))) for _ in range(20000))
    return f'{m[500]:.1f}% to {m[19499]:.1f}%'


HEAD = 'group\ttests\tmiddle_score\tbelow_50\texactly_50\tabove_50\tat_70_or_more\tlowest\thighest\n'


def listed(tests):
    """The lines of README.md that list the tests, lowest middle score of a kind first."""
    num = lambda v: f'{int(v):,}' if v.isdigit() else v
    kinds = sorted(dict.fromkeys(t['kind'] for t in tests), key=lambda k: middle([t for t in tests if t['kind'] == k]))
    return [f"| {k} | {t['year']} | {t['who_read']} | {num(t['readers'])} | {num(t['texts'])} | {t['share_right']}% "
            f"| [{t['author']}: {t['title']}]({t['address']}) |"
            for k in kinds for t in sorted((t for t in tests if t['kind'] == k), key=lambda t: share(t['what_the_paper_gives']))]


def alt(tests):
    """The text of ALT.txt."""
    c = {r[0]: r for r in counts(tests)}
    a, s, p, years = c['all tests'], c['Stories'], c['Poems'], sorted(t['year'] for t in tests)
    kinds = sorted(dict.fromkeys(t['kind'] for t in tests), key=lambda k: middle([t for t in tests if t['kind'] == k]))
    each = ', '.join(f"{k.replace('posts, other', 'posts and other').replace('N', 'n', 1) if k[0] == 'N' else k.lower()} {c[k][1]}" + (' tests' if k == kinds[0] else '')
                     for k in kinds)
    return (f'Dot chart: {a[1]} published blind tests from {years[0]} to {years[-1]}, one dot each, placed by the share of right guesses when readers '
            f'said "AI or human?". A dashed line marks a coin at 50 percent, a blue line the middle score at {shown(middle(tests), 0)} percent. '
            f'Rows by kind of text, lowest middle score first: {each}. {a[3]} tests lie below the coin, among them {s[3]} of the {s[1]} on stories '
            f'and {p[3]} of the {p[1]} on poems. {a[6]} lie at 70 percent or more.')


def check(tests):
    bad = []
    for t in tests:
        if t['share_right'] != shown(share(t['what_the_paper_gives'])):
            bad.append(f"tables/1_tests.tsv, {t['key']}: {t['share_right']}")
    want = HEAD + ''.join('\t'.join(map(str, r)) + '\n' for r in counts(tests))
    if open(T3, encoding='utf-8').read() != want:
        bad.append('tables/3_counts.tsv is not what the tests give')
    c = {r[0]: r for r in counts(tests)}
    a, last = c['all tests'], c['2026']
    mid, mid26 = shown(middle(tests), 0), shown(middle([t for t in tests if t['year'] == '2026']), 0)
    whole = open(os.path.join(ROOT, 'README.md'), encoding='utf-8').read()
    top = whole.split('\n## ')[0]
    for s in (f'# AI or human? Middle score: {mid}%. A coin gets 50%.', f'{a[1]} blind tests',
              f'The two middle scores average {shown(middle(tests), 2)}%, rounded to {mid}%.',
              f'In {a[3]} of them readers did worse than a coin', f'In {a[6]} they got 70% or more',
              f'The {last[1]} tests from 2026 have a middle score of {mid26}%', f'![{a[1]} dots', f'the middle score at {mid} percent',
              *(f'| {k} | {c[k][1]} | {c[k][2]}% | {c[k][3]} | {c[k][7]}% to {c[k][8]}% |' for k in dict.fromkeys(t['kind'] for t in tests)),
              f'| All | {a[1]} | {a[2]}% | {a[3]} | {a[7]}% to {a[8]}% |'):
        if s not in top:
            bad.append('README.md, first part, does not say: ' + s)
    allowed = {f'{mid}%', f'{shown(middle(tests), 2)}%', '50%', '70%', f'{mid26}%'} | {x + '%' for r in counts(tests)[:7] for x in (r[2], r[7], r[8])}
    for g in sorted(set(re.findall(r'\d[\d,.]*%', top)) - allowed):
        bad.append('README.md, first part, a share that is not counted here: ' + g)
    ints = {a[1], a[3], a[6], last[1], int(mid), 50, 2022, 2026} | {n for r in counts(tests)[1:7] for n in (r[1], r[3])}
    for g in sorted(set(re.findall(r'(?<![\d.,])\d+(?![\d.,]*%)(?![.,]?\d)', top)) - {str(n) for n in ints}):
        bad.append('README.md, first part, a number that is not counted here: ' + g)
    lines = [z for z in whole.split('\n') if re.match(r'\| [^|]+ \| 20\d\d \| ', z)]
    if lines != listed(tests):
        bad.append('README.md, the list of the tests is not tables/1_tests.tsv')
    if open(os.path.join(ROOT, 'ALT.txt'), encoding='utf-8').read().strip() != alt(tests):
        bad.append('ALT.txt is not what the tests give: ' + alt(tests))
    print('\n'.join('WRONG ' + b for b in bad) or f'OK: {len(tests)} tests, tables 1 and 3, ALT.txt, the first part of README.md and its list of tests agree')
    return 1 if bad else 0


def papers(folder):
    text, bad, p = {}, 0, rows(T2)
    for q in p:
        f = os.path.join(folder, q['file'])
        if f not in text:
            if f.endswith('.pdf'):
                t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True, errors='replace').stdout
            else:
                t = open(f, encoding='utf-8', errors='replace').read()
                if f.endswith('.html'):
                    t = html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', t)))
            text[f] = re.sub(r'\s+', ' ', t)
        if q['passage'] not in text[f]:
            bad += 1
            print('NOT THERE', q['key'], '|', q['passage'])
    print(f"{len(p) - bad} of {len(p)} passages of {len({q['key'] for q in p})} tests stand in the {len(text)} saved files")
    return 1 if bad else 0


def main(a):
    if a[:1] == ['--papers']:
        return papers(a[1])
    tests = rows(T1)
    if a == ['--check']:
        return check(tests)
    if a:
        raise SystemExit(__doc__)
    body = HEAD + ''.join('\t'.join(map(str, r)) + '\n' for r in counts(tests))
    open(T3, 'w', encoding='utf-8').write(body)
    print(body + 'drawn again at random, the middle score lies at ' + spread(tests))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
