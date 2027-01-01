#!/usr/bin/env python3
"""Takes every number out of the passages in sources/passages.tsv and writes tables/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check report=FILE hearing=FILE   also looks up each passage in a text of the source that you saved yourself (pdftotext -layout for the report)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: PAS = {r['number']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def words(n): return PAS[str(n)]['exact_words']
def num(n, pat): return int(re.search(pat, words(n)).group(1).replace(',', ''))
N = dict(released=num(1, r'at least (\d+) inadmissible travelers from custody'), missing=num(1, r'at least (\d+) inadmissible travelers \('), percent=num(1, r'\((\d+) percent\)'),
  no_notice=num(10, r'NTAs for (\d+) of'), of=num(10, r'of (\d+) \('), no_notice_percent=num(10, r'\((\d+) percent\)'), caught_up=num(11, r'at least (\d+) NTAs'), backlog=num(11, r'to (\d+) unissued'),
  night_low=num(8, r'\$([\d,]+) to'), night_high=num(8, r'to \$([\d,]+) per night'), day_budget=num(8, r'budget of \$([\d,]+)'), jail_beds=num(6, r'with (\d+) beds'), ice_beds=num(6, r'approximately (\d+) beds'), all_airports=num(12, r'identified ([\d,]+) '))
def tables():
    a = [['group', 'people', 'share_percent', 'of', 'report_page']]
    a += [['released from custody and told to return for the removal flight (at least)', N['released'], '', '', 3], ['did not return for the removal flight (at least)', N['missing'], round(100 * N['missing'] / N['released']), 'the released', 3], ['did not return and had no notice to appear in immigration court', N['no_notice'], round(100 * N['no_notice'] / N['missing']), 'those who did not return', 5]]
    b = [['what', 'value', 'unit', 'report_page'], ['holding one traveler for one night, low', N['night_low'], 'dollars', 4], ['holding one traveler for one night, high', N['night_high'], 'dollars', 4], ['overtime budget of Customs at the airport for one day', N['day_budget'], 'dollars', 4], ['beds in the local jail', N['jail_beds'], 'beds', 4], ['of them, beds ICE could use (approximately)', N['ice_beds'], 'beds', 4], ['notices issued after the visit of June 2023 (at least)', N['caught_up'], 'notices', 6], ['inadmissible travelers at all U.S. airports, October 1, 2021, to May 31, 2023', N['all_airports'], 'travelers', 1]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_released_not_returned_no_notice', a), ('2_money_beds_and_notices', b))}
def plain(s): return re.sub(r'\s+', '', re.sub(r'(?<!\d)\d{1,2}\n', '\n', s).translate(str.maketrans({'\u2019': "'", '\u25a0': ' ', '\u201c': '"', '\u201d': '"'})))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    for k, w in dict(released=383, missing=168, percent=44, no_notice=77, of=168, no_notice_percent=46, caught_up=32, backlog=77, night_low=2000, night_high=3000, day_budget=1500, jail_beds=540, ice_beds=80, all_airports=66491).items(): ok(k, N[k], w)
    ok('percent worked out again', round(100 * N['missing'] / N['released']), N['percent']); ok('percent without a notice worked out again', round(100 * N['no_notice'] / N['of']), N['no_notice_percent'])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for n, r in PAS.items():
            if r['source'] == k: ok(f'{k}: passage {n} is in the saved text', plain(r['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
