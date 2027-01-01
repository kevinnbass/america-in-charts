#!/usr/bin/env python3
"""Makes tables/ from sources/ and tests every number of the card, the page and the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a digit has changed
  python3 build/count.py --check oig_25_13=FILE oig_26_11=FILE
      also looks up the quotations in texts of the reports that you made yourself (pdftotext -layout REPORT.pdf FILE).
      FEMA's answer is printed as pictures: read printed pages 18, 19 and 22 by eye.
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
T1 = tsv('sources/table_1_money_set_aside'); PAS = tsv('sources/passages'); SRC = {r['key']: r for r in tsv('sources')}
PRINTED = {r['printed_total']: int(r['dollars']) for r in tsv('sources/table_1_printed_totals')}
def words(k): return next(p['exact_words'] for p in PAS if p['key'] == k)
def steps():
    o, s = [], 0
    for r in T1: s += int(r['change_in_dollars']); o.append((int(r['version']), date.fromisoformat(r['date']), int(r['change_in_dollars']), s))
    return o
# dollars in billions, as FEMA's answer prints them
TESTS = [('36 payments, fiscal years 2021 and 2022', 36, 6.854, 6.786), ('6 payments, fiscal year 2023', 6, 0.241, 0.241)]
def tables():
    a = 'version\tdate\tchange_in_dollars\tset_aside_after_it\n' + ''.join(f'{v}\t{d}\t{c}\t{s}\n' for v, d, c, s in steps())
    b = 'payments_fema_tested\tnumber\ttested_billion_dollars\tfound_proper_billion_dollars\tpercent_proper\n' + ''.join(f'{w}\t{n}\t{t:.3f}\t{g:.3f}\t{100 * g / t:.1f}\n' for w, n, t, g in TESTS)
    n, t, g = (sum(x[i] for x in TESTS) for i in (1, 2, 3)); b += f'together\t{n}\t{t:.3f}\t{g:.3f}\t{100 * g / t:.1f}\n'
    c = 'who_speaks\texact_words\treport\tprinted_page\taddress\n' + ''.join('\t'.join((p['who_speaks'], p['exact_words'], SRC[p['report']]['report'], p['printed_page'], SRC[p['report']]['address'])) + '\n' for p in PAS)
    return {'1_money_set_aside': a, '2_what_fema_tested': b, '3_passages': c}
CUT = {'fund_low': 8, 'drawn': 7, 'audit_advice': 4}
def plain(s): return re.sub(r'\s+', '', s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    s = steps(); up = [x for x in s if x[2] > 0]
    ok('first amount', s[0][3], 853255368); ok('highest', max(x[3] for x in s), PRINTED['subtotal, versions 0 to 8']); ok('after the cut', s[-1][3], PRINTED['total'])
    ok('highest in billions', f'{max(x[3] for x in s) / 1e9:.2f}', '9.55'); ok('last in billions', f'{s[-1][3] / 1e9:.2f}', '9.05')
    ok('steps up', len(up), 5); ok('days from the first to the last step up', (up[-1][1] - up[0][1]).days, 454)
    ok('within fifteen months', up[-1][1] < date(2021, 12, 29), True)
    ok('less than four years to the answer', 3.9 < (date(2024, 9, 20) - up[0][1]).days / 365.25 < 4, True)
    for w, n, t, g in TESTS: k = 'fema_99' if n == 36 else 'fema_100'; ok(w, (f'{t:.3f} billion' if n == 36 else f'{t * 1000:.0f} million') in words(k) and (n != 36 or f'{g:.3f} billion' in words(k)), True)
    ok('99 percent', round(100 * TESTS[0][3] / TESTS[0][2]), 99)
    ok('the sheet', 'approximately $1.1 billion' in words('sheet') and 'one sheet of paper with no itemized costs' in words('sheet'), True)
    ok('not spent in April 2023', 'at least $1.5 billion more than actual expenditures' in words('too_much'), True); ok('the audit', words('audit_status'), 'Open and Unresolved')
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = plain(f.read())
        for q in PAS:
            if q['report'] == k and not q['who_speaks'].startswith("FEMA's answer"):
                # every run of five words is looked up; a note number, a side note or the next column of a table cuts three of the sentences
                w = q['exact_words'].split(); n = min(5, len(w)); runs = [plain(''.join(w[i:i + n])) in t for i in range(len(w) - n + 1)]
                ok(f'{q["key"]}: runs of words that the layout cuts', len(runs) - sum(runs), CUT.get(q['key'], 0))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
