#!/usr/bin/env python3
"""Kodak's fallout maps, the milk and the 25 places with the highest estimated doses.
  python3 build/count.py           writes the tables, then tests the numbers
  python3 build/count.py --check   writes nothing; exit 1 when a table, a row or a word has changed
Python 3, standard library only. Input: sources/passages.tsv (exact words with their place) and sources/table_ES1.tsv (the institute's table, row by row)."""
import csv, os, sys
from collections import Counter
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SAID = {r['key']: r for r in tsv('sources/passages.tsv')}
PLACES = tsv('sources/table_ES1.tsv')
def words(k): return SAID[k]['words']
# In the law's list for people who lived downwind (Public Law 119-21, section 100202(f))
LAW = {'Montana': 'no', 'Idaho': 'yes, since 2025', 'Utah': 'yes', 'Colorado': 'no', 'South Dakota': 'no'}
def by_state():
    n = Counter(r['state'] for r in PLACES); top = Counter(r['state'] for r in PLACES if r['dose_range_rads'] == '12 to 16')
    return [(s, k, top[s], LAW[s]) for s, k in sorted(n.items(), key=lambda x: (-x[1], x[0]))]
TIME = [('January 29, 1951', 'Snow falls on Rochester, New York. Kodak counts 10,000 a minute, against 400 in the snow of the Friday before', 'snow'),
 ('February 2, 1951', 'The Atomic Energy Commission tells the press that the reports from Rochester indicate no possibility of harm', 'press'),
 ('March 8, 1951', 'The commission arranges daily maps for the film makers', 'film_maps_arranged'),
 ('March 12, 1951', "Kodak's letter: film is damaged by much smaller amounts than would be a medical hazard", 'film_sensitive'),
 ('April 11 to June 11, 1951', 'Daily maps go to Kodak during the tests in the Pacific', 'film_maps_spring'),
 ('August 28, 1951', 'Kodak, DuPont and Ansco are told the place and the months of the fall tests, classified as Confidential', 'film_months'),
 ('October 24 to December 3, 1951', 'Maps for each Nevada test go to Kodak, DuPont and Ansco', 'film_maps_fall'),
 ('October 29, 1953', 'A vice president of Ansco writes that the industry has sought to avoid publicity', 'publicity'),
 ('January 1955', 'The booklet for people who live near the Nevada test site', 'booklet'),
 ('January 4, 1983', 'Congress orders the study of iodine-131 from the Nevada tests', 'order'),
 ('1994', 'The report is complete, says the official in charge', 'complete'),
 ('August 1 and October 1, 1997', 'The results and then the whole report come out', 'exposed'),
 ('September 16, 1998', "A Senate hearing on the delay; the estimate of 11,000 to 212,000 thyroid cancers is named", 'cancers'),
 ('July 4, 2025', 'Idaho gets into the compensation law; Montana does not', 'law_places')]
def numbers():
    weeks = (date(1951, 4, 11) - date(1951, 1, 29)).days / 7; n = len(PLACES); m = sum(r['state'] == 'Montana' for r in PLACES); t = [r for r in PLACES if r['dose_range_rads'] == '12 to 16']
    return [("Kodak's count in the snow of Monday, a minute", '10,000', 'snow'), ("Kodak's count in the snow of Friday, a minute", '400', 'snow'), ('Monday against Friday, times', f'{10000 / 400:.0f}', 'snow'),
     ('weeks from the radioactive snow to the first daily map', f'{weeks:.1f}', 'film_maps_dates'), ('people in the study, 48 states, 1950s', 'about 160 million', 'average'),
     ('average estimated thyroid dose, rads', '2 (1 to 4)', 'range'), ("children's average dose against the average of everybody, times", '3 to 7', 'children'), ('thyroid cancers that may develop, estimate', '11,000 to 212,000', 'cancers'),
     ('entries in Table ES.1 (9 rads and more)', str(n), 'five'), ('of these in Montana', str(m), 'five'), ('different counties in the table', str(len({(r['state'], r['county'].split(' (')[0]) for r in PLACES})), 'five'),
     ('entries of 12 to 16 rads', str(len(t)), 'five'), ('of these in Idaho', str(sum(r['state'] == 'Idaho' for r in t)), 'five'), ('of these in Montana, 12 to 16 rads', str(sum(r['state'] == 'Montana' for r in t)), 'five')]
def text(head, rows): return '\t'.join(head) + '\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows)
def tables():
    src = lambda k: (SAID[k]['source'], SAID[k]['place'])
    return {'1_what_happened_when.tsv': text(['when', 'what', 'source', 'place'], [(a, b, *src(k)) for a, b, k in TIME]),
     '2_every_number.tsv': text(['what', 'number', 'source', 'place'], [(a, b, *src(k)) for a, b, k in numbers()]),
     '3_the_25_entries_by_state.tsv': text(['state', 'entries_9_rads_and_more', 'of_these_12_to_16_rads', 'on_the_laws_list_for_people_who_lived_downwind'], by_state())}
NEED = {'snow': ['ten thousand counts', 'only four hundred'], 'film_maps_spring': ['daily maps showing possible contaminated areas'], 'film_maps_dates': ['April 11', 'June 11'], 'film_maps_fall': ['October 24', 'December 3', 'for each shot'],
 'booklet': ['Your best action is not to be worried about fall-out.', 'you will be advised'], 'exposed': ['160 million'], 'average': ['160 million', '2 rads'], 'range': ['1 rad', '4 rads'], 'children': ['three and seven times'], 'cancers': ['11,000 to 212,000'],
 'complete': ['1994'], 'milk': ['milk was the source of most'], 'five': ['12 to 16 rads', 'Meagher County, Montana', 'Custer, Gem, Blaine, and Lemhi Counties in Idaho'], 'law_places': ['New Mexico, Utah, and Idaho'], 'law_who': ['January 21, 1951, and November 6, 1962'], 'law_end': ['December 31, 2027'], 'press': ['no possibility of harm'], 'harkin': ['rolls of film']}
def test():
    bad = [f'{k}: {w}' for k, l in NEED.items() for w in l if w not in words(k)]
    if 'Montana' in words('law_places'): bad.append('Montana stands in the law')
    top = {(r['state'], r['county']) for r in PLACES if r['dose_range_rads'] == '12 to 16'}
    if top != {('Montana', 'Meagher'), ('Idaho', 'Custer'), ('Idaho', 'Gem'), ('Idaho', 'Blaine'), ('Idaho', 'Lemhi')}: bad.append('the five highest differ from the sentence in the report')
    if [(s, n) for s, n, _, _ in by_state()] != [('Montana', 15), ('Idaho', 5), ('Utah', 3), ('Colorado', 1), ('South Dakota', 1)]: bad.append(f'by state: {by_state()}')
    return bad
if __name__ == '__main__':
    check = '--check' in sys.argv; bad = test()
    for n, t in tables().items():
        p = f'{ROOT}/tables/{n}'
        if check:
            if not os.path.exists(p) or open(p, encoding='utf-8', newline='').read() != t: bad.append(f'{n} differs')
        else:
            open(p, 'w', encoding='utf-8', newline='').write(t)
    print('DIFFERS: ' + '; '.join(bad) if bad else 'ok: 25 entries, 15 in Montana; every table and every word as counted'); sys.exit(1 if bad else 0)
