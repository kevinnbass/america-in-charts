#!/usr/bin/env python3
"""Kindergarten in 1998 and 2010, and the full day in 1970 and 2024: makes the tables from sources/ and checks the numbers of the page and the cards (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares; exit 1 on any difference"""
import csv, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
T = tsv('kindergarten_teachers_1998_2010.tsv'); K = {r['key']: (int(r['percent_1998']), int(r['percent_2010'])) for r in T}
A = tsv('full_answers.tsv')
def answers(q, *which): r = [x for x in A if x['question'].startswith(q) and x['answer'] in which]; assert len(r) == len(which); return tuple(sum(int(x[c] or 0) for x in r) for c in ('percent_1998', 'percent_2010'))
def sheet():
    """rows of the Census workbook: {cell: value}"""
    z = zipfile.ZipFile(f'{ROOT}/sources/census_table_3_october_2024.xlsx'); un = lambda s: re.sub(r'<[^>]+>', '', s)
    S = [un(x) for x in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode(), re.S)]; x = z.read('xl/worksheets/sheet1.xml').decode(); o = {}
    for ref, att, body in re.findall(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)', x, re.S):
        v = re.search(r'<v>(.*?)</v>', body or '')
        if v: o[ref] = S[int(v.group(1))] if 't="s"' in att else v.group(1)
    return o
def full_2024():
    """(all, part-day, full-day) in kindergarten, thousands: the three columns under 'Enrolled in kindergarten', 'Total', in the first row of numbers"""
    o = sheet(); head = [c for c, v in o.items() if v == 'Enrolled in kindergarten']; assert len(head) == 1
    col = re.sub(r'\d', '', head[0]); num = lambda c: sum((ord(ch) - 64) * 26 ** i for i, ch in enumerate(reversed(c))); let = lambda n: (let((n - 1) // 26) if n > 26 else '') + chr((n - 1) % 26 + 65)
    row = min(int(c[1:]) for c, v in o.items() if re.fullmatch(r'A\d+', c) and v.strip() == 'Total' and int(c[1:]) > int(re.sub(r'\D', '', head[0])))
    return tuple(int(float(o[let(num(col) + i) + str(row)])) for i in range(3))
def full_1970(): r = tsv('census_kindergarten_1970.tsv')[0]; return int(r['enrolled_thousands']), int(r['full_day_thousands'])
def share(a, b): return 100 * b / a
def tables():
    a, f = full_1970(); n, p, g = full_2024()
    t = {'1_kindergarten_teachers_1998_and_2010.tsv': [['what', 'percent_of_teachers_1998', 'percent_of_teachers_2010', 'points', 'where']] + [[r['what'], *K[r['key']], K[r['key']][1] - K[r['key']][0], r['where']] for r in T],
         '2_full_day_kindergarten_1970_and_2024.tsv': [['october', 'in_kindergarten_thousands', 'full_day_thousands', 'full_day_percent'], [1970, a, f, f'{share(a, f):.1f}'], [2024, n, g, f'{share(n, g):.1f}']]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('every row of table 1 stands on the page', [r['key'] for r in T if f"| {K[r['key']][0]} | {K[r['key']][1]} |" not in page], [])
    ok('play corner, sand table, dinosaurs, reading', [K[k] for k in ('play', 'sand', 'dinosaurs', 'reading')], [(87, 58), (49, 24), (68, 33), (31, 80)])
    ok('reading: agree + strongly agree in the full answers', answers('Most children', 'Agree', 'Strongly agree'), K['reading'])
    ok('choice: one hour + two hours + three or more in the full answers', answers('Time a day', 'About 1 hour', 'About 2 hours', '3 hours or more'), K['choice_all'])
    ok('recess: daily in the full answers', answers('Days with recess', 'Daily'), K['recess'])
    ok('standardized tests at least once a month in 2010', answers('How often', 'Once or twice a month', 'At least weekly')[1], 29)
    ok('answers on tests make 100', answers('How often', 'Never', '1 or 2 times per year', 'Once or twice a month', 'At least weekly')[1], 100)
    a, f = full_1970(); n, p, g = full_2024()
    ok('1970: thousands', (a, f), (3183, 427)); ok('1970: public + private', tuple(sum(int(r[c]) for r in tsv('census_kindergarten_1970.tsv')[1:]) for c in ('enrolled_thousands', 'full_day_thousands')), (a, f))
    ok('2024: thousands', (n, p, g), (3821, 562, 3259)); ok('2024: part-day + full-day', p + g, n)
    ok('full day, percent', (round(share(a, f), 1), round(share(n, g), 1)), (13.4, 85.3))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
