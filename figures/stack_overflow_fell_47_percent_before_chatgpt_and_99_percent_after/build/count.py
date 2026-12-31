#!/usr/bin/env python3
"""Stack Overflow's questions by month: makes the tables from the saved counts and tests the numbers of this page.
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            rebuilds five tables; compares monthly counts with the saved API replies and, through 2022, with the dump;
                                            checks sets of figures in the opening and first table of README.md and looks for five figures in ALT.txt
  python3 build/count.py --papers FOLDER    counts again from the whole saved papers
Reads only this folder, and FOLDER when one is named."""
import csv, json, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, T = os.path.join(ROOT, 'sources'), os.path.join(ROOT, 'tables')
read = lambda p: open(p, encoding='utf-8', errors='replace').read()
PEAK, LAUNCH, LAST, DUMP_LAST = '2014-03', '2022-11', '2026-10', '2026-09'
fall = lambda a, b: 100 * (a - b) / a
api = lambda: {r['month']: int(r['questions']) for r in csv.DictReader(open(f'{S}/monthly-questions.csv', encoding='utf-8'))}
num = lambda s: int(float(s)) if s else None
def dump():
    rows = list(csv.DictReader(open(f'{S}/dump_stack_overflow_by_month.tsv', encoding='utf-8'), delimiter='\t'))
    return {r['month']: num(r['questions']) for r in rows}, {r['month']: num(r['questions_with_deleted']) for r in rows if r['questions_with_deleted']}
def year(d, end):                                                    # the twelve months that end with `end`
    k = sorted(d); i = k.index(end); return sum(d[m] for m in k[i - 11:i + 1]) if i >= 11 else None
def busiest(d): return max((m for m in sorted(d) if year(d, m)), key=lambda m: year(d, m))
def trend(d, a, b, to):                                              # a straight line through the logarithms of the monthly question counts from a to b, carried on
    k = sorted(d); y = [math.log(d[m]) for m in k[k.index(a):k.index(b) + 1]]; n = len(y); mx, my = (n - 1) / 2, sum(y) / n
    s = sum((i - mx) * (v - my) for i, v in enumerate(y)) / sum((i - mx) ** 2 for i in range(n)); return math.exp(my + s * (k.index(to) - k.index(a) - mx))
MONEY = [('year to March 2025', 115, -22), ('year to March 2026', 129, 1), ('six months to September 2025', 65, 3), ('six months to September 2026', 57, 5)]   # printed in the owner's reports
CHEGG = [('2022', '8.2', '+5'), ('2024', '6.6', '-14')]
def ways():
    q = api(); u, w = dump(); b = busiest(q); u2 = {m: v for m, v in u.items() if m >= '2008-08'}; bw = max(w, key=w.get); yw = {m: w[m] for m in w}; by = busiest(yw)
    return [('one month, still on the site, from the peak', PEAK, q[PEAK], q[LAUNCH], LAST, q[LAST]),
            ('one month, still on the site, the other count', PEAK, u2[PEAK], u2[LAUNCH], DUMP_LAST, u2[DUMP_LAST]),
            ('twelve months, still on the site, from the busiest twelve', b, year(q, b), year(q, LAUNCH), LAST, year(q, LAST)),
            ('one month, with deleted ones, from March 2017', '2017-03', w['2017-03'], w[LAUNCH], DUMP_LAST, w[DUMP_LAST]),
            ('one month, with deleted ones, from their highest since 2017', bw, w[bw], w[LAUNCH], DUMP_LAST, w[DUMP_LAST]),
            ('twelve months, with deleted ones, from their busiest since 2017', by, year(yw, by), year(yw, LAUNCH), DUMP_LAST, year(yw, DUMP_LAST))]
def tables():
    q = api(); u, w = dump(); t = {}
    t['1_questions_by_month.tsv'] = [['month', 'still_on_the_site_nov_28_2026', 'still_on_the_site_sep_30_2026', 'with_deleted_ones']] + [[m, q.get(m, ''), u.get(m, ''), w.get(m, '')] for m in sorted(set(q) | set(u))]
    t['2_the_fall_counted_six_ways.tsv'] = [['how', 'from', 'questions_then', 'questions_november_2022', 'fall_before_percent', 'last_month', 'questions_last', 'fall_after_percent']] + [
        [h, a, x, y, f'{fall(x, y):.1f}', c, z, f'{fall(y, z):.1f}'] for h, a, x, y, c, z in ways()]
    t['3_twelve_month_totals.tsv'] = [['twelve_months_ending', 'questions_still_on_the_site']] + [[m, year(q, m)] for m in sorted(q) if year(q, m)]
    t['4_company_money_million_dollars.tsv'] = [['period', 'revenue', 'adjusted_operating_result']] + [list(r) for r in MONEY]
    t['5_chegg_subscribers_million.tsv'] = [['year', 'subscribers', 'change_on_the_year_before_percent']] + [list(r) for r in CHEGG]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
BAD = 0
def ok(what, a, b=True):
    global BAD; g = a == b; BAD += not g; print('OK  ' if g else 'BAD ', what, '' if a is True else a, '' if g else f'wanted {b}')
