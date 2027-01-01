#!/usr/bin/env python3
"""Adds up the unrecorded steps again and checks the passages and the printed numbers, from sources/.
  python3 build/count.py           writes tables/
  python3 build/count.py --check   writes nothing; exit 1 when a number or a quotation has changed
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return f.read()
def tsv(n): return list(csv.DictReader(read(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))
STEPS, PAS = tsv('sources/unrecorded_steps_form_483.tsv'), tsv('sources/passages.tsv')
TOTAL, BATCHES = (sum(int(r[k]) for r in STEPS) for k in ('not_recorded', 'batches_at_least'))
def words(part): return next((p['words'] for p in PAS if part in p['words']), '')
SAID = [['what', 'what_the_records_said', 'what_staff_told_the_FDA', 'batches', 'place'],
        ['stopper bowl and cap bowl', 'cleaned and sterilized', 'not disassembled, washed or sterilized between these batches', '3', 'letter, section 2; form, pp. 11 and 12'],
        ['cleaning of one filling line', 'a time for each cleaning activity', 'the times were made up', 'blacked out', 'form, p. 12'],
        ['germ swabs of tools and machines', 'taken, no growth', 'not taken; unused swabs went to the lab', '3', 'form, p. 7'],
        ['germ plates of surfaces', 'taken, no growth', '10 taken for one batch, none for the two others', '3', 'form, p. 7'],
        ['particle counts of the air', 'taken in the filling room', 'taken in the corridor, clock set back', 'several', 'form, p. 8']]
def tables():
    two = [['entry_in_the_form', 'batches_at_least', 'steps_not_recorded']] + [[r['entry'], r['batches_at_least'], r['not_recorded']] for r in STEPS] + [['all', BATCHES, TOTAL]]
    return {'1_what_the_records_said': SAID, '2_steps_not_recorded': two}
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def check():
    bad = 0
    def ok(what, got, want):
        nonlocal bad; print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); bad += got != want
    for n, r in tables().items(): ok('table ' + n, read(f'tables/{n}.tsv') == text(r), True)
    ok('entries, batches, steps not recorded', (len(STEPS), BATCHES, TOTAL), (6, 8, 328))
    ok('every number stands in its own passage', all(re.search(r'\d+', r['words']).group() == r['not_recorded'] for r in STEPS), True)
    for q in ('for three batches of sterile injectable drug products', 'were cleaned and sterilized without performing these activities', '(all U.S. batches)', 'confirmed they had not performed the bowl disassembly, washing, or sterilization between these batches.', 'made up the time spent for each cleaning activity', 'with no reported growth', 'only 10 out of', 'do not always pass when taken in the filling room', 'Prior to June 30, 2022', 'with no documented justification', 'your response is inadequate', 'with 11 observations', 'in unacceptable CGMP status'): ok('passage: ' + q, bool(words(q)), True)
    page = read('README.md'); ok('numbers on the page', all(s in page for s in ('**328**', '| d | 2 or more | 167 |', '| c | 2 | 97 |', '| a | 1 | 24 |', '| b | 1 | 21 |', '| e | 1 | 12 |', '| f | 1 | 7 |')), True)
    ok('quotations on the page', [q for q in re.findall(r'"([^"\n]*)"', page) if len(q) > 12 and not words(q)], [])
    print('ALL OK' if not bad else f'{bad} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv[1:]: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, r in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(r))
