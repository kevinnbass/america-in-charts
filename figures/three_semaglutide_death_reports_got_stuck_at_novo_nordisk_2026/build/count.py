#!/usr/bin/env python3
"""The five numbered reports in the FDA's warning letter to Novo Nordisk Inc. of March 5, 2026: makes tables/*.tsv from sources/passages.tsv.
  python3 build/count.py            writes the tables, then tests
  python3 build/count.py --check    writes nothing; exit 1 when anything has changed, one digit included
  python3 build/count.py --check fda_letter=FILE fda_2024=FILE fda_2026=FILE raps=FILE   also finds each passage in a page that you saved yourself (HTML or text)
Python 3, standard library only."""
import csv, html, os, re, sys
from datetime import date, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: ROWS = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['key']: r['exact_words'] for r in ROWS}
def straight(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def day(s): return datetime.strptime(s, '%B %d, %Y').date()
def num(s): return int(s.replace(',', ''))
WORD = {'one': 1, 'two': 2, 'three': 3}
# each plain-word cell stands only if the exact words behind it are in the letter's passage
CASES = [
 ('case_1331385', 'a stroke that left the person disabled', 'consumer', 'rejected, because the consumer said the stroke was not related to the drug', 'not within 15 days',
  ['a consumer who was disabled after experiencing a stroke', 'you rejected this case']),
 ('case_1342548', "a man's death", 'consumer', 'marked invalid, because the detail that identifies the patient was missed; FDA inspectors found it in the source documents', 'only after the inspectors discussed such reports with Novo',
  ['a consumer reporting a death for a male patient', 'you invalidated the case because you failed to capture the patient identifier', 'FDA found the patient identifier in the source documents']),
 ('case_1334278', 'suicidal thoughts', 'consumer', 'waited for medical review until FDA inspectors pointed to it', 'on February 5, 2025',
  ['from a consumer who reported suicidal ideation', "after being identified during FDA's inspection", 'the case was submitted to FDA on February 5, 2025']),
 ('case_1171264', 'a death', 'not a health professional', "not promptly investigated, because the reporter's consent was not obtained", 'no: closed without being reported',
  ['a non-health care professional reporting the death of a patient', 'failed to promptly investigate because consent was not obtained', 'This case was closed without your reporting it to FDA.']),
 ('case_1079792', 'depression and a death by suicide', 'physician', 'not promptly investigated; no attempt to follow up was documented', 'no: not as of March 5, 2026',
  ['a physician reported to your company representative', 'was depressed and committed suicide', 'You failed to document any attempt', 'As of the date of issuance of this letter, this case has not been submitted to FDA.'])]
def cases():
    out = []
    for k, what, who, wrong, fda, need in CASES:
        t = straight(P[k]); n = re.search(r'Argus Case #(\d+)', t)[1]
        if n != k[5:]: raise SystemExit(f'case number {n} in {k}')
        for w in need:
            if w not in t: raise SystemExit(f'not in {k}: {w}')
        out.append({'case': n, 'section': next(r['place'] for r in ROWS if r['key'] == k), 'medicine': re.search(r'(semaglutide|liraglutide)', t)[1],
                    'who_reported': who, 'what_was_reported': what, 'a_death': 'yes' if re.search(r'\b(death|committed suicide)\b', t) else 'no', 'what_went_wrong': wrong, 'reached_the_fda': fda})
    return out
def facts():
    c = cases(); a, b, y = re.search(r'between (\w+ \d+) and (\w+ \d+), (\d{4})', P['inspection']).groups()
    end = day(f'{b}, {y}'); letter = date(2026, 3, 5); d = [day(x) for x in re.findall(r'(?:December|February) \d+, \d{4}', P['case_1334278'])]
    need = WORD[re.search(r'perform (\w+) follow-up attempts', P['two_attempts'])[1]]
    return [('numbered reports in the letter', len(c)), ('of them on semaglutide', sum(r['medicine'] == 'semaglutide' for r in c)),
            ('of them a death on semaglutide', sum(r['medicine'] == 'semaglutide' and r['a_death'] == 'yes' for r in c)),
            ("follow-up attempts that Novo's own procedure required when a death is reported", need),
            ("attempts documented for the doctor's report", 0 if 'failed to document any attempt' in P['case_1079792'] else 'changed'),
            ("the FDA's deadline for a serious and unexpected case, in calendar days", int(re.search(r'no later than (\d+) calendar days', P['fifteen_day_rule'])[1])),
            ('first day of the inspection', day(f'{a}, {y}')), ('last day of the inspection', end), ('day of the letter', letter), ('days from the end of the inspection to the letter', (letter - end).days),
            ('letters from Novo to the FDA after the inspection and before the warning letter', len(re.findall(r'[A-Z][a-z]+ \d+, \d{4}', P['company_letters']))),
            ('report of suicidal thoughts: received', d[0]), ('report of suicidal thoughts: sent to the FDA', d[-1]), ('report of suicidal thoughts: days between', (d[-1] - d[0]).days)]
def review():
    t, n, a, b = re.search(r'were ([\d,]+) placebo.*?included ([\d,]+) patients \(([\d,]+) treated.*?and ([\d,]+) treated', P['trials']).groups()
    u, g, s = re.search(r'included ([\d,]+) users \(([\d,]+) initiated.*?and ([\d,]+) initiated', P['claims']).groups()
    if num(a) + num(b) != num(n) or num(g) + num(s) != num(u): raise SystemExit('the parts do not add up')
    return [('trials against placebo', num(t)), ('patients in them', num(n)), ('on a drug of this class', num(a)), ('on placebo', num(b)),
            ('new users in the insurance claims, type 2 diabetes', num(u)), ('on a drug of this class', num(g)), ('on a diabetes drug of another class (SGLT2 inhibitor)', num(s))]
def text(head, rows): return '\n'.join('\t'.join(map(str, r)) for r in [head] + rows) + '\n'
def tables():
    c = cases()
    return {'1_five_numbered_reports': text(list(c[0]), [list(r.values()) for r in c]), '2_dates_and_counts': text(['what', 'value'], [list(r) for r in facts()]),
            '3_fda_review_january_2026': text(['what', 'number'], [list(r) for r in review()])}
def page_text(path):
    with open(path, encoding='utf-8') as f: t = f.read()
    return re.sub(r'\s+([.,;:)])', r'\1', straight(html.unescape(re.sub(r'<[^>]+>', ' ', t))))
def check(files):
    bad = []
    def ok(what, got, want):
        print('OK ' if got == want else 'BAD', what, got if got == want else f'{got!r}, wanted {want!r}')
        if got != want: bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('the counts of the post', [v for _, v in facts()], [5, 4, 3, 2, 0, 15, date(2025, 1, 13), date(2025, 2, 7), date(2026, 3, 5), 391, 8, date(2024, 12, 9), date(2025, 2, 5), 58])
    ok('the review of January 2026', [v for _, v in review()], [91, 107910, 60338, 47572, 2243138, 1161983, 1081155])
    ok('semaglutide is approved for', sorted({P[k].split(' | ')[1] for k in P if k.startswith('approval_')}), ['Obesity/overweight', 'Type 2 diabetes'])
    ok('no consent is needed', 'do not require the obtaining of consent' in P['consent_rule'], True)
    ok('the answer was called inadequate', 'your response is inadequate' in P['response_inadequate'], True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    want = [f'| {r["case"]} | {r["medicine"]} | {r["who_reported"]} | {r["what_was_reported"]} | {r["what_went_wrong"]} | {r["reached_the_fda"]} |' for r in cases()] + [f'| {a} | {b:,} |' if isinstance(b, int) else f'| {a} | {b} |' for a, b in facts() + review()]
    ok('every row of the tables in README.md', [w for w in want if w not in readme], [])
    for k, p in files:
        t = page_text(p)
        for r in ROWS:
            if r['source'] == k: ok(f'{k}: {r["key"]} is in the saved page', re.sub(r'\s+([.,;:)])', r'\1', straight(r['exact_words'].replace(' | ', ' '))) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
