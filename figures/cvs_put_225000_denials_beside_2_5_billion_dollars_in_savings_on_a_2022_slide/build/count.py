#!/usr/bin/env python3
"""CVS's slide of October 2022, its test of November 2019 and the appeals of June 2024: makes the tables and checks the numbers.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the page; exit 1 on any difference
  python3 build/count.py --check senate=FILE inspector_general=FILE   also looks up each passage in the official PDFs that you saved (needs pdftotext)
Python 3, standard library only."""
import csv, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def text(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
SLIDE, TEST, JUNE, YEARS, PASS = tsv('cvs_slide_cells'), tsv('cvs_test_november_2019'), tsv('appendix_b_june_2024'), tsv('senate_table_1_skilled_nursing'), tsv('passages')
BARS = [(r['kind_of_plan'], int(r['requests_thousands']), int(r['approved_thousands'])) for r in SLIDE if r['part'] == 'bar']
ASKED, YES = sum(b[1] for b in BARS), sum(b[2] for b in BARS); NO = ASKED - YES; SAVED = 2.5e9
KIND = {'Commercial': 'Commercial', 'Medicaid': 'Medicaid', 'Medicare': 'Medicare Advantage', 'MMP': 'Medicare and Medicaid together (MMP)'}
def june(name):
    r = next(r for r in JUNE if r['insurer'] == name); y, n, a, b = (int(r[k]) for k in ('approved', 'denied', 'reversed_on_appeal', 'upheld_on_appeal'))
    return dict(decided=y + n, denied=n, appealed=a + b, reversed=a, upheld=b, silent=n - a - b, denial=100 * n / (y + n), appeal=100 * (a + b) / n, back=100 * a / (a + b) if a + b else None)
def tables():
    j = [(r['insurer'], june(r['insurer'])) for r in JUNE]
    t = {'1_cvs_slide_october_2022.tsv': [['kind_of_plan', 'requests', 'approved', 'denied', 'denied_percent']] + [[KIND[k], a * 1000, b * 1000, (a - b) * 1000, f'{100 * (a - b) / a:.1f}'] for k, a, b in BARS + []] + [['All', ASKED * 1000, YES * 1000, NO * 1000, f'{100 * NO / ASKED:.1f}']],
         '2_cvs_test_november_2019.tsv': [['setting', 'result_dollars', 'as_the_report_says_it', 'mistake_rate_percent']] + [list(r.values()) for r in TEST],
         '3_nursing_home_requests_june_2024.tsv': [['insurer', 'decided', 'denied', 'denied_percent', 'appealed', 'appealed_percent_of_denied', 'reversed', 'upheld', 'not_appealed']] + [[n, d['decided'], d['denied'], f"{d['denial']:.1f}", d['appealed'], f"{d['appeal']:.1f}", d['reversed'], d['upheld'], d['silent']] for n, d in j],
         '4_nursing_home_requests_2019_to_2022.tsv': [['insurer', 'year', 'requests', 'denied_percent']] + [[r['insurer'], r['year'], r['requests'], r['denial_rate_percent']] for r in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def plain(s): return ''.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    ok('the four bars add up to the slide and to note 130', (ASKED, NO), (1503, 225)); ok('percent denied', f'{100 * NO / ASKED:.1f}', '15.0')
    ok('words at the head of the slide', all(w in SLIDE[-1]['words_on_the_slide'] for w in ('Denied Volume 225K | 15%', 'Medical Cost Savings $2.5B', 'Approved Volume 1.3M | 85%')))
    ok('each bar is written on the slide as counted', all(f'{a}K' in r['words_on_the_slide'] and f'{b}K' in r['words_on_the_slide'] for r, (k, a, b) in zip(SLIDE, BARS)))
    ok('dollars for each denial', f'{SAVED / NO / 1000:,.0f}', '11,111'); ok('Medicare Advantage denials, in thousands, and percent of all', (BARS[2][1] - BARS[2][2], f'{100 * (BARS[2][1] - BARS[2][2]) / NO:.0f}'), (99, '44'))
    ok('the test', [(r['result_dollars'], r['mistake_rate_percent']) for r in TEST], [('3600000', '1.5'), ('-400000', '2.1')])
    ok('19 insurers add up to the total', [sum(int(r[k]) for r in JUNE[:-1]) for k in ('approved', 'denied', 'reversed_on_appeal', 'upheld_on_appeal')], [int(JUNE[-1][k]) for k in ('approved', 'denied', 'reversed_on_appeal', 'upheld_on_appeal')])
    ok('denial rates as printed', all(f"{june(r['insurer'])['denial']:.1f}" == r['denial_rate_percent'] for r in JUNE))
    ok('reversal rates as printed', all(r['reversal_rate_as_printed'] == '-' or abs(june(r['insurer'])['back'] - float(r['reversal_rate_as_printed'][:-1])) < .051 for r in JUNE))
    c = june('CVS Health'); ok('CVS: decided, denied, appealed, reversed, upheld, not appealed', [c[k] for k in ('decided', 'denied', 'appealed', 'reversed', 'upheld', 'silent')], [16108, 2170, 382, 375, 7, 1788])
    ok('CVS: percent denied, appealed, reversed', [f'{c[k]:.1f}' for k in ('denial', 'appeal', 'back')], ['13.5', '17.6', '98.2'])
    ok('CVS 2019 to 2022, percent of nursing home requests denied', [r['denial_rate_percent'] for r in YEARS if r['insurer'] == 'CVS'], ['18.8', '19.0', '18.0', '19.7'])
    page = text('README.md')
    for n, d in ((r['insurer'], june(r['insurer'])) for r in JUNE): ok(f'page, row {n}', f"| {n} | {d['decided']:,} | {d['denied']:,} | {d['denial']:.1f}% | {d['appealed']:,} | {d['reversed']:,} | {d['upheld']:,} | {d['silent']:,} |" in page)
    for k, a, b in BARS: ok(f'page, row {k}', f'| {KIND[k]} | {a},000 | {b},000 | {a - b},000 | {100 * (a - b) / a:.1f}% |' in page)
    for w in {r['insurer'] for r in YEARS}: ok(f'page, years of {w}', f'| {w} | ' + ' | '.join(f"{r['denial_rate_percent']}% of {int(r['requests']):,}" for r in YEARS if r['insurer'] == w) + ' |' in page)
    for f, parts in (('README.md', (f"{c['denied']:,} denials, {c['appealed']} appealed, {c['reversed']} reversed", f'{NO},000 denied requests', '15 percent of about 1.5 million', 'about $11,000 for each denial', f'$2.5 billion divided by {NO},000 is ${SAVED / NO / 1000:,.0f}', '99,000 of the 225,000 denials, 44 percent',
                                   '17.6 percent of the denials were appealed, and 98.2 percent of those', f"{c['reversed']} of {c['appealed']} says nothing certain about the {c['silent']:,}", '13.5 percent, is near that of all 19 insurers, 12.3 percent', 'net savings of roughly $3.6 million | 1.5% |', 'net loss of more than $400,000 | 2.1% |', 'CVS approved 85 percent')),
                     ('ALT.txt', (f"denied {c['denied']:,} requests", f"{c['appealed']} denials were appealed and CVS reversed {c['reversed']} of them", f"{c['silent']:,} were never appealed", f'Denied Volume, {NO}K', 'Medical Cost Savings, $2.5B', '85 percent approved')),
                     ('LIMITS.md', ('18.8 percent in 2019, 19.0 in 2020, 18.0 in 2021 and 19.7 in 2022', f"The {c['silent']:,} that nobody appealed"))):
        for w in parts: ok(f'{f}, words', w if w in text(f) else 'missing: ' + w, w)
    for k, p in files:
        t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True, check=True).stdout; t = plain(t)
        for q in PASS:
            if q['report'] == k: ok(f"{k}, page {q['printed_page']}: {q['exact_words'][:50]}", plain(q['exact_words']) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