def check():
    q = api(); u, w = dump()
    for n, x in tables().items(): ok('table made again, same text: ' + n, os.path.exists(f'{T}/{n}') and read(f'{T}/{n}') == x)
    ok('March 2014 is the highest month', max(q, key=q.get), PEAK); ok('October 2026 is the lowest month', min(q, key=q.get), LAST)
    ok('no month since the peak lower than September 2022 before the launch', min((q[m], m) for m in q if PEAK <= m <= LAUNCH)[1], '2022-09')
    ok('the two counts agree within 0.01 percent in every month to 2022', all(abs(q[m] - u[m]) <= max(2, .0001 * q[m]) for m in q if m < '2023'))
    raw = {}
    for l in read(f'{S}/api-responses.jsonl').splitlines():
        r = json.loads(l)
        if re.fullmatch(r'\d{4}-\d\d', r['key']): raw[r['key']] = json.loads(r['body'])['total']
    ok("every month equals the saved answer of the site's own service", all(raw[m] == v for m, v in q.items()))
    R, A = read(f'{ROOT}/README.md'), read(f'{ROOT}/ALT.txt'); top = R.split('![')[0]; row = {l.split('|')[1].strip(): l for l in R.split('\n') if l.startswith('| ')}
    p = lambda a, b: f'{fall(a, b):.0f}%'
    want = [p(q[PEAK], q[LAUNCH]), p(q[LAUNCH], q[LAST]), f'{q[PEAK]:,}', f'{q[LAUNCH]:,}', f'{q[LAST]:,}']
    nums = lambda s: sorted(set(re.findall(r'\d[\d,]*\d%?|\d%', re.sub(r'\b(20\d\d|30)\b', '', s))))
    ok('the first lines of README hold these numbers and no other', nums(top), sorted(set(want)))
    ok('ALT.txt holds them', [x for x in want if x not in A], [])
    for (h, a, x, y, c, z), n in zip(ways(), ('One month, from the peak', 'The same from the public dump', 'Twelve months, from the busiest twelve', 'One month with deleted ones, from March 2017', 'One month with deleted ones, from May 2020', 'Twelve months with deleted ones, from 2017')):
        ok('README row: ' + n, nums(row.get(n, '')), sorted({f'{x:,}', f'{y:,}', p(x, y), f'{z:,}', p(y, z)}))
    print('CHECK OK' if not BAD else f'{BAD} BAD'); return BAD
def papers(F):
    import html
    q = api(); u, w = dump(); tx = lambda f: ' '.join(html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', read(f'{F}/{f}')))).split())
    pdf = lambda f: ' '.join(subprocess.run(['pdftotext', '-layout', f'{F}/{f}', '-'], capture_output=True, text=True, check=True).stdout.split())
    r = {x['period'][:7]: x for x in csv.DictReader(open(f'{F}/dump_2026q3_site_month.csv', encoding='utf-8')) if x['site'] == 'stackoverflow.com'}
    ok('dump: every month again', all(int(r[m]['questions']) == v for m, v in u.items()) and len(r) == len(u)); ok('dump: with deleted ones', all(num(r[m]['questions_incl_deleted']) == v for m, v in w.items()))
    ok('service: every month again', {json.loads(l)['key']: json.loads(json.loads(l)['body'])['total'] for l in read(f'{F}/stack_exchange_api_responses.jsonl').splitlines() if l[8:12].isdigit()}.items() >= q.items())
    a, b = pdf('prosus_fy26_booklet.pdf'), pdf('prosus_hy27_statements.pdf')
    ok('owner: 115 and 129, up 12', 'Stack Overflow 115 – – – 14 129 12 12' in a); ok('owner: result -22 and 1', 'Stack Overflow (22) – – (1) 24 1' in a)
    ok('owner: 65 and 57, down 12', 'Stack Overflow 65 – – 1 (9) 57 (14) (12)' in b); ok('owner: result 3 and 5', 'Stack Overflow 3 – – – 2 5' in b)
    ok('owner: generative AI', all(x in a for x in ('primarily related to Stack Overflow', 'caused by generative AI'))); ok('owner: 280 million', 'primarily relating to Stack Overflow of US$280m' in b)
    ok('Copilot, June 29, 2021', 'June 29, 2021' in tx('github_copilot_2021.html') and 'technical preview of GitHub Copilot' in tx('github_copilot_2021.html'))
    ok('company blog, 2018', bool(re.search(r'April 26, 2018.*Too many people experience Stack Overflow\S* as a hostile or elitist place', tx('stack_overflow_blog_2018.html'))))
    ok('study, 25 percent', "25% reduction in user activity on the popular programming Q&A site within six months of ChatGPT's release" in tx('inet_oxford_2024.html').replace('\u2019', "'"))
    e = pdf('arxiv_2307_07367.pdf'); ok('study, the forums it compares', 'its Russian and Chinese counterparts, where access to ChatGPT is limited, and to similar forums for mathematics, where ChatGPT is less capable' in e and 'two mathematics Q&A' in e)
    c, d = tx('chegg_release_2022.html'), tx('chegg_release_2024.html'); ok('Chegg 2022 and 2024', bool(re.search(r'8\.2 million ?: number of Chegg Services subscribers, an increase of 5%', c) and '6.6 million Subscription Services subscribers, a decrease of 14%' in d))
    ok('Chegg, last quarter of 2022', bool(re.search(r'5\.0 million ?: number of Chegg Services subscribers, an increase of 8% year-over-year Full Year 2022', c)))
    ok('launch day', '30 November 2022' in tx('datahub_blog.html'))
    print('PAPERS OK' if not BAD else f'{BAD} BAD'); return BAD
if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    os.makedirs(T, exist_ok=True)
    for n, x in tables().items(): open(f'{T}/{n}', 'w', encoding='utf-8').write(x)
