#!/usr/bin/env python3
"""The cut to the pensions of 183 school aides: makes the tables from sources/ and counts again.
  python3 build/count.py           writes tables/*.tsv, then checks
  python3 build/count.py --check   writes nothing; exit 1 on one changed digit
  python3 build/count.py --check form=RP55.pdf   also compares the two crops with the form that you saved yourself (needs Pillow)
  python3 build/count.py --check transcripts=FOLDER   also counts the words again in the board's transcripts, saved by you as YYYY-MM-DD.txt (pdftotext -layout)
Python 3, standard library only, except for form=."""
import csv, hashlib, io, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
NUM = {r['key']: float(r['value']) for r in tsv('numbers')}; WORDS = {r['key']: r['exact_words'] for r in tsv('quotations')}; MEET = tsv('board_transcripts_2026')
CROPS = (('form_rp55_page_2_question_1.png', 1, (30, 95, 800, 200)), ('form_rp55_page_1_first_point.png', 0, (80, 160, 800, 250)))
TERMS = {'paraprofessional_or_para': r'paraprof|\bparas?\b', 'aide': r'\baides?\b', 'overpayment': r'overpa', 'recoup_or_clawback': r'recoup|claw ?back', 'miscalculation': r'miscalc'}
def before(): return int(NUM['average_before'])
def after(): return int(NUM['average_after'])
def less(): return before() - after()
def percent(): return 100 * less() / before()
def month(): return NUM['aides'] * less() / 12
def minute(): return NUM['net_investment_income_thousand'] * 1000 / (365 * 24 * 60)
def minutes(): return NUM['cost_a_month'] / minute()
def tables():
    T = {'1_the_cut.tsv': [['what', 'dollars_a_year'], ['average pension before the cut, by the union', before()], ['average pension after the cut', after()], ['difference', less()], ['difference in percent of the pension before', f'{percent():.1f}'], ['183 times the difference, a month', round(month())], ['cost of the mistake a month, by some estimates', int(NUM['cost_a_month'])]],
         '2_five_minutes.tsv': [['what', 'value'], ['net investment income of the pension plan, year to June 30, 2026, dollars', int(NUM['net_investment_income_thousand']) * 1000], ['the same, dollars a minute (365 days)', round(minute())], ['minutes for $155,000', f'{minutes():.1f}']],
         '3_board_meetings_2026.tsv': [['meeting', *TERMS, 'agenda_names_the_aides']] + [[r['meeting'], *[r[k] for k in TERMS], r['agenda_names_the_aides']] for r in MEET]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def red(i): b = i.crop((230, 165, 520, 190)).tobytes(); return sum(r > 180 and g < 90 for r, g in zip(b[::3], b[1::3]))  # the red answer is on page 2
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('before, after, difference', [before(), after(), less()], [22882, 12251, 10631]); ok('percent', f'{percent():.1f}', '46.5')
    ok('183 times the difference, a month', round(month()), 162123); ok('dollars a minute', round(minute()), 30425); ok('minutes', f'{minutes():.1f}', '5.1')
    old = [r for r in MEET if r['meeting'] < '2026-11']; ok('meetings from January to October', len(old), 8); ok('their transcripts with one of the words', sum(int(r[k]) > 0 for r in old for k in TERMS), 0)
    ok('times in November', sum(int(r[k]) for r in MEET if r['meeting'] == '2026-11-19' for k in TERMS), 1)
    ok('the form, page 2', WORDS['form_page_2_answer'], 'TRS CALCULATION ERROR'); ok('the form, page 1', WORDS['form_page_1'], 'The correction of your retirement allowance cannot be appealed.')
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for s in ('$22,882', '$12,251', '$10,631', '46.5%', '$162,123', '$15,991,415,000', '$30,425', '5.1 minutes', WORDS['form_page_1'], WORDS['form_page_2_answer'], WORDS['letter']): ok('on the page: ' + s, s in page)
    for k, p in files:
        if k == 'form':
            from PIL import Image
            with open(p, 'rb') as f: b = f.read()
            j = [m.group(1) for m in re.finditer(rb'stream\r?\n(\xff\xd8\xff.*?)\r?\nendstream', b, re.S)]; I = sorted((Image.open(io.BytesIO(x)).convert('RGB') for x in j), key=red)
            for n, page_no, box in CROPS: ok('crop ' + n, I[page_no].crop(box).tobytes() == Image.open(f'{ROOT}/sources/{n}').convert('RGB').tobytes())
        if k == 'transcripts':
            for r in MEET:
                with open(f'{p}/{r["meeting"]}.txt', encoding='utf-8') as f: t = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', re.sub(r'(?m)^\s*\d{1,4}\s', '', f.read())))
                ok('transcript ' + r['meeting'], [len(re.findall(x, t, re.I)) for x in TERMS.values()], [int(r[q]) for q in TERMS])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, x in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
