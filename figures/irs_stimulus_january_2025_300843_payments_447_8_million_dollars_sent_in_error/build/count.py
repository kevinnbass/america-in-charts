#!/usr/bin/env python3
"""IRS stimulus payments of January 2025: makes the tables from sources/ and checks every number of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the printed numbers; exit 1 on any difference
  python3 build/count.py --check audit=FILE release=FILE   also looks up each passage in a plain text of the source that you saved yourself
Needs Python 3 and nothing else."""
import csv, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
FIG = [dict(name=r['short_name'], n=int(r['taxpayers'].replace(',', '')), usd=float(r['payments_million_dollars'])) for r in tsv('audit_figure_2.tsv')]
ROWS, TOTAL = FIG[:-1], FIG[-1]
SAID = {r['key']: r for r in tsv('passages.tsv')}
def num(key, pattern):
    """a number out of a passage, by the words around it"""
    return float(re.search(pattern, SAID[key]['exact_words']).group(1).replace(',', ''))
BATCH_N, BATCH_USD = num('batch', r'issued ([\d.]+) million payments') * 1e6, num('batch', r'totaling \$([\d.]+) billion') * 1e9
EXACT, OTHERS = num('exact', r'\$([\d,]+)'), num('others', r'\$([\d,]+)')
BACK_N, BACK_USD = num('recovered', r'recovered ([\d,]+) of'), num('recovered', r'total \$([\d.]+) million') * 1e6
OTHERS_N, OTHERS_BACK, OTHERS_BACK_USD, OPEN = num('others', r'These ([\d,]+)'), num('others_back', r'that ([\d,]+) of'), num('others_back', r'\$([\d,]+)'), num('open', r'remaining ([\d,]+)')
def pct(a, b): return f'{100 * a / b:.1f}'
def tables():
    T = {'1_errors_by_reason.tsv': [['reason', 'payments', 'million_dollars', 'percent_of_all_errors', 'percent_of_the_1_2_million_payments', 'percent_of_the_2_4_billion_dollars']] + [[r['name'], r['n'], r['usd'], pct(r['n'], TOTAL['n']), pct(r['n'], BATCH_N), pct(r['usd'] * 1e6, BATCH_USD)] for r in FIG],
         '2_recovered_by_may_2025.tsv': [['group', 'payments_sent_in_error', 'dollars_sent_in_error', 'payments_recovered', 'payments_not_recovered', 'percent_of_payments_recovered'],
            ['All errors', TOTAL['n'], f'{EXACT:.0f}', f'{BACK_N:.0f}', f'{TOTAL["n"] - BACK_N:.0f}', pct(BACK_N, TOTAL['n'])],
            ['Nonresident aliens (by subtraction)', ROWS[0]['n'], f'{EXACT - OTHERS:.0f}', f'{BACK_N - OTHERS_BACK:.0f}', f'{ROWS[0]["n"] - BACK_N + OTHERS_BACK:.0f}', pct(BACK_N - OTHERS_BACK, ROWS[0]['n'])],
            ['The four other groups', f'{OTHERS_N:.0f}', f'{OTHERS:.0f}', f'{OTHERS_BACK:.0f}', f'{OTHERS_N - OTHERS_BACK:.0f}', pct(OTHERS_BACK, OTHERS_N)]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('the groups', [(r['n'], r['usd']) for r in ROWS], [(225028, 317.1), (68071, 117.1), (4880, 7.5), (2350, 5.1), (514, 1.1)])
    ok('the payments of the groups add up to the total', sum(r['n'] for r in ROWS), TOTAL['n']); ok('total', (TOTAL['n'], TOTAL['usd']), (300843, 447.8))
    ok('the same total in the text, to the dollar', (num('errors', r'that ([\d,]+) of'), num('errors', r'\$([\d.]+) million'), f'{EXACT / 1e6:.1f}'), (300843, 447.8, '447.8'))
    ok('the rounded groups add up to', f'{sum(r["usd"] for r in ROWS):.1f}', '447.9'); ok('the four other groups', (sum(r['n'] for r in ROWS[1:]), OTHERS), (OTHERS_N, 130690775))
    ok('nonresident aliens by subtraction, million dollars', f'{(EXACT - OTHERS) / 1e6:.1f}', '317.1')
    ok('the batch', (BATCH_N, BATCH_USD), (1.2e6, 2.4e9)); ok('errors, percent of payments and of dollars', (round(100 * TOTAL['n'] / BATCH_N), pct(EXACT, BATCH_USD)), (25, '18.7'))
    ok('the percent printed by the auditors', num('errors', r'\((\d+) percent'), 25); ok('the first two groups, percent of all errors', pct(ROWS[0]['n'] + ROWS[1]['n'], TOTAL['n']), '97.4')
    ok('recovered', (BACK_N, BACK_USD), (28798, 42.2e6)); ok('recovered, percent of dollars and of payments', (pct(BACK_USD, EXACT), pct(BACK_N, TOTAL['n'])), ('9.4', '9.6'))
    ok('not recovered', TOTAL['n'] - BACK_N, OPEN); ok('not recovered, number', OPEN, 272045); ok('recovered among nonresident aliens, by subtraction', BACK_N - OTHERS_BACK, 24219); ok('recovered in the other groups', (OTHERS_BACK, OTHERS_BACK_USD), (4579, 8196647)); ok('letters by June 2025', num('letters', r'issued ([\d,]+)'), 42033)
    ok('maximum for one person', num('maximum', r'\$([\d,]+)'), 1400); ok('the form and its title', 'Form 1040-NR, U.S. Nonresident Alien Income Tax Return' in SAID['reply_form']['exact_words']); ok('the missing week', 'one week of tax year 2021 data had not been loaded' in SAID['reply_week']['exact_words'])
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in SAID.values():
            if q['source'] == k and q['kind'] == 'text': ok(f'{k}: passage "{q["key"]}" is in the saved text', plain(q['exact_words']) in t)
        if k == 'audit':
            for r in tsv('audit_figure_2.tsv'): ok(f'audit: figure 2, row {r["row"]}', bool(re.search(re.escape(r['taxpayers']) + r'\s+\$ ?' + re.escape(r['payments_million_dollars']) + ' million', t)))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
