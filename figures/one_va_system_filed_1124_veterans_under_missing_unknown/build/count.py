#!/usr/bin/env python3
"""Takes every number of this page out of the word-for-word passages in sources/passages.tsv and writes the tables.
  python3 build/count.py                       writes the tables, then tests
  python3 build/count.py --check               writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check --papers DIR  also looks up each passage in the reports, saved in DIR under the names in
                                               sources.tsv (needs pdftotext), and tests their checksums
Python 3, standard library only."""
import csv, datetime, hashlib, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
PASSAGES_SHA256 = '0954068b40f1d7cfa9f346d917c428c989b2b2753a30e4bdb0d66758d2cf49c4'
P = {r['key']: r for r in tsv('sources/passages.tsv')}
WORD = {'one': 1, 'two': 2, 'three': 3, 'seven': 7, 'eight': 8}
def pick(k, pattern):
    m = re.search(pattern, P[k]['exact_words'])
    if not m: sys.exit(f'STOP: passage {k} no longer says {pattern}')
    return m[1]
def num(k, pattern):
    s = pick(k, pattern); return WORD[s.lower()] if s.lower() in WORD else int(s.replace(',', ''))
def day(k, pattern): return datetime.datetime.strptime(pick(k, pattern), '%B %d, %Y').date()
def pg(k): return P[k]['page']
PLACES = [(a, int(n)) for a, n in re.findall(r'([A-Z][A-Za-z ]+\((?:AR|MO|OK)\)) (?:VA Medical Center|clinic) (\d+)', P['removed_by_place']['exact_words'])]
TOTAL = num('removed_by_place', r'Total ([\d,]+)'); ALL = num('removed_all', r'These ([\d,]+) veterans'); SPRINGFIELD = num('removed_2025', r'identified (\d+) veterans'); ELSE = num('removed_elsewhere', r'additional (\d+) veterans')
Y24 = num('removed_2024', r'about (\d+) veterans in 2024'); Y26 = num('removed_2026_count', r'only (\w+) more')
OFF = day('veteran_removed', r'on (May 14, \d+)'); SEEN = day('veteran_removed', r'visit on (\w+ \d+, \d+)'); ASKED = day('son_asks', r'^On (\w+ \d+, \d+)'); MISSED = day('missed', r'on (\w+ \d+, \d+)')
DAYS = [num('lab_patients', p) for p in (r'Thyroid cancer (\d+)', r'Metastatic (\d+)', r'Plasma cell (\d+)')]
CARD_LIMIT = num('lab_limit', r'times of (\w+) days')
SHORT = pick('claim_short', r'nearly (\$[\d,]+)'); FEE = pick('claim_short', r'expenditure of (\$\d+)'); MONTHS = num('claim_short', r'in (\d+) months')
PAID = pick('hotline_paid', r'about (\$[\d.]+ million)'); CALLS = num('hotline_calls', r'^(\w+) calls')
def tables():
    a = [['place', 'veterans_taken_off_in_2025_as_missing_unknown', 'page']] + [[p, n, pg('removed_by_place')] for p, n in PLACES] + [['All eight places', TOTAL, pg('removed_by_place')]]
    b = [['period', 'veterans_taken_off_as_missing_unknown', 'note', 'page'], ['2024', Y24, 'about; not said how many of them were too early', pg('removed_2024')], ['2025', ALL, 'all too early, by about 12 months on average', pg('removed_all')], ['January to May 2026', Y26, 'not said whether too early', pg('removed_2026_count')]]
    c = [['day', 'what_happened', 'page'], [SEEN, 'primary care visit', pg('veteran_removed')], [OFF, f'taken off the list, {(OFF-SEEN).days} days after that visit; the rule is 36 months', pg('veteran_removed')], [ASKED, f'the son asks for a bath aide, {(ASKED-OFF).days} days after the removal', pg('son_asks')], [MISSED, 'the veteran misses a new patient appointment; staff can\'t reach the veteran afterwards', pg('missed')]]
    d = [['patient', 'diagnosis', 'business_days_from_lab_to_record', 'page'], ['A', 'thyroid cancer', DAYS[0], pg('lab_patients')], ['B', 'metastatic neuroendocrine tumor', DAYS[1], pg('lab_patients')], ['C', 'plasma cell abnormality', DAYS[2], pg('lab_patients')], ['', 'longest limit for routine reports, February 2024 to June 2026', CARD_LIMIT, pg('lab_limit')], ['', "suggested in the VA's guide for routine reports", num('lab_guide', r'time of (\w+) days'), pg('lab_guide')]]
    e = [['what', 'number', 'years', 'report', 'page'],
         ['tries the rule asks for to get a result from an outside hospital', num('three_tries', r'make (\w+) attempts'), '2023', 'kansas', pg('three_tries')], ['tries made before the order was closed', num('one_try', r'"(\w+) attempt'), '2023', 'kansas', pg('one_try')], ['months between the second scan and the day the patient heard the result', num('told_late', r'performed (\w+) months'), '2023', 'kansas', pg('told_late')],
         ['specimens received by the Augusta lab', 'over ' + pick('lab_all', r'over ([\d,]+)'), 'Feb. 2024 to Apr. 2026', 'augusta', pg('lab_all')], ['cell reports that took more than 7 business days, percent', 'at least ' + pick('lab_late', r'least (\d+) percent'), 'Feb. 2024 to Apr. 2026', 'augusta', pg('lab_late')], ['surgical reports that took more than 7 business days, percent', pick('lab_late', r'and (\d+) percent'), 'Feb. 2024 to Apr. 2026', 'augusta', pg('lab_late')], ['longest finished report, business days, diagnosis not given', pick('lab_late', r'up to (\d+) days'), 'Feb. 2024 to Apr. 2026', 'augusta', pg('lab_late')], ['patients whose late results the hospital reviewed', num('lab_window', r'total, (\d+) patients'), '2021 to Mar. 2026', 'augusta', pg('lab_window')], ['of them with potential harm', num('lab_window', r'(\w+) patients experienced'), '2021 to Mar. 2026', 'augusta', pg('lab_window')], ['times that fixes were shown to the leaders', num('lab_fixes', r'leaders (\w+) times'), '2024', 'augusta', pg('lab_fixes')],
         ['price of the opinion that wasn\'t needed', FEE, '2023', 'benefits', pg('claim_short')], ['what the veteran was underpaid', 'nearly ' + SHORT, f'{MONTHS} months', 'benefits', pg('claim_short')], ['denied claims in the sample', num('benefits_sample', r'sample of (\d+)'), 'Apr. to Sept. 2023', 'benefits', pg('benefits_sample')], ['veterans in it who were found underpaid', num('benefits_two', r'to (\w+) veterans'), 'Apr. to Sept. 2023', 'benefits', pg('benefits_two')],
         ['paid for hotline backup that wasn\'t provided', 'about ' + PAID, 'mid-July 2022 to June 2023', 'hotline', pg('hotline_paid')], ['calls sent to that backup', CALLS, 'August 2022', 'hotline', pg('hotline_calls')],
         ['claims from hospitals and others turned down over 90 days', 'about ' + pick('emergency', r'about ([\d,]+) claims'), 'from Dec. 29, 2022, count of Nov. 2025', 'emergency', pg('emergency')]]
    return {n: '\n'.join('\t'.join(map(str, r)) for r in t) + '\n' for n, t in (('1_taken_off_by_place_2025', a), ('2_taken_off_by_period', b), ('3_one_veteran_in_springfield', c), ('4_three_biopsies_in_augusta', d), ('5_the_other_numbers', e))}
