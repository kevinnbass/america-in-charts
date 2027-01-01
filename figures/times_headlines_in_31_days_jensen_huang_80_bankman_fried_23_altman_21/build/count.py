#!/usr/bin/env python3
"""Headlines of The New York Times with one man's name, 31 days each: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the README and the numbers in words; exit 1 on any difference"""
import csv, os, re, sys
from collections import Counter
from datetime import date, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
ROWS, DAYS, CO = tsv('headlines.tsv'), tsv('all_headlines_by_day.tsv'), tsv('name_or_company.tsv')
# the day he went, by the headlines of that day: Huang resigned, Altman was ousted, Bankman-Fried resigned
MEN = {'Huang': ('2026-10-28', '2026-11-11', r'Huang|Jensen'), 'Bankman-Fried': ('2022-11-08', '2022-11-11', r'Bankman-Fried|SBF|S\.B\.F\.'), 'Altman': ('2023-11-16', '2023-11-17', r'Altman')}
FIRM = {'Huang': r'\bNvidia\b', 'Bankman-Fried': r'\bFTX\b|\bAlameda\b', 'Altman': r'\bOpen ?AI\b|\bChatGPT\b'}
ELECTION = ('2026-11-03', '2022-11-08')
# THE RULE OF THE KINDS: a headline goes to the first kind whose words stand in it; nothing but the headline is read
KINDS = [('leather jacket, TV comedians, plaque', r"Leather Jacket|S\.N\.L\.|Jimmy Kimmel|Seth Meyers|Plaque"),
         ('a spy or spying', r'\bSpy\b|Spying|Espionage'),
         ('wife, daughter, therapy', r'\bWife\b|Daughter|Therapy'),
         ('his return, or Trump', r'Return|Reinstat|\bBack\b|Comeback|Too Big to Fire|Trump'),
         ('his leaving', r"Resign|Is Out at|\bFall\b|Downfall|Ousted|\bExit\b|\bGone\b|Replac|Brought Down|Writing on the Wall|Future as CEO"),
         ('everything else', r'')]
def kind(h): return next(k for k, rx in KINDS if re.search(rx, h))
def of(b, videos=False): return [r for r in ROWS if r['boss'] == b and (videos or r['kind'] != 'video')]
def span(a, n): a = date.fromisoformat(a); return [str(a + timedelta(i)) for i in range(n)]
def within(b, a, n): d = set(span(a, n)); return sum(r['day'] in d for r in of(b))
def pages(b, without=()): return sum(int(d['headlines_on_that_day_page_without_videos']) for d in DAYS if d['boss'] == b and d['day'] not in without)
def best(b): return max((within(b, a, 7), a) for a in span(MEN[b][0], 25))
BY_KIND = Counter(kind(r['headline']) for r in of('Huang'))
def tables():
    sm = [['man', 'first_day', 'last_day', 'headlines_without_videos', 'headlines_with_videos', 'all_headlines_on_the_31_day_pages', 'share_percent', 'share_percent_without_election_day', 'fullest_7_days', 'fullest_7_days_begin', 'first_7_days_from_the_day_he_went', 'first_14_days_from_the_day_he_went']]
    for b, (a, w, _) in MEN.items():
        n = len(of(b)); e = set(ELECTION); m = sum(r['day'] not in e for r in of(b))
        sm.append([b, a, span(a, 31)[-1], n, len(of(b, True)), pages(b), f'{100 * n / pages(b):.2f}', f'{100 * m / pages(b, e):.2f}', *best(b), within(b, w, 7), within(b, w, 14)])
    dy = [['day_of_31', 'huang', 'bankman_fried', 'altman']] + [[i + 1] + [within(b, span(MEN[b][0], 31)[i], 1) for b in MEN] for i in range(31)]
    h = ['man', 'day', 'section', 'headline', 'address', 'kind_for_huang']
    al = [h] + [[b, r['day'], 'opinion' if r['kind'] == 'opinion' else 'other', r['headline'], r['address'], kind(r['headline']) if b == 'Huang' else ''] for b in MEN for r in of(b)]
    t = {'1_three_men_31_days.tsv': sm, '2_day_by_day.tsv': dy, '3_huang_headlines_by_kind.tsv': [['kind', 'headlines']] + [[k, BY_KIND[k]] for k, _ in KINDS], '4_all_124_headlines.tsv': al}
    t['5_name_or_company.tsv'] = [['man_or_company', 'headlines_with_the_name', 'headlines_with_the_company_only', 'together']] + [[b, sum(r['what'] == 'name' for r in CO if r['boss'] == b), sum(r['what'] != 'name' for r in CO if r['boss'] == b), sum(r['boss'] == b for r in CO)] for b in MEN]
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def readme_rows(): return [f"| {r['day']} | [{r['headline']}]({r['address']}) | {kind(r['headline']) if b == 'Huang' else ''} |" for b in MEN for r in of(b)]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read().split('\n')
    ok('every headline stands in the README, and no other', [l for l in readme if re.match(r'\| 20\d\d-', l)] == readme_rows())
    ok('without videos', [len(of(b)) for b in MEN], [80, 23, 21]); ok('with videos', [len(of(b, True)) for b in MEN], [100, 24, 22])
    ok('all headlines on the pages', [pages(b) for b in MEN], [5248, 4883, 3965])
    ok('31 days each, none missing', all([d['day'] for d in DAYS if d['boss'] == b] == span(MEN[b][0], 31) for b in MEN))
    ok('every headline inside its 31 days', all(r['day'] in span(MEN[r['boss']][0], 31) for r in ROWS))
    ok('the name is in every headline', all(re.search(MEN[r['boss']][2], r['headline']) for r in ROWS))
    ok('name or company, together', [sum(r['boss'] == b for r in CO) for b in MEN], [135, 52, 50])
    ok('the rows with the name are the same headlines', all({r['address'] for r in CO if r['boss'] == b and r['what'] == 'name'} == {r['address'] for r in of(b)} for b in MEN))
    ok('the company stands in every other row', all(re.search(FIRM[r['boss']], r['headline']) for r in CO if r['what'] != 'name'))
    ok('every address once', len({r['address'] for r in ROWS}), len(ROWS))
    ok('share in percent', [f'{100 * len(of(b)) / pages(b):.2f}' for b in MEN], ['1.52', '0.47', '0.53'])
    ok('fullest 7 days', [best(b) for b in MEN][0], (45, '2026-11-09')); ok('7 days from the day he went', [within(b, MEN[b][1], 7) for b in MEN], [38, 4, 18]); ok('14 days', [within(b, MEN[b][1], 14) for b in MEN], [63, 8, 20])
    tm = tsv('techmeme_november_2026_by_newsroom.tsv'); H, N = 'headlines_that_name_huang', 'headlines_on_nine_tech_companies'; t = next(r for r in tm if r['newsroom'] == 'The New York Times')
    ok('Techmeme, November 2026: newsrooms, the Times by number and by share', [len(tm), int(t[H]), int(t[N]), 1 + sum(int(r[H]) > int(t[H]) for r in tm), 1 + sum(int(r[H]) / int(r[N]) > int(t[H]) / int(t[N]) for r in tm)], [35, 26, 76, 11, 23]); ok('every place', all(int(r['place_by_number']) == 1 + sum(int(q[H]) > int(r[H]) for q in tm) and int(r['place_by_share']) == 1 + sum(int(q[H]) / int(q[N]) > int(r[H]) / int(r[N]) for q in tm) for r in tm))
    ok('Huang by kind', [BY_KIND[k] for k, _ in KINDS], [6, 6, 3, 25, 22, 18])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
