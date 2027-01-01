#!/usr/bin/env python3
"""The FBI's count of Moscow's cash: makes the tables from the passages and the price index in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the numbers of the cards; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Q = {r['key']: r for r in rows('passages.tsv')}
CPI = {int(r['year']): float(r['consumer_price_index_1982_84_is_100']) for r in rows('price_index.tsv')}
def money(key, nth=0):
    """the nth dollar amount that the passage prints"""
    n, m = re.findall(r'\$([\d,]+(?:\.\d+)?)( million)?', Q[key]['word_for_word'])[nth]; return round(float(n.replace(',', '')) * (1e6 if m else 1))
# key, when, what the article says of the number
STEPS = [('solo_1959', 'May 1959', 'some'), ('solo_1960', 'September 1960', 'from the Soviets alone'), ('solo_1963', 'September 1963', ''), ('solo_1965', 'mid-1965', ''), ('solo_1968', 'April 1968', ''), ('solo_total', 'in all', 'more than')]
TOTAL = [(k, when, money(k), note) for k, when, note in STEPS]
LAST = 1980  # the year in which Jack Childs died
def floor_2026():
    """the least that the whole sum can be worth in dollars of 2026: all money to April 1968 at the prices of 1968, all the rest at the prices of 1980"""
    a = money('solo_1968'); b = money('solo_total') - a; x, y = a * CPI[2026] / CPI[1968], b * CPI[2026] / CPI[LAST]; return a, b, round(x), round(y), round(x + y)
def tables():
    a, b, x, y, z = floor_2026()
    T = {'1_running_count_of_soviet_cash.tsv': [['count_as_of', 'dollars_of_the_day', 'the_article_says', 'page']] + [[w, n, note, Q[k]['page']] for k, w, n, note in TOTAL],
         '2_floor_in_dollars_of_2026.tsv': [['part', 'dollars_of_the_day', 'prices_of', 'index_then', 'index_2026', 'dollars_of_2026'], ['to April 1968', a, 1968, CPI[1968], CPI[2026], x], ['after April 1968', b, LAST, CPI[LAST], CPI[2026], y], ['all', a + b, '', '', '', z]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def shown(key): n = money(key); return {'solo_1959': f'about ${n:,}', 'solo_1968': f'${n / 1e6:.2f} million', 'solo_total': f'more than ${n / 1e6:.0f} million'}.get(key, f'${n:,}')
def page_rows(): return [f'| {w} | {shown(k)} | {Q[k]["page"]} |' for k, w, _, _ in TOTAL]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read().splitlines()
    ok('rows of the table on the page', [l for l in page if re.match(r'\| (May|September|mid|April|in all)', l)] == page_rows())
    ok('the six numbers', [t[2] for t in TOTAL], [166000, 519885, 1641385, 3257463, 5780000, 28000000])
    ok('the count only rises', all(a[2] < b[2] for a, b in zip(TOTAL, TOTAL[1:])))
    ok('September 1960: Soviet and Chinese money = paid out + held by Jack + held by Morris', money('solo_1960') + money('solo_1960', 1), sum(money('solo_1960', i) for i in (2, 3, 4)))
    ok('$50,000 in $20 bills', money('solo_courier') // money('solo_courier', 1), 2500)
    ok('floor in dollars of 2026', floor_2026()[4], 145192616)
    ok('price index 1968, 1980, 2026', [CPI[y] for y in (1968, 1980, 2026)], [34.8, 82.4, 333.2])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    print(floor_2026())
