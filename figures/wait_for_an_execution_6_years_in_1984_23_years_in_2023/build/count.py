#!/usr/bin/env python3
"""The wait for an execution: makes the tables from the official tables in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the cards' numbers; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def text(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def ints(s): return [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', s)]
def wait():
    """{year: (executions, average months since the last death sentence, or None)}"""
    o = {}
    for l in text('sources/bjs_2023_table_7.tsv').splitlines()[2:]:
        y, n, m = l.split('\t')
        if y != 'Total': o[int(y)] = (int(n), None if m == ':' else int(m))
    return o
def flow():
    """{year: (received under sentence of death, removed for any cause)}"""
    o = {}
    for l in text('sources/bjs_2023_appendix_table_2.txt').splitlines():
        if re.match(r'(19[7-9]\d|20[0-2]\d)\s', l):
            n = ints(l); assert len(n) in (3, 6), l
            for k in range(0, len(n), 3): o[n[k]] = (n[k + 1], n[k + 2])
    return o
NAMES = ['sentenced', 'executed', 'other_death', 'law_struck_down', 'conviction_overturned', 'sentence_overturned', 'commuted', 'other_or_unknown', 'still_under_sentence']
def fate():
    """{year of sentence or 'total': nine numbers} as of December 31, 2013"""
    o = {}
    for l in text('sources/bjs_2013_table_16.txt').splitlines():
        if re.match(r'\s*Total, ', l): o['total'] = ints(l.replace('1973–2013', ''))
        elif re.match(r'(19[7-9]\d|20[01]\d)\s', l): n = ints(l); o[n[0]] = n[1:]
    return o
def natural():
    return {int(r['year']): (int(r['executed']), int(r['natural_deaths'])) for r in csv.DictReader(text('sources/bjs_natural_deaths_notes.tsv').splitlines(), delimiter='\t')}
W, F, T, N = wait(), flow(), fate(), natural()
WAITS = {y: m for y, (n, m) in W.items() if m}
def outcome():
    """the closed sum for the second card"""
    t = T['total']; return {'courts': t[3] + t[4] + t[5], 'waiting': t[8], 'executed': t[1], 'died': t[2], 'commuted': t[6], 'other': t[7]}
def leaving(a=1977, b=2023): return sum(W.get(y, (0, 0))[0] for y in range(a, b + 1)), sum(F[y][1] for y in range(a, b + 1))
def tables():
    R = {'1_wait_from_last_death_sentence_to_execution_1977_2023.tsv': [['year', 'executions', 'average_months', 'average_years']] + [[y, n, m or 'fewer than 10 cases', f'{m / 12:.1f}' if m else ''] for y, (n, m) in W.items()],
         '2_received_removed_executed_1973_2023.tsv': [['year', 'received_under_sentence_of_death', 'removed_for_any_cause', 'of_these_executed']] + [[y, *F[y], W.get(y, (0, 0))[0]] for y in sorted(F)],
         '3_what_became_of_everyone_sentenced_1973_2013.tsv': [['year_of_sentence'] + NAMES + ['executed_percent']] + [[y] + v + [round(100 * v[1] / v[0])] for y, v in T.items()],
         '4_executed_and_died_of_natural_causes.tsv': [['year', 'executed', 'died_of_natural_causes']] + [[y, *v] for y, v in N.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in R.items()}
def page_rows():
    return [f'| {y} | {n} | {m} | {m / 12:.1f} |' for y, (n, m) in W.items() if m] + [f'| {y} | {a} | {b} |' for y, (a, b) in N.items()]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got if got is not True else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    page = text('README.md').splitlines(); ok('rows of the two long tables on the page', [l for l in page if re.match(r'\| (19|20)\d\d \|', l)] == page_rows())
    ok('average months, every year from 1984', list(WAITS.values()), [74, 71, 87, 86, 80, 95, 95, 116, 114, 113, 122, 134, 125, 133, 130, 143, 137, 142, 127, 131, 132, 147, 145, 153, 139, 169, 178, 198, 190, 186, 218, 195, 204, 243, 238, 264, 227, 233, 249, 279])
    ok('executions add up to the printed total', sum(n for n, m in W.values()), 1582)
    ok('the total in the table', text('sources/bjs_2023_table_7.tsv').splitlines()[2], 'Total\t1582\t151')
    ok('1977 to 2023: executed, removed for any cause', leaving(), (1582, 6821)); ok('percent', round(100 * 1582 / 6821), 23)
    ok('51 years in appendix table 2', len(F), 51); ok('removed in 2023, as in table 6', (F[2023][1], ints(next(l for l in text('sources/bjs_2023_table_6.txt').splitlines() if l.startswith('U.S. total')))), (88, [88, 24, 30, 0, 4, 30]))
    t = T['total']; ok('everyone sentenced 1973 to 2013', t, [8466, 1359, 509, 523, 890, 1781, 392, 33, 2979]); ok('the outcomes add up', sum(t[1:]), t[0])
    ok('the years add up to the total', [sum(v[i] for y, v in T.items() if y != 'total') for i in range(9)], t); ok('each year adds up', all(sum(v[1:]) == v[0] for v in T.values()))
    ok('the second card', outcome(), {'courts': 3194, 'waiting': 2979, 'executed': 1359, 'died': 509, 'commuted': 392, 'other': 33})
    a = [v for y, v in T.items() if y != 'total' and y <= 1993]; ok('sentenced 1973 to 1993: number, executed, struck by a court', [sum(v[0] for v in a), sum(v[1] for v in a), sum(sum(v[3:6]) for v in a)], [4868, 944, 2467])
    ok('highest share executed in any sentencing year, percent', max(round(100 * v[1] / v[0]) for y, v in T.items()), 27)
    ok('2020 to 2023: executed, natural deaths', [sum(N[y][i] for y in range(2020, 2024)) for i in (0, 1)], [70, 116]); ok('executions agree with table 7', all(N[y][0] == W[y][0] for y in N))
    p = ' '.join(page)
    for s in ('74 months', '279 months', '6,821', '1,582', '8,466', '1,359', '3,194', '2,979', '4,868', '944 ', '2,467', '70 prisoners', '116 '): ok('on the page: ' + s, s in p)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