def flat(s):
    for a, b in (('\u201c', '"'), ('\u201d', '"'), ('\u2018', "'"), ('\u2019', "'"), ('\u2011', '-'), ('\u00ad', '-'), ('\u2014', ' - ')): s = s.replace(a, b)
    s = re.sub(r'\.\d{1,2}(?= [A-Z])', '.', re.sub(r'\s+', ' ', s))
    return s.replace('Springf ield', 'Springfield').replace('identif ied', 'identified').replace('of f ered', 'offered')
def check(papers):
    bad = []
    def ok(what, got, want=True):
        print('OK ' if got == want else 'BAD', what, '' if got == want else f'{got}, wanted {want}')
        if got != want: bad.append(what)
    with open(f'{ROOT}/sources/passages.tsv', 'rb') as f: ok('the passages are unchanged', hashlib.sha256(f.read()).hexdigest(), PASSAGES_SHA256)
    for n, t in tables().items(): ok(f'table {n}', read(f'tables/{n}.tsv') == t)
    ok('eight places', len(PLACES), 8); ok('the eight places add up', sum(n for _, n in PLACES), TOTAL); ok('Springfield and the rest add up', SPRINGFIELD + ELSE, ALL); ok('table and text agree', TOTAL, ALL)
    ok('Springfield in the table', dict(PLACES)['Springfield (MO)'], SPRINGFIELD); ok('seen less than two years before', (OFF - SEEN).days < 730); ok('seven months from removal to the son', (ASKED.year - OFF.year) * 12 + ASKED.month - OFF.month, 7)
    one, two = json.loads(read('build/card.json')), json.loads(read('build/card_2.json')); words = ' '.join(r['exact_words'] for r in P.values())
    ok('card: the number in the title', f'{ALL:,}' in one['title'])
    for p in one['passage']: ok('card: ' + p['label'], p['text'].replace('==', '').replace('... ', '') in words)
    ok('card 2: the bars', [r['value'] for r in two['bars']['rows']], [CARD_LIMIT] + DAYS); ok('card 2: the title', all(str(n) in two['title'] for n in DAYS))
    R = read('README.md')
    for v in (f'{ALL:,}', SHORT, FEE, PAID, *(str(n) for n in DAYS), *(f'| {n} |' for _, n in PLACES)): ok('README has ' + v, v in R)
    if papers:
        text = {}
        for s in tsv('sources.tsv'):
            f = os.path.join(papers, s['saved_as'])
            with open(f, 'rb') as h: ok('checksum ' + s['saved_as'], hashlib.sha256(h.read()).hexdigest(), s['sha256'])
            if f.endswith('.pdf'): text[s['key']] = [flat(x) for x in subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace').split('\f')]
        for k, r in P.items():
            if r['read_from'] == 'text': ok(f'{r["report"]}, page {r["page"]}: {k}', any(r['exact_words'] in x and f'Page {r["page"]} |' in x for x in text[r['report']]))
        ok('control: a made-up sentence is not found', any('removed 2,124 veterans' in x for t in text.values() for x in t), False)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check(a[a.index('--papers') + 1] if '--papers' in a else None))
