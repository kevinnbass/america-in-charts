#!/usr/bin/env python3
"""Makes the three tables from sources/ and tests the numbers of the post.
  python3 build/count.py                    writes the tables, then tests
  python3 build/count.py --check            writes nothing; exit 1 when a digit or a word has changed
  python3 build/count.py --check rule2012=FILE cfr15=FILE ...   also looks up each passage in a PDF that you saved yourself (needs pdftotext)
Python 3, standard library only."""
import csv, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS, NUM, JAIL, SUR = tsv('sources/passages.tsv'), tsv('sources/numbers.tsv'), tsv('sources/jail_officers.tsv')[0], tsv('sources/survey.tsv')
SRC = {r['key']: r for r in tsv('sources.tsv')}
def share(g, y): return next(float(r['percent_female']) for r in NUM if r['group'] == g and r['years'] == y)
def jail(): return 100 * int(JAIL['female']) / int(JAIL['total'])
def words(k, start): return next(p['exact_words'] for p in PAS if p['source_key'] == k and start in p['exact_words'])
def tables():
    def rule(k): t = ' '.join(p['exact_words'] for p in PAS if p['source_key'] == k); return ('yes', 'no') if 'of female' in t else ('yes', 'yes')
    a = [['place', 'section', 'pat_down_of_women_or_girls_by_the_other_sex_banned', 'pat_down_of_men_or_boys_by_the_other_sex_banned']]
    a += [['prisons and jails', '28 CFR 115.15(b)', *rule('cfr15')], ['community confinement, such as halfway houses', '28 CFR 115.215(b)', *rule('cfr215')],
          ['juvenile facilities', '28 CFR 115.315(b)', *rule('cfr315')], ['lockups, such as police cells', '28 CFR 115.115', 'no', 'no']]
    b = [['group', 'years', 'people', 'percent_male', 'percent_female', 'source', 'place']]
    b += [[r['group'], r['years'], r['people'], r['percent_male'], r['percent_female'], SRC[r['source_key']]['what_it_is'], r['place']] for r in NUM]
    b += [['correctional_officers_in_local_jails', JAIL['year'], JAIL['total'], f'{100 - jail():.1f}', f'{jail():.1f}', SRC['jails2019']['what_it_is'], JAIL['place']]]
    c = [['years', 'places', 'percent_of_men_reporting_sexual_misconduct_by_staff', 'percent_of_women', 'source', 'place']]
    c += [[r['years'], r['places'], r['percent_of_men'], r['percent_of_women'], SRC[r['source_key']]['what_it_is'], r['place']] for r in SUR]
    return {n: '\n'.join('\t'.join(x) for x in t) + '\n' for n, t in (('rule_by_place.tsv', a), ('staff_and_misconduct.tsv', b), ('survey_of_prisoners.tsv', c))}
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == t, True)
    for r in NUM: s = float(r['percent_male']) + float(r['percent_female']); ok(f'{r["group"]} {r["years"]}: men and women make about 100', 98.7 <= s <= 100.1, True)
    ok('women among staff found responsible, 2016-18, 2019-20, 2021-22', [share('staff_misconduct', y) for y in ('2016-18', '2019-20', '2021-22')], [67.4, 67.3, 63.7])
    ok('women among prison security staff', share('security_staff_in_prisons', '2019'), 26.3)
    ok('jail officers add up', int(JAIL['male']) + int(JAIL['female']), int(JAIL['total'])); ok('women among jail officers', round(jail(), 1), 30.8)
    ok('the share of men', '93 percent of prison inmates are men' in words('rule2012', '93 percent'), True)
    ok('the survey in the rule', '2.9 percent vs. 2.1 percent' in words('rule2012', '2.9 percent'), True)
    for k, p in files:
        t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True, check=True).stdout
        flat = lambda s: re.sub(r'[\s-]+', '', s)
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}, {q["place"]}: {q["exact_words"][:45]}', flat(q['exact_words']) in flat(t), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
