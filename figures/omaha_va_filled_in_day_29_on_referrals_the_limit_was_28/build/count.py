#!/usr/bin/env python3
"""Makes tables/*.tsv from the passages in sources/passages.tsv and tests the numbers of the post and the cards.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check report=FILE rule=FILE   also looks up each passage in a plain text that you saved yourself (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
from datetime import date, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {r['key']: r for r in tsv('sources/passages')}
def words(k): return ROWS[k]['exact_words']
def num(k, rx):
    m = re.search(rx, words(k)); assert m, (k, rx); v = m[1].replace(',', ''); return float(v) if '.' in v else int(v)
N = {
 'limit_specialty': num('limit_specialty', r'(\d+) days'), 'limit_mental_primary': num('limit_primary_mental', r'(\d+) days'),
 'day_filled_in': num('t_is_day_1', r'equals (\d+)'), 'share_before': num('share', r'from ([\d.]+) percent'), 'share_during': num('share', r'to ([\d.]+) percent'),
 'referrals': num('referrals', r'OIG identified ([\d,]+)'), 'referrals_hospital_count': num('referrals', r'Center identified ([\d,]+)'),
 'veterans': num('veterans', r'represent ([\d,]+)'), 'veterans_other_way': num('other_way', r'identified ([\d,]+)'),
 'mental_health': num('twenty_day', r'(\d+) mental'), 'extended_care': num('twenty_day', r'(\d+) extended'), 'primary_care': num('twenty_day', r'(\d+) primary'),
 'days_running': num('days', r'for (\d+) days'), 'reviewed': num('harm_review', r'reviewed was (\d+)')}
LABEL = [
 ('limit_specialty', 'Limit for specialty care, days from the request', 'limit_specialty'), ('limit_mental_primary', 'Limit for primary and mental health care, days', 'limit_primary_mental'),
 ('day_filled_in', 'Day filled in by the computer, the day of the request counted as day 1', 't_is_day_1'), ('days_running', 'Days that the setting ran, March 7 to April 11, 2024', 'days'),
 ('share_before', 'Share of referrals with day 29 before March 7, 2024, percent', 'share'), ('share_during', 'Share of referrals with day 29, March 7 to April 11, 2024, percent', 'share'),
 ('referrals', "Referrals with day 29 while the setting ran, inspector general's count", 'referrals'), ('referrals_hospital_count', "The same, the hospital's count", 'referrals'),
 ('veterans', 'Veterans with such a referral', 'veterans'), ('veterans_other_way', 'Of them, could go outside for another reason', 'other_way'),
 ('mental_health', 'Mental health referrals with day 29 (limit 20 days)', 'twenty_day'), ('extended_care', 'Extended care referrals with day 29 (limit 20 days)', 'twenty_day'), ('primary_care', 'Primary care referrals with day 29 (limit 20 days)', 'twenty_day'),
 ('reviewed', "Patients in the hospital's own review", 'harm_review')]
TIME = [('2024-02-21', 'warned_director'), ('2024-03-04', 'warned_chief'), ('2024-03-05', 'order'), ('2024-03-07', 'days'), ('2024-03-22', 'ordered_out'), ('2024-03-22', 'hold_off'), ('2024-04-11', 'removed'), ('2024-11-22', 'policy_now'), ('2025-11-25', 'closed')]
def tables():
    a = [['what', 'value', 'source', 'page']] + [[l, str(N[k]), ROWS[q]['source'], ROWS[q]['page']] for k, l, q in LABEL]
    b = [['day', 'exact_words', 'source', 'page']] + [[d, words(q), ROWS[q]['source'], ROWS[q]['page']] for d, q in TIME]
    return {n: '\n'.join('\t'.join(r) for r in t) + '\n' for n, t in (('1_numbers', a), ('2_timeline', b))}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2013': '-', '\u2014': '-'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    want = dict(limit_specialty=28, limit_mental_primary=20, day_filled_in=29, share_before=1.6, share_during=28.7, referrals=8517, referrals_hospital_count=8484, veterans=6029, veterans_other_way=2096, mental_health=327, extended_care=124, primary_care=85, days_running=36, reviewed=489)
    for k, v in want.items(): ok(k, N[k], v)
    ok('one day past the limit', N['day_filled_in'] - N['limit_specialty'], 1)
    ok('April 1 plus 28 days', str(date(2024, 4, 1) + timedelta(28)), '2024-04-29')
    ok('first to last day', (date(2024, 4, 11) - date(2024, 3, 7)).days + 1, N['days_running'])
    ok('rise in percentage points', round(N['share_during'] - N['share_before']), num('points', r'(\d+)-percentage'))
    ok('about a third, percent', round(100 * N['veterans_other_way'] / N['veterans'], 1), 34.8)
    ok('four groups of the review', sum(int(x) for x in re.findall(r'- ?(\d+)', words('harm_review'))), N['reviewed'])
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = plain(f.read())
        for r in ROWS.values():
            if r['source'] == k and r['key'] != 'not_the_appointment': ok(f'{k}: {r["key"]}', plain(r['exact_words']) in t, True)   # that one runs over a page break
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
