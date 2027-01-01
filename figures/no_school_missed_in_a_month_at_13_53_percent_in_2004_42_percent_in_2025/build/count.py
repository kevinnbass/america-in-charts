#!/usr/bin/env python3
"""School days missed in the last month, students aged 13: makes the tables from sources/ and checks them.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the README and the sources; exit 1 on any difference"""
import csv, hashlib, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEARS = (2004, 2008, 2012, 2020, 2023, 2025)
ANSWERS = ('None', '1-2 days', '3-4 days', '5-10 days', 'More than 10 days')
SHA = {'days_absent_age_13.json': 'b514edc94b5de5cc5e614bd4eacf79e69fdf6ed99a955ab7a2ae60da9f689b06',
       'absence_question_words.tsv': 'de12b4f7398a0566bd026bb3b5c99310a7a87cc2ac865743a7bff2dc318251be',
       'survey_2025_age_13.tsv': 'd0763adc3286a56e91d2b56ae0b7e6edaae69a11043b615859384b64ca5f947e'}
def text(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def answers():
    """{year: {answer: percent}} from the official file; stops if a row is not the one meant"""
    d = {}
    for q in json.loads(text('sources/days_absent_age_13.json'))['result']:
        assert (q['CohortLabel'], q['subject'], q['jurisLabel'], q['variable'], q['stattype'], q['sample'], q['isStatDisplayable'], q['errorFlag']) == ('Age 13', 'RED', 'National', 'B018101', 'RP:RP', 'R3', 1, 0), q
        assert q['varValueLabel'] not in d.setdefault(q['year'], {}), q
        d[q['year']][q['varValueLabel']] = q['value']
    return d
D = answers()
none = lambda y: D[y]['None']
three = lambda y: sum(D[y][a] for a in ANSWERS[2:])
five = lambda y: sum(D[y][a] for a in ANSWERS[3:])
def survey():
    return {q['what']: float(q['value']) for q in csv.DictReader(text('sources/survey_2025_age_13.tsv').splitlines(), delimiter='\t')}
def words(age): return [q['words_of_the_page'] for q in csv.DictReader(text('sources/absence_question_words.tsv').splitlines(), delimiter='\t') if q['age'] == str(age)]
def tables():
    T = {'1_no_school_day_missed_every_survey.tsv': [['survey', 'no_day_missed_percent', 'points_against_2004']] + [[y, f'{none(y):.2f}', f'{none(y) - none(2004):+.2f}'] for y in YEARS],
         '2_all_answers_every_survey.tsv': [['survey', 'none', '1_or_2_days', '3_or_4_days', '5_to_10_days', 'more_than_10_days', '3_days_or_more', '5_days_or_more']] + [[y] + [f'{D[y][a]:.2f}' for a in ANSWERS] + [f'{three(y):.2f}', f'{five(y):.2f}'] for y in YEARS]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def readme_rows():
    return ['| ' + ' | '.join([str(y)] + [f'{v:.1f}%' for v in (none(y), D[y]['1-2 days'], three(y), five(y))]) + ' |' for y in YEARS]
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items(): ok('table ' + n, text('tables/' + n) == x)
    for n, h in SHA.items(): ok('source ' + n, hashlib.sha256(text('sources/' + n).encode()).hexdigest() == h)
    ok('surveys', sorted(D), list(YEARS)); ok('five answers in every survey, 100 percent together', all(set(D[y]) == set(ANSWERS) and abs(sum(D[y].values()) - 100) < 1e-6 for y in YEARS))
    ok('no day missed, whole percent', [round(none(y)) for y in YEARS], [53, 56, 54, 49, 38, 42])
    ok('three days or more, whole percent', [round(three(y)) for y in YEARS], [15, 13, 13, 16, 25, 22])
    ok('points: 2004 to 2025, 2020 to 2025, 2023 to 2025', [f'{none(2025) - none(y):.1f}' for y in (2004, 2020, 2023)], ['-11.6', '-6.9', '3.5'])
    ok('the agency prints 53, 38 and 42 percent in words', all(w in words(13)[0] for w in ('(53 percent)', 'from 38 percent in 2023', 'to 42 percent in 2025')))
    ok('age 9: 58, 44 and 48 percent in words', all(w in words(9)[0] for w in ('fifty-eight percent', 'from 44 percent in 2022', 'to 48 percent in 2025')))
    s = survey(); ok('2025: students, schools', (s['students assessed, rounded to hundred'], s['schools, rounded to ten']), (8200, 440))
    ok('2025: schools, private schools, students taking part, 8th grade, 7th or below', [round(s[k]) for k in ('school participation, percent, weighted by students', 'private school participation, percent, weighted by students', 'student participation, percent', 'in 8th grade, percent', 'in 7th grade or below, percent')], [85, 35, 89, 60, 40])
    r = [l for l in text('README.md').splitlines() if l[:4] in ('| 20',)]; ok('table in the README', r == readme_rows())
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
