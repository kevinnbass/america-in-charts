#!/usr/bin/env python3
"""The letters and the three points: makes tables/ from sources/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number or a word has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
LETTERS = tsv('sources/letters'); DIARY = {r['about']: r['exact_words'] for r in tsv('sources/diary_july_23_2022')}
def days(word): return [r['day'] for r in LETTERS if word.lower() in r['words_on_how_he_was'].lower()]
def with_malaise(): return [r['day'] for r in LETTERS if r['malaise_in_the_whole_letter'] != 'no' or 'malaise' in r['words_on_how_he_was'].lower()]
def tables():
    a = 'day\tsubject\twords_on_how_the_president_was\tis_the_word_malaise_in_the_letter\taddress\n' + ''.join('\t'.join((r['day'], r['subject'], r['words_on_how_he_was'], r['malaise_in_the_whole_letter'], r['address'])) + '\n' for r in LETTERS)
    pt = (('temperature of 99.4 degrees', 'temperature', days('99.4')), ('the word malaise', 'malaise', with_malaise()), ('muscle aches', 'muscle aches', days('body aches')))
    b = 'point\twhat_the_diary_says\tletters_that_have_it\n' + ''.join('\t'.join((p, DIARY[k], ', '.join(d) or 'none of %d' % len(LETTERS))) + '\n' for p, k, d in pt)
    return {'1_sixteen_letters_day_by_day': a, '2_three_points_in_the_diary_and_in_the_letters': b}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('letters', len(LETTERS), 16); ok('first and last', (LETTERS[0]['day'], LETTERS[-1]['day']), ('2022-07-21', '2022-08-07'))
    ok('letters with malaise', len(with_malaise()), 0); ok('99.4', days('99.4'), ['2022-07-22']); ok('body aches', days('body aches'), ['2022-07-23', '2022-07-24']); ok('fatigue', days('fatigue'), ['2022-07-21', '2022-07-22'])
    ok('malaise in the diary', DIARY['malaise'].count('"malaise"'), 2); ok('manipulate', 'is really trying to manipulate what' in DIARY['told Fauci'], True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
